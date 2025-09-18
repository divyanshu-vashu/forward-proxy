# Segments Company Assignment Reference Document

---

## Introduction

This reference document serves as a guide to help you complete the assignment provided by the company. The goal is to design and implement a proxy system that minimizes costs by reusing a single TCP connection for all outbound HTTP/S requests from the cruise ship. This setup ensures that the satellite internet provider charges based on only one TCP connection, regardless of the number of requests.

### Key Objectives

- **Proxy Client (Ship Proxy)**: Runs on the ship, accepts HTTP proxy connections from browsers or tools like curl on port 8080, queues incoming requests, and forwards them sequentially over a single persistent TCP connection to the offshore proxy server.
- **Proxy Server (Offshore)**: Runs remotely, receives serialized requests over the TCP connection, forwards them to the target internet servers, and sends responses back through the same connection.
- **Sequential Processing**: Requests must be handled one at a time (no parallelism on the shared TCP connection) to ensure reliability over potentially unstable satellite links.
- **Support for HTTP/S**: Handle plain HTTP requests and HTTPS via the CONNECT method (tunneling).
- **All HTTP Methods**: Support GET, POST, PUT, DELETE, etc.
- **Deployment**: Source code on GitHub, Docker images published (e.g., to Docker Hub), and commands to run them.
- **Testing**: Works with curl on Mac/Linux/Windows, and multiple calls should respond consistently.

**Important Note on Resources**: You are encouraged to use resources like AI tools, online documentation, forums, or libraries to aid in your implementation. However, you must be able to explain the logic clearly in your own words and demonstrate hands-on experience with the assignment. This means running the code locally, debugging issues, and understanding every part of the system. During interviews or reviews, expect questions on why certain design choices were made and how the code works under the hood.

## Understanding the System Design

Refer to the provided diagram:

- **Browser/Client → Ship Proxy**: Users configure their browser or curl to use `http://localhost:8080` as the proxy. The ship proxy receives standard HTTP proxy requests.
- **Ship Proxy → Offshore Proxy**: All requests are queued and sent sequentially over one persistent TCP connection. This connection is kept open indefinitely.
- **Offshore Proxy → Internet**: The offshore proxy acts as a forward proxy, making the actual requests to the target servers and relaying responses back.

### Challenges to Address

- **Multiplexing over TCP**: TCP is a stream-oriented protocol, so you need a custom framing protocol to delimit requests and responses (e.g., length-prefixed messages).
- **Queuing and Sequencing**: Use a queue to handle concurrent incoming requests, processing them one by one.
- **HTTPS Support**: For HTTPS, handle the CONNECT method by establishing a tunnel through the proxy chain.
- **Persistence**: The TCP connection should reconnect if dropped, but for simplicity, assume it's stable or implement basic reconnection.
- **Error Handling**: Gracefully handle failures, timeouts, and malformed requests.
- **No Additional Requirements**: No authentication or extra configs beyond standard proxy setup.

## Recommended Technologies

- **Programming Language**: Use Python (with libraries like `http.server`, `socket`, and `queue`) or Node.js (with `http`, `net`, and built-in queues) for simplicity. Python is beginner-friendly for networking tasks.
- **Libraries**:
    - Python: `socket` for TCP, `http.client` for forwarding, `queue` for sequencing, `threading` for concurrency.
    - Node.js: `net` for TCP, `http` for parsing/forwarding, `events` for queuing.
- Avoid heavy frameworks initially; build from low-level sockets to understand the mechanics.
- **Docker**: Use multi-stage builds if needed, but keep it simple with `Dockerfile` for each component.

## Step-by-Step Implementation Guide

### Step 1: Define the Communication Protocol Between Client and Server

Since you're reusing a single TCP connection, you need a way to send multiple requests/responses without mixing them up. Design a simple binary protocol:

- **Message Format**:
    - Header: 4 bytes (length of payload as uint32) + 1 byte (type: 0 for request, 1 for response).
    - Payload: Serialized HTTP request/response (raw bytes, including headers and body).
- Example (pseudocode):
    
    ```
    def send_message(sock, msg_type, payload):
        length = len(payload)
        header = length.to_bytes(4, 'big') + msg_type.to_bytes(1, 'big')
        sock.sendall(header + payload)
    ```
    
- This ensures messages are framed and can be read sequentially.

### Step 2: Implement the Proxy Server (Offshore)

- **Functionality**:
    - Listen on a TCP port (e.g., 9999) for the incoming connection from the ship proxy.
    - Accept the connection and keep it open.
    - In a loop: Read incoming requests using the protocol, parse as HTTP, forward to the target URL using an HTTP client library, get the response, and send it back over the same socket.
    - Handle HTTPS by tunneling if the request is a CONNECT.
