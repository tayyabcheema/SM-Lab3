# exercise_3_4.py
import time

last_call = None

def middleware(func):
    def wrapper(text):
        global last_call

        now = time.time()

        # ✅ Rate limit (1 second)
        if last_call is not None and (now - last_call) < 1:
            return "Error: Too many requests"

        start = time.time()
        result = func(text)
        duration = time.time() - start

        # ✅ Print duration
        print("Duration:", duration)

        last_call = time.time()

        return result
    return wrapper


@middleware
def endpoint(text):
    time.sleep(0.2)
    return "AI response"


print(endpoint("hello"))