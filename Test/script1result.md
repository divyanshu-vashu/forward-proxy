~/Doc/Coding/project2/forward-proxy main !2 ?1 ❯ uv run Test/script.py                                               Py venv-proxy
Starting intensive proxy test...

--- Starting Sequential Test (100 requests) ---

Request 'seq_0': SUCCESS (Status: 200)
Request 'seq_1': SUCCESS (Status: 200)
Request 'seq_2': SUCCESS (Status: 200)
Request 'seq_3': SUCCESS (Status: 200)
Request 'seq_4': SUCCESS (Status: 200)
Request 'seq_5': SUCCESS (Status: 200)
Request 'seq_6': SUCCESS (Status: 200)
Request 'seq_7': SUCCESS (Status: 200)
Request 'seq_8': SUCCESS (Status: 200)
Request 'seq_9': SUCCESS (Status: 200)
Request 'seq_10': SUCCESS (Status: 200)
Request 'seq_11': SUCCESS (Status: 200)
Request 'seq_12': SUCCESS (Status: 200)
Request 'seq_13': SUCCESS (Status: 200)
Request 'seq_14': SUCCESS (Status: 200)
Request 'seq_15': SUCCESS (Status: 200)
Request 'seq_16': SUCCESS (Status: 200)
Request 'seq_17': SUCCESS (Status: 200)
Request 'seq_18': SUCCESS (Status: 200)
Request 'seq_19': SUCCESS (Status: 200)
Request 'seq_20': SUCCESS (Status: 200)
Request 'seq_21': SUCCESS (Status: 200)
Request 'seq_22': SUCCESS (Status: 200)
Request 'seq_23': FAILED with exception: HTTPConnectionPool(host='localhost', port=8080): Read timed out. (read timeout=15)
Request 'seq_24': SUCCESS (Status: 200)
Request 'seq_25': SUCCESS (Status: 200)
Request 'seq_26': SUCCESS (Status: 200)
Request 'seq_27': SUCCESS (Status: 200)
Request 'seq_28': SUCCESS (Status: 200)
Request 'seq_29': SUCCESS (Status: 200)
Request 'seq_30': SUCCESS (Status: 200)
Request 'seq_31': SUCCESS (Status: 200)
Request 'seq_32': SUCCESS (Status: 200)
Request 'seq_33': SUCCESS (Status: 200)
Request 'seq_34': FAILED with exception: HTTPConnectionPool(host='localhost', port=8080): Read timed out. (read timeout=15)
Request 'seq_35': SUCCESS (Status: 200)
Request 'seq_36': SUCCESS (Status: 200)
Request 'seq_37': SUCCESS (Status: 200)
Request 'seq_38': SUCCESS (Status: 200)
Request 'seq_39': SUCCESS (Status: 200)
Request 'seq_40': SUCCESS (Status: 200)
Request 'seq_41': FAILED with exception: HTTPConnectionPool(host='localhost', port=8080): Read timed out. (read timeout=15)
Request 'seq_42': SUCCESS (Status: 200)
Request 'seq_43': SUCCESS (Status: 200)
Request 'seq_44': SUCCESS (Status: 200)
Request 'seq_45': SUCCESS (Status: 200)
Request 'seq_46': SUCCESS (Status: 200)
Request 'seq_47': FAILED with exception: HTTPConnectionPool(host='localhost', port=8080): Read timed out. (read timeout=15)
Request 'seq_48': FAILED with exception: HTTPConnectionPool(host='localhost', port=8080): Read timed out. (read timeout=15)
Request 'seq_49': FAILED with exception: HTTPConnectionPool(host='localhost', port=8080): Read timed out. (read timeout=15)
Request 'seq_50': SUCCESS (Status: 200)
Request 'seq_51': SUCCESS (Status: 200)
Request 'seq_52': SUCCESS (Status: 200)
Request 'seq_53': SUCCESS (Status: 200)
Request 'seq_54': FAILED with exception: HTTPConnectionPool(host='localhost', port=8080): Read timed out. (read timeout=15)
Request 'seq_55': SUCCESS (Status: 200)
Request 'seq_56': SUCCESS (Status: 200)
Request 'seq_57': SUCCESS (Status: 200)
Request 'seq_58': SUCCESS (Status: 200)
Request 'seq_59': SUCCESS (Status: 200)
Request 'seq_60': SUCCESS (Status: 200)
Request 'seq_61': SUCCESS (Status: 200)
Request 'seq_62': SUCCESS (Status: 200)
Request 'seq_63': SUCCESS (Status: 200)
Request 'seq_64': SUCCESS (Status: 200)
Request 'seq_65': SUCCESS (Status: 200)
Request 'seq_66': SUCCESS (Status: 200)
Request 'seq_67': FAILED with exception: HTTPConnectionPool(host='localhost', port=8080): Read timed out. (read timeout=15)
Request 'seq_68': SUCCESS (Status: 200)
Request 'seq_69': SUCCESS (Status: 200)
Request 'seq_70': SUCCESS (Status: 200)
Request 'seq_71': SUCCESS (Status: 200)
Request 'seq_72': SUCCESS (Status: 200)
Request 'seq_73': SUCCESS (Status: 200)
Request 'seq_74': SUCCESS (Status: 200)
Request 'seq_75': SUCCESS (Status: 200)
Request 'seq_76': SUCCESS (Status: 200)
Request 'seq_77': SUCCESS (Status: 200)
Request 'seq_78': SUCCESS (Status: 200)
Request 'seq_79': SUCCESS (Status: 200)
Request 'seq_80': SUCCESS (Status: 200)
Request 'seq_81': SUCCESS (Status: 200)
Request 'seq_82': SUCCESS (Status: 200)
Request 'seq_83': SUCCESS (Status: 200)
Request 'seq_84': SUCCESS (Status: 200)
Request 'seq_85': SUCCESS (Status: 200)
Request 'seq_86': SUCCESS (Status: 200)
Request 'seq_87': SUCCESS (Status: 200)
Request 'seq_88': SUCCESS (Status: 200)
Request 'seq_89': SUCCESS (Status: 200)
Request 'seq_90': SUCCESS (Status: 200)
Request 'seq_91': SUCCESS (Status: 200)
Request 'seq_92': SUCCESS (Status: 200)
Request 'seq_93': SUCCESS (Status: 200)
Request 'seq_94': SUCCESS (Status: 200)
Request 'seq_95': SUCCESS (Status: 200)
Request 'seq_96': SUCCESS (Status: 200)
Request 'seq_97': SUCCESS (Status: 200)
Request 'seq_98': SUCCESS (Status: 200)
Request 'seq_99': SUCCESS (Status: 200)

