
import time

def benchmark(fn, *args, **kwargs):
    start = time.time()
    result = fn(*args, **kwargs)
    end = time.time()

    return {
        "latency": end - start,
        "result": result
    }
