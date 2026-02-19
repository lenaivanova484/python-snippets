"""hash a file in chunks so big files don't blow up memory."""
import hashlib
import sys


def hash_file(path: str, algo: str = "sha256", chunk_size: int = 65536) -> str:
    h = hashlib.new(algo)
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            h.update(chunk)
    return h.hexdigest()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python hash_file.py <path> [algo]")
        sys.exit(1)
    algo = sys.argv[2] if len(sys.argv) > 2 else "sha256"
    print(hash_file(sys.argv[1], algo))