--- Sequential Test Complete ---
Results: 92 / 100 successful requests.
Total time: 383.44 seconds.
Average time per request: 3.83 seconds.

--- Starting Concurrent Test (10 requests) ---

Thread for request 'conc_0' started...
Thread for request 'conc_1' started...
Thread for request 'conc_2' started...
Thread for request 'conc_3' started...
Thread for request 'conc_4' started...
Thread for request 'conc_5' started...
Thread for request 'conc_6' started...
Thread for request 'conc_7' started...
Thread for request 'conc_8' started...
Thread for request 'conc_9' started...
Request 'conc_2': SUCCESS (Status: 200)
Request 'conc_7': FAILED with exception: HTTPConnectionPool(host='localhost', port=8080): Max retries exceeded with url: http://httpbin.org/post (Caused by ProxyError('Unable to connect to proxy', NewConnectionError('<urllib3.connection.HTTPConnection object at 0x101c72950>: Failed to establish a new connection: [Errno 54] Connection reset by peer')))
Request 'conc_8': FAILED with exception: HTTPConnectionPool(host='localhost', port=8080): Max retries exceeded with url: http://httpbin.org/post (Caused by ProxyError('Unable to connect to proxy', ConnectTimeoutError(<urllib3.connection.HTTPConnection object at 0x101c71ad0>, 'Connection to localhost timed out. (connect timeout=15)')))
Request 'conc_6': FAILED with exception: HTTPConnectionPool(host='localhost', port=8080): Max retries exceeded with url: http://httpbin.org/post (Caused by ProxyError('Unable to connect to proxy', ConnectTimeoutError(<urllib3.connection.HTTPConnection object at 0x101c6b790>, 'Connection to localhost timed out. (connect timeout=15)')))
Request 'conc_1': SUCCESS (Status: 200)
Request 'conc_3': SUCCESS (Status: 200)
Request 'conc_4': FAILED with exception: HTTPConnectionPool(host='localhost', port=8080): Read timed out. (read timeout=15)
Request 'conc_0': FAILED with exception: HTTPConnectionPool(host='localhost', port=8080): Read timed out. (read timeout=15)
Request 'conc_5': FAILED with exception: HTTPConnectionPool(host='localhost', port=8080): Read timed out. (read timeout=15)
Request 'conc_9': FAILED with exception: HTTPConnectionPool(host='localhost', port=8080): Read timed out. (read timeout=15)