- **Python Sketch**:
    
    ```python
    import socket
    import http.client
    import ssl
    
    def handle_connection(conn):
        while True:
            # Read header and payload
            header = conn.recv(5)
            if not header: break
            length = int.from_bytes(header[:4], 'big')
            msg_type = header[4]
            if msg_type != 0: continue  # Expect request
            request_bytes = conn.recv(length)
            # Parse request (custom parsing or use http.client)
            # Forward to target
            # For HTTP: Use http.client.HTTPConnection
            # For HTTPS (CONNECT): Establish SSL tunnel
            # Send response back with msg_type=1
    
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('0.0.0.0', 9999))
    server.listen(1)
    conn, addr = server.accept()
    handle_connection(conn)
    ```
    
- **HTTPS Handling**: If the request method is CONNECT, respond with 200 OK and then relay raw bytes bidirectionally.

### Step 3: Implement the Proxy Client (Ship Proxy)

- **Functionality**:
    - Act as an HTTP proxy server listening on port 8080.
    - When a request comes in (from browser/curl), queue it.
    - Connect once to the offshore server (e.g., via config: host/port).
    - Use a thread/worker to process the queue: Send request over TCP using the protocol, wait for response, send back to the original client.
    - Ensure sequential processing: Use a lock or single-threaded loop for the TCP send/receive.
- **Python Sketch**:
    
    ```python
    from http.server import BaseHTTPRequestHandler, HTTPServer
    import socket
    import queue
    import threading
    
    request_queue = queue.Queue()
    tcp_sock = socket.socket()  # Connect to offshore: tcp_sock.connect(('offshore_host', 9999))
    
    def process_queue():
        while True:
            handler = request_queue.get()
            # Serialize request: handler.raw_requestline + headers + body
            send_message(tcp_sock, 0, serialized_request)
            # Read response
            response_bytes = read_message(tcp_sock)
            # Send to handler: handler.send_response(...)
    
    threading.Thread(target=process_queue, daemon=True).start()
    
    class ProxyHandler(BaseHTTPRequestHandler):
        def do_GET(self):  # Similarly for POST, PUT, etc.
            self.queue_request()
        # Override for all methods
        def queue_request(self):
            request_queue.put(self)
            # Wait for response (use condition variable or poll)
    
    server = HTTPServer(('0.0.0.0', 8080), ProxyHandler)
    server.serve_forever()
    ```
    
- **Queuing**: Use `queue.Queue()` to hold incoming requests. Process one at a time in the TCP thread.
- **CONNECT for HTTPS**: In the handler, if method is CONNECT, queue it specially to set up tunneling.

### Step 4: Handle Concurrency and Sequencing

- Incoming requests may arrive concurrently (e.g., multiple curl calls).
- Use a FIFO queue to maintain order.
- The TCP processor thread dequeues, sends, waits for response, then processes the next.
- For each request, capture the full raw request in the handler.

### Step 5: Testing Locally

- Run server: `python server.py`
- Run client: `python client.py --offshore-host=localhost --offshore-port=9999`
- Test with curl: `curl -x <http://localhost:8080> <http://httpforever.com/`>
- For HTTPS: `curl -x <http://localhost:8080> <https://example.com/`>
- Run multiple curls in parallel to verify sequencing.
- Check all methods: e.g., `curl -x <http://localhost:8080> -X POST -d "data" <http://example.com/`>

### Step 6: Dockerization

- **Server Dockerfile**:
    
    ```
    FROM python:3.12-slim
    COPY server.py .
    CMD ["python", "server.py"]
    ```
    
- Build and push: `docker build -t yourusername/offshore-proxy .` then `docker push yourusername/offshore-proxy`
- Run: `docker run -p 9999:9999 yourusername/offshore-proxy`
- **Client Dockerfile** (similar, expose 8080):
    
    ```
    FROM python:3.12-slim
    COPY client.py .
    CMD ["python", "client.py", "--offshore-host=OFFSHORE_HOST", "--offshore-port=9999"]
    ```
    
- Run: `docker run -p 8080:8080 -e OFFSHORE_HOST=host.docker.internal yourusername/ship-proxy` (use env vars for config).

### Step 7: GitHub Upload

- Create a repo: e.g., `ship-proxy-system`.
- Structure: `/client/` ([client.py](http://client.py/), Dockerfile), `/server/` ([server.py](http://server.py/), Dockerfile), [README.md](http://readme.md/) with instructions.
- Commit and push.
- In README, include Docker run commands and curl examples.

### Step 8: Edge Cases and Improvements

- **Reconnection**: If TCP drops, reconnect and requeue failed requests.
- **Performance**: Since sequential, warn about potential delays for many users.
- **Logging**: Add logs for debugging.
- **Security**: This is a basic proxy; in production, add TLS between ship and offshore.
- **Windows Compatibility**: Ensure curl.exe works; test paths and encodings.

## Final Tips

- Start small: Implement HTTP GET first, then add methods, HTTPS, and queuing.
- Debug with tools like Wireshark for TCP traffic or print statements.
- Remember: Hands-on is key—run, break, and fix the code to truly understand it. If using AI, prompt for specific parts (e.g., "How to parse raw HTTP in Python?") and integrate manually. Good luck!