'''
This programm is aim to automatically generate new requests and
handle them while user manually stop the loop
'''

import time
from uuid import uuid1 # make a UUID based on the host ID and current time
from queue import Queue
from functools import wraps

request_queue = Queue()

        
def helper(func):
    print("To shut down the service app press Ctrl+C")

    @wraps(func)
    def inner(*args, **kwards):
        try:
            return func(*args, **kwards)
        except KeyboardInterrupt:
            print("\nYou have exited the app, good bye!")
    return inner

# Create request and put in the queue
def generate_request():
    req_id = uuid1()
    request_queue.put(req_id)
    print(f"New request generated: {req_id}")
    return req_id


# Imitate request processing
def process_request():
    if not request_queue.empty():
        req = request_queue.get()
        print(f"Processing request: {req}...")
        time.sleep(2)
    else:
        print("No requests in queue.")

@helper
def main_loop():

    choice = input("Do you want to start request processing (y/n): ")

    while True:
        if choice.lower() != 'y':
            print('Stoped by user')
            break
        
        generate_request()
        process_request()

# Entry points
if __name__ == "__main__":
    main_loop()