--- Concurrent Test Complete ---
All 10 threads have finished.
Total time for all concurrent requests: 18.97 seconds.
Check logs above for individual request success/failure.

All tests finished.
~/Doc/C/project2/forward-proxy main !2 ?1 ❯                                                                   6m 45s Py venv-proxy





### client 
~/Doc/Coding/project2/forward-proxy main !2 ?1 ❯ uv run ship_proxy/src/client.py                                     Py venv-proxy
2025-09-18 15:56:16,560 - [Ship Proxy] - INFO - Connecting to offshore proxy at localhost:9999
2025-09-18 15:56:16,563 - [Ship Proxy] - INFO - Successfully connected to offshore proxy.
2025-09-18 15:56:16,569 - [Ship Proxy] - INFO - Ship proxy listening on port 8080...
2025-09-18 15:56:23,325 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:56:24,583 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:56:25,238 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:56:27,687 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:56:40,039 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:56:51,740 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:56:55,101 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:04,546 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:06,900 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:07,923 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:08,947 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:11,410 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:12,456 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:23,446 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:24,756 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:26,467 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:27,371 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:28,855 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:30,987 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:31,842 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:32,909 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:34,710 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:36,763 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:57:39,053 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
----------------------------------------
Exception occurred during processing of request from ('127.0.0.1', 50202)
Traceback (most recent call last):
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 317, in _handle_request_noblock
    self.process_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 348, in process_request
    self.finish_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 361, in finish_request
    self.RequestHandlerClass(request, client_address, self)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 755, in __init__
    self.handle()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 438, in handle
    self.handle_one_request()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 404, in handle_one_request
    self.raw_requestline = self.rfile.readline(65537)
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socket.py", line 718, in readinto
    return self._sock.recv_into(b)
           ^^^^^^^^^^^^^^^^^^^^^^^
ConnectionResetError: [Errno 54] Connection reset by peer
----------------------------------------
2025-09-18 15:57:58,890 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:58:00,660 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:58:02,605 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:58:03,477 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:58:04,798 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:58:06,291 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:58:07,049 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:58:09,360 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:58:11,935 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:58:24,810 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:58:27,388 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
----------------------------------------
Exception occurred during processing of request from ('127.0.0.1', 50366)
Traceback (most recent call last):
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 317, in _handle_request_noblock
    self.process_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 348, in process_request
    self.finish_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 361, in finish_request
    self.RequestHandlerClass(request, client_address, self)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 755, in __init__
    self.handle()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 438, in handle
    self.handle_one_request()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 404, in handle_one_request
    self.raw_requestline = self.rfile.readline(65537)
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socket.py", line 718, in readinto
    return self._sock.recv_into(b)
           ^^^^^^^^^^^^^^^^^^^^^^^
