"""retry decorator with simple exponential backoff."""
import time
from functools import wraps


def retry(times=3, delay=0.5, backoff=2.0, exceptions=(Exception,)):
    def deco(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            d = delay
            last_exc = None
            for attempt in range(times):
                try:
                    return fn(*args, **kwargs)
                except exceptions as e:
                    last_exc = e
                    if attempt == times - 1:
                        break
                    time.sleep(d)
                    d *= backoff
            raise last_exc
        return wrapper
    return deco
