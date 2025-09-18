# offshore_proxy/src/server.py

import socket
import threading
import requests
import logging
import select


logging.basicConfig(level=logging.INFO, format='%(asctime)s - [Offshore Server] - %(levelname)s - %(message)s')

HOST = '0.0.0.0'
PORT = 9999
BUFFER_SIZE = 8192

def send_framed_message(sock, message):
    """Prefixes a message with a 4-byte length and sends it."""
    if not message:
        return
    try:
        sock.sendall(len(message).to_bytes(4, 'big') + message)
    except OSError as e:
        logging.error(f"Error sending message: {e}")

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
        logging.warning(f"Connection error while receiving: {e}")
        return None

def handle_http_request(request_bytes):
    """
    Parses a raw HTTP request and forwards it using the requests library.
    Returns the raw bytes of the HTTP response.
    """
    try:
        # Simple parsing to get method, url, and headers
        headers_end = request_bytes.find(b'\r\n\r\n')
        request_line_and_headers = request_bytes[:headers_end].decode('utf-8')
        body = request_bytes[headers_end + 4:]
        
        lines = request_line_and_headers.split('\r\n')
        method, url, _ = lines[0].split(' ')
        
        headers = {}
        for line in lines[1:]:
            key, value = line.split(': ', 1)
            # The requests library manages these headers itself
            if key.lower() not in ['host', 'connection', 'proxy-connection']:
                headers[key] = value

        logging.info(f"Forwarding {method} request to {url}")
        
        # Using requests library to handle the outbound connection
        resp = requests.request(
            method,
            url,
            headers=headers,
            data=body,
            allow_redirects=False, # The client's browser will handle redirects
            timeout=20 # 20 second timeout
        )
        
        # Reconstruct the raw response to send back
        response_bytes = f"HTTP/{resp.raw.version / 10.0:.1f} {resp.status_code} {resp.reason}\r\n".encode()
        for key, value in resp.headers.items():
            if key.lower() not in ['content-encoding', 'transfer-encoding', 'connection']:
                 response_bytes += f"{key}: {value}\r\n".encode()
        response_bytes += b'\r\n' + resp.content
        return response_bytes

    except Exception as e:
        logging.error(f"Failed to handle HTTP request: {e}")
        return b"HTTP/1.1 502 Bad Gateway\r\n\r\nFailed to handle request"

def handle_https_tunnel(ship_conn, target_host, target_port):
    """
    Establishes a tunnel for HTTPS traffic.
    """
    try:
        target_sock = socket.create_connection((target_host, target_port), timeout=10)
    except Exception as e:
        logging.error(f"Could not connect to target {target_host}:{target_port} - {e}")
        send_framed_message(ship_conn, b"HTTP/1.1 502 Bad Gateway\r\n\r\n")
        return

    logging.info(f"Tunnel established to {target_host}:{target_port}")
    send_framed_message(ship_conn, b"HTTP/1.1 200 Connection established\r\n\r\n")

    # Relay data in both directions
    try:
        while True:
            rlist, _, xlist = select.select([ship_conn, target_sock], [], [ship_conn, target_sock], 60)
            if xlist or not rlist:
                break
            for sock in rlist:
                data = sock.recv(BUFFER_SIZE)
                if not data:
                    break
                
                if sock is ship_conn:
                    target_sock.sendall(data)
                else:
                    ship_conn.sendall(data) # No framing needed in tunnel mode
    except Exception as e:
        logging.warning(f"Tunnel error: {e}")
    finally:
        logging.info(f"Closing tunnel to {target_host}:{target_port}")
        target_sock.close()


def handle_connection(conn):
    """Main loop to handle the single, persistent connection from the ship."""
    logging.info("Connection from ship proxy accepted.")
    try:
        while True:
            request_bytes = receive_framed_message(conn)
            if request_bytes is None:
                logging.warning("Connection lost with ship proxy.")
                break
            
            # Check if it is a CONNECT request for HTTPS
            try:
                request_line = request_bytes.split(b'\r\n')[0].decode('utf-8')
                method, target, _ = request_line.split(' ')
            except Exception:
                logging.error("Received malformed request.")
                continue

            if method.upper() == 'CONNECT':
                logging.info(f"Received CONNECT request for {target}")
                host, port = target.split(':')
                # Start tunneling in a new thread to not block main loop (though this server is single-client)
                handle_https_tunnel(conn, host, int(port))
                # After tunneling, this function scope will exit, but the main loop continues
                # NOTE: For simplicity, we assume one CONNECT tunnel at a time.
                # The prompt implies sequential requests, so this is a valid assumption.
                # After a tunnel closes, the ship can send another request.
            else:
                response_bytes = handle_http_request(request_bytes)
                send_framed_message(conn, response_bytes)

    finally:
        logging.info("Closing connection with ship proxy.")
        conn.close()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(1)
    logging.info(f"Offshore proxy server listening on {HOST}:{PORT}")

    while True:
        conn, addr = server.accept()
        logging.info(f"Accepted connection from {addr}")
        # This server is designed for one persistent connection, so we handle it directly.
        # If the connection drops, the server will wait for a new one.
        handle_connection(conn)

if __name__ == '__main__':
    main()