ConnectionResetError: [Errno 54] Connection reset by peer
----------------------------------------
2025-09-18 15:58:43,064 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:58:43,972 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:58:45,643 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:58:47,047 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:58:52,485 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:58:53,507 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:58:55,036 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
----------------------------------------
Exception occurred during processing of request from ('127.0.0.1', 50461)
Traceback (most recent call last):
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 317, in _handle_request_noblock
    self.process_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 348, in process_request
    self.finish_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 361, in finish_request
    self.RequestHandlerClass(request, client_address, self)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 755, in __init__
    self.handle()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 438, in handle
    self.handle_one_request()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 404, in handle_one_request
    self.raw_requestline = self.rfile.readline(65537)
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socket.py", line 718, in readinto
    return self._sock.recv_into(b)
           ^^^^^^^^^^^^^^^^^^^^^^^
ConnectionResetError: [Errno 54] Connection reset by peer
----------------------------------------
2025-09-18 15:59:10,402 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:59:19,822 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:59:20,932 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:59:21,961 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:59:23,278 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 15:59:24,231 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
----------------------------------------
Exception occurred during processing of request from ('127.0.0.1', 50559)
Traceback (most recent call last):
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 317, in _handle_request_noblock
    self.process_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 348, in process_request
    self.finish_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 361, in finish_request
    self.RequestHandlerClass(request, client_address, self)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 755, in __init__
    self.handle()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 438, in handle
    self.handle_one_request()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 404, in handle_one_request
    self.raw_requestline = self.rfile.readline(65537)
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socket.py", line 718, in readinto
    return self._sock.recv_into(b)
           ^^^^^^^^^^^^^^^^^^^^^^^
ConnectionResetError: [Errno 54] Connection reset by peer
----------------------------------------
2025-09-18 15:59:42,171 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
----------------------------------------
Exception occurred during processing of request from ('127.0.0.1', 50602)
Traceback (most recent call last):
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 317, in _handle_request_noblock
    self.process_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 348, in process_request
    self.finish_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 361, in finish_request
    self.RequestHandlerClass(request, client_address, self)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 755, in __init__
    self.handle()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 438, in handle
    self.handle_one_request()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 404, in handle_one_request
    self.raw_requestline = self.rfile.readline(65537)
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socket.py", line 718, in readinto
    return self._sock.recv_into(b)
           ^^^^^^^^^^^^^^^^^^^^^^^
ConnectionResetError: [Errno 54] Connection reset by peer
----------------------------------------
2025-09-18 16:00:02,544 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
----------------------------------------
Exception occurred during processing of request from ('127.0.0.1', 50645)
Traceback (most recent call last):
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 317, in _handle_request_noblock
    self.process_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 348, in process_request
    self.finish_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 361, in finish_request
    self.RequestHandlerClass(request, client_address, self)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 755, in __init__
    self.handle()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 438, in handle
    self.handle_one_request()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 404, in handle_one_request
    self.raw_requestline = self.rfile.readline(65537)
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socket.py", line 718, in readinto
    return self._sock.recv_into(b)
           ^^^^^^^^^^^^^^^^^^^^^^^
ConnectionResetError: [Errno 54] Connection reset by peer
----------------------------------------
2025-09-18 16:00:13,583 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:00:17,325 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:00:18,110 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:00:19,611 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:00:22,138 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
----------------------------------------
Exception occurred during processing of request from ('127.0.0.1', 50738)
Traceback (most recent call last):
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 317, in _handle_request_noblock
    self.process_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 348, in process_request
    self.finish_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 361, in finish_request
    self.RequestHandlerClass(request, client_address, self)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 755, in __init__
    self.handle()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 438, in handle
    self.handle_one_request()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 404, in handle_one_request
    self.raw_requestline = self.rfile.readline(65537)
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socket.py", line 718, in readinto
    return self._sock.recv_into(b)
           ^^^^^^^^^^^^^^^^^^^^^^^
ConnectionResetError: [Errno 54] Connection reset by peer
----------------------------------------
2025-09-18 16:00:37,433 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:00:39,483 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:00:43,780 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:00:45,933 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:00:48,210 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:00:49,993 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:00:51,427 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:00:53,006 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:00:55,722 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:03,471 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:04,807 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:05,904 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:06,924 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
----------------------------------------
Exception occurred during processing of request from ('127.0.0.1', 50894)
Traceback (most recent call last):
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 317, in _handle_request_noblock
    self.process_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 348, in process_request
    self.finish_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 361, in finish_request
    self.RequestHandlerClass(request, client_address, self)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 755, in __init__
    self.handle()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 438, in handle
    self.handle_one_request()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 404, in handle_one_request
    self.raw_requestline = self.rfile.readline(65537)
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socket.py", line 718, in readinto
    return self._sock.recv_into(b)
           ^^^^^^^^^^^^^^^^^^^^^^^
