import requests
import threading
import time
import json

PROXY_URL = "http://localhost:8080"
TARGET_URL = "http://httpbin.org/post"
SEQUENTIAL_REQUESTS = 100
CONCURRENT_REQUESTS = 20


proxies = {
    "http": PROXY_URL,
    "https": PROXY_URL,
}

def send_post_request(request_id):

    payload = {
        "name": request_id
    }
    
    try:
        response = requests.post(TARGET_URL, data=payload, proxies=proxies, timeout=100)
        
        if response.status_code == 200:
            response_json = response.json()
            received_name = response_json.get("form", {}).get("name")
            
            if received_name == request_id:
                print(f"Request '{request_id}': SUCCESS (Status: {response.status_code})")
                return True
            else:
                print(f"Request '{request_id}': FAILED - Mismatched name in response. Got '{received_name}'")
                return False
        else:
            print(f"Request '{request_id}': FAILED (Status: {response.status_code})")
            return False

    except requests.exceptions.RequestException as e:
        print(f"Request '{request_id}': FAILED with exception: {e}")
        return False

def run_sequential_test():
    print(f"\n--- Starting Sequential Test ({SEQUENTIAL_REQUESTS} requests) ---\n")
    success_count = 0
    start_time = time.time()
    
    for i in range(SEQUENTIAL_REQUESTS):
        if send_post_request(f"seq_{i}"):
            success_count += 1
            
    end_time = time.time()
    duration = end_time - start_time
    
    print("\n--- Sequential Test Complete ---")
    print(f"Results: {success_count} / {SEQUENTIAL_REQUESTS} successful requests.")
    print(f"Total time: {duration:.2f} seconds.")
    print(f"Average time per request: {duration / SEQUENTIAL_REQUESTS:.2f} seconds.")

def run_concurrent_test():
    print(f"\n--- Starting Concurrent Test ({CONCURRENT_REQUESTS} requests) ---\n")
    threads = []
    results = []
    start_time = time.time()
    
    def thread_wrapper(request_id):
        result = send_post_request(request_id)
        results.append(result)
    
    for i in range(CONCURRENT_REQUESTS):
        thread = threading.Thread(target=thread_wrapper, args=(f"conc_{i}",))
        threads.append(thread)
        thread.start()
        print(f"Thread for request 'conc_{i}' started...")
        
    for thread in threads:
        thread.join()
        
    end_time = time.time()
    duration = end_time - start_time
    success_count = sum(1 for r in results if r)
    
    print("\n--- Concurrent Test Complete ---")
    print(f"All {CONCURRENT_REQUESTS} threads have finished.")
    print(f"Total time for all concurrent requests: {duration:.2f} seconds.")
    print(f"Results: {success_count} / {CONCURRENT_REQUESTS} requests succeeded.")
    print("Check logs above for individual request success/failure.")


if __name__ == "__main__":
    print("Starting intensive proxy test...")
    # run_sequential_test()
    time.sleep(2)
    run_concurrent_test()
    print("\nAll tests finished.")