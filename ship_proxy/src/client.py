# ship_proxy/src/client.py

import socket
import threading
import queue
import argparse
import logging
from http.server import BaseHTTPRequestHandler, HTTPServer
import select

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - [Ship Proxy] - %(levelname)s - %(message)s')

# Global variables
request_queue = queue.Queue()
offshore_conn = None
offshore_lock = threading.Lock()
BUFFER_SIZE = 8192

def send_framed_message(sock, message):
    """Prefixes a message with a 4-byte length and sends it."""
    if not message:
        return
    try:
        sock.sendall(len(message).to_bytes(4, 'big') + message)
    except OSError as e:
        logging.error(f"Error sending message to offshore: {e}")
        # In a real scenario, you'd handle reconnection here.
        raise

def receive_framed_message(sock):
    """Receives a 4-byte length-prefixed message."""
    try:
        header = sock.recv(4)
        if not header:
            return None
        length = int.from_bytes(header, 'big')
        payload = b''
        while len(payload) < length:
            chunk = sock.recv(min(length - len(payload), BUFFER_SIZE))
            if not chunk:
                return None
            payload += chunk
        return payload
    except (ConnectionResetError, OSError) as e:
        logging.error(f"Connection error while receiving from offshore: {e}")
        raise

def forward_request_worker():
    """
    Worker thread that takes requests from the queue and processes them sequentially.
    """
    global offshore_conn
    while True:
        handler, event = request_queue.get()
        logging.info(f"Processing queued request for: {handler.path}")

        with offshore_lock:
            try:
                # Reconstruct the raw request
                raw_request = handler.raw_requestline + handler.headers.as_bytes()
                if 'Content-Length' in handler.headers:
                    content_len = int(handler.headers['Content-Length'])
                    raw_request += handler.rfile.read(content_len)

                # Send the request to the offshore proxy
                send_framed_message(offshore_conn, raw_request)

                # For CONNECT, handle tunnel. For others, get framed response.
                if handler.command == 'CONNECT':
                    handle_https_tunnel(handler)
                else:
                    response_bytes = receive_framed_message(offshore_conn)
                    if response_bytes:
                        handler.wfile.write(response_bytes)
            except Exception as e:
                logging.error(f"Error processing request in worker: {e}")
                try:
                    handler.send_error(502, "Proxy Connection Error")
                except:
                    pass # Client connection may already be closed
            finally:
                event.set() # Signal the handler that processing is done
                request_queue.task_done()

def handle_https_tunnel(handler):
    """
    After a CONNECT request, this function handles the bidirectional data tunnel.
    """
    try:
        # The offshore server first sends a confirmation response
        response = receive_framed_message(offshore_conn)
        if response and b'200 Connection established' in response:
            handler.wfile.write(response)
            handler.wfile.flush()
            logging.info("HTTPS tunnel established. Relaying data.")
            
            # Relay data between client and offshore server
            client_conn = handler.connection
            while True:
                rlist, _, xlist = select.select([client_conn, offshore_conn], [], [client_conn, offshore_conn], 60)
                if xlist or not rlist:
                    break
                for sock in rlist:
                    data = sock.recv(BUFFER_SIZE)
                    if not data:
                        return # Connection closed
                    
                    if sock is client_conn:
                        offshore_conn.sendall(data) # No framing in tunnel mode
                    else:
                        client_conn.sendall(data)
        else:
            logging.error("Offshore server failed to establish tunnel.")
            handler.send_error(502, "Tunnel establishment failed")
    except Exception as e:
        logging.warning(f"HTTPS tunnel error: {e}")
    finally:
        logging.info("HTTPS tunnel closed.")


class ProxyHTTPRequestHandler(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'

    def handle_one_request(self):
        """
        Overridden to prevent default keep-alive behavior which interferes
        with our sequential processing model.
        """
        try:
            super().handle_one_request()
        except socket.error as e:
            # This can happen if the client disconnects, it's not a server error
            self.log_error("Socket error during request handling: %s", str(e))

    def do_all(self):
        """
        Handles all standard HTTP methods by queuing the request.
        """
        event = threading.Event()
        request_queue.put((self, event))
        event.wait() # Wait until the worker thread has processed this request

    do_GET = do_all
    do_POST = do_all
    do_PUT = do_all
    do_DELETE = do_all
    do_HEAD = do_all
    do_OPTIONS = do_all

    def do_CONNECT(self):
        """
        Handles HTTPS CONNECT requests.
        """
        event = threading.Event()
        request_queue.put((self, event))
        event.wait()
    def log_message(self, format, *args):

        pass

def main():
    global offshore_conn

    parser = argparse.ArgumentParser(description="Ship Proxy Client")
    parser.add_argument('--offshore-host', default='localhost', help="Offshore proxy server host")
    parser.add_argument('--offshore-port', type=int, default=9999, help="Offshore proxy server port")
    parser.add_argument('--local-port', type=int, default=8080, help="Local port to listen on")
    args = parser.parse_args()

    try:
        logging.info(f"Connecting to offshore proxy at {args.offshore_host}:{args.offshore_port}")
        offshore_conn = socket.create_connection((args.offshore_host, args.offshore_port))
        logging.info("Successfully connected to offshore proxy.")
    except Exception as e:
        logging.fatal(f"Could not connect to offshore proxy: {e}")
        return

    # Start the worker thread
    worker_thread = threading.Thread(target=forward_request_worker, daemon=True)
    worker_thread.start()

    # Start the local HTTP server
    server_address = ('0.0.0.0', args.local_port)
    httpd = HTTPServer(server_address, ProxyHTTPRequestHandler)
    logging.info(f"Ship proxy listening on port {args.local_port}...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
        offshore_conn.close()
        logging.info("Ship proxy shut down.")

if __name__ == '__main__':
    main()