ConnectionResetError: [Errno 54] Connection reset by peer
----------------------------------------
2025-09-18 16:01:22,201 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:24,023 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:24,880 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:28,252 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:36,884 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:38,349 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:39,795 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:42,458 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:44,812 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:46,777 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:49,219 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:50,893 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:53,217 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:01:54,236 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:02,553 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:04,372 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:10,619 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:12,564 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:14,827 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:16,532 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:18,373 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:19,878 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:20,870 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:31,423 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:33,901 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:34,779 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:36,340 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:39,081 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:40,104 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:43,208 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:44,816 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:45,825 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:48,773 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:02:52,191 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:03:02,560 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
2025-09-18 16:03:03,586 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
----------------------------------------
Exception occurred during processing of request from ('127.0.0.1', 51281)
Traceback (most recent call last):
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 317, in _handle_request_noblock
    self.process_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 348, in process_request
    self.finish_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 361, in finish_request
    self.RequestHandlerClass(request, client_address, self)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 755, in __init__
    self.handle()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 438, in handle
    self.handle_one_request()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 404, in handle_one_request
    self.raw_requestline = self.rfile.readline(65537)
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socket.py", line 718, in readinto
    return self._sock.recv_into(b)
           ^^^^^^^^^^^^^^^^^^^^^^^
ConnectionResetError: [Errno 54] Connection reset by peer
----------------------------------------
2025-09-18 16:03:04,669 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
----------------------------------------
Exception occurred during processing of request from ('127.0.0.1', 51283)
Traceback (most recent call last):
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 317, in _handle_request_noblock
    self.process_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 348, in process_request
    self.finish_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 361, in finish_request
    self.RequestHandlerClass(request, client_address, self)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 755, in __init__
    self.handle()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 438, in handle
    self.handle_one_request()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 404, in handle_one_request
    self.raw_requestline = self.rfile.readline(65537)
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socket.py", line 718, in readinto
    return self._sock.recv_into(b)
           ^^^^^^^^^^^^^^^^^^^^^^^
ConnectionResetError: [Errno 54] Connection reset by peer
----------------------------------------
2025-09-18 16:03:11,849 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
----------------------------------------
Exception occurred during processing of request from ('127.0.0.1', 51284)
Traceback (most recent call last):
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 317, in _handle_request_noblock
    self.process_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 348, in process_request
    self.finish_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 361, in finish_request
    self.RequestHandlerClass(request, client_address, self)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 755, in __init__
    self.handle()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 438, in handle
    self.handle_one_request()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 404, in handle_one_request
    self.raw_requestline = self.rfile.readline(65537)
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socket.py", line 718, in readinto
    return self._sock.recv_into(b)
           ^^^^^^^^^^^^^^^^^^^^^^^
ConnectionResetError: [Errno 54] Connection reset by peer
----------------------------------------
2025-09-18 16:03:16,973 - [Ship Proxy] - INFO - Processing queued request for: http://httpbin.org/post
----------------------------------------
Exception occurred during processing of request from ('127.0.0.1', 51290)
Traceback (most recent call last):
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 317, in _handle_request_noblock
    self.process_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 348, in process_request
    self.finish_request(request, client_address)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 361, in finish_request
    self.RequestHandlerClass(request, client_address, self)
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socketserver.py", line 755, in __init__
    self.handle()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 438, in handle
    self.handle_one_request()
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/http/server.py", line 404, in handle_one_request
    self.raw_requestline = self.rfile.readline(65537)
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/socket.py", line 718, in readinto
    return self._sock.recv_into(b)
           ^^^^^^^^^^^^^^^^^^^^^^^
ConnectionResetError: [Errno 54] Connection reset by peer