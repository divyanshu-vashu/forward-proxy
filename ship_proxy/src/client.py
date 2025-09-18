# ship_proxy/src/client.py

import socket
import threading
import queue
import argparse
import logging
from http.server import BaseHTTPRequestHandler, HTTPServer
from socketserver import ThreadingMixIn
import select

logging.basicConfig(level=logging.INFO, format='%(asctime)s - [Ship Proxy] - %(levelname)s - %(message)s')

request_queue = queue.Queue()
offshore_conn = None
offshore_lock = threading.Lock()
BUFFER_SIZE = 8192

class ThreadingHTTPServer(ThreadingMixIn, HTTPServer):
    daemon_threads = True

def send_framed_message(sock, message):
    if not message: return
    try:
        sock.sendall(len(message).to_bytes(4, 'big') + message)
    except OSError as e:
        logging.error(f"Error sending message to offshore: {e}")
        raise

def receive_framed_message(sock):
    try:
        header = sock.recv(4)
        if not header: return None
        length = int.from_bytes(header, 'big')
        payload = b''
        while len(payload) < length:
            chunk = sock.recv(min(length - len(payload), BUFFER_SIZE))
            if not chunk: return None
            payload += chunk
        return payload
    except (ConnectionResetError, OSError) as e:
        logging.error(f"Connection error while receiving from offshore: {e}")
        raise

def forward_request_worker():
    global offshore_conn
    while True:
        handler, event = request_queue.get()
        logging.info(f"Processing queued request for: {handler.path}")
        with offshore_lock:
            try:
                raw_request = handler.raw_requestline
                for key, value in handler.headers.items():
                    raw_request += f"{key}: {value}\r\n".encode('utf-8')
                raw_request += b"\r\n"
                if 'Content-Length' in handler.headers:
                    content_len = int(handler.headers['Content-Length'])
                    raw_request += handler.rfile.read(content_len)
                send_framed_message(offshore_conn, raw_request)
                if handler.command == 'CONNECT':
                    handle_https_tunnel(handler)
                else:
                    response_bytes = receive_framed_message(offshore_conn)
                    if response_bytes:
                        handler.wfile.write(response_bytes)
            except Exception as e:
                logging.error(f"Error in worker for {handler.path}: {e}")
                try:
                    handler.send_error(502, "Proxy Connection Error")
                except:
                    pass
            finally:
                event.set()
                request_queue.task_done()

def handle_https_tunnel(handler):
    try:
        response = receive_framed_message(offshore_conn)
        if response and b'200 Connection established' in response:
            handler.wfile.write(response)
            handler.wfile.flush()
            logging.info(f"HTTPS tunnel established for {handler.path}. Relaying data.")
            client_conn = handler.connection
            sockets = [client_conn, offshore_conn]
            while True:
                rlist, _, xlist = select.select(sockets, [], sockets, 60)
                if xlist or not rlist: break
                for sock in rlist:
                    data = sock.recv(BUFFER_SIZE)
                    if not data: return
                    if sock is client_conn:
                        offshore_conn.sendall(data)
                    else:
                        client_conn.sendall(data)
    except Exception as e:
        logging.warning(f"HTTPS tunnel error for {handler.path}: {e}")
    finally:
        logging.info(f"HTTPS tunnel closed for {handler.path}.")

class ProxyHTTPRequestHandler(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    close_connection = True

    def do_all(self):
        try:
            event = threading.Event()
            request_queue.put((self, event))
            event.wait(timeout=60) 
        except Exception as e:
            self.log_error(f"Error queueing request: {e}")

    do_GET = do_all; do_POST = do_all; do_PUT = do_all;
    do_DELETE = do_all; do_HEAD = do_all; do_OPTIONS = do_all; do_CONNECT = do_all;

    def log_message(self, format, *args):
        pass 
    def handle_one_request(self):
        try:
            super().handle_one_request()
        except (ConnectionResetError, socket.timeout):
            self.log_error("Client disconnected before request could be read.")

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

    worker_thread = threading.Thread(target=forward_request_worker, daemon=True)
    worker_thread.start()

    server_address = ('0.0.0.0', args.local_port)
    httpd = ThreadingHTTPServer(server_address, ProxyHTTPRequestHandler)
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