"""context manager that temporarily changes the working directory."""
import os
from contextlib import contextmanager


@contextmanager
def chdir(path: str):
    prev = os.getcwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(prev)


if __name__ == "__main__":
    print("before:", os.getcwd())
    with chdir("/tmp"):
        print("inside:", os.getcwd())
    print("after:", os.getcwd())
