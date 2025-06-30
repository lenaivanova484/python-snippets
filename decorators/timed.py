"""tiny @timed decorator that prints how long a function took."""
import time
from functools import wraps


def timed(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            elapsed = time.perf_counter() - start
            print(f"{fn.__name__} took {elapsed * 1000:.2f}ms")
    return wrapper


@timed
def slow_add(a, b):
    time.sleep(0.05)
    return a + b


if __name__ == "__main__":
    print(slow_add(2, 3))
