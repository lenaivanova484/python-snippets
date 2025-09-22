"""turn an arbitrary string into a url-safe slug."""
import re
import unicodedata


def slugify(value: str) -> str:
    value = unicodedata.normalize("NFKD", value)
    value = value.encode("ascii", "ignore").decode("ascii")
    value = value.lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-")


if __name__ == "__main__":
    print(slugify("Hello, World!"))
    print(slugify("Café au lait"))
    print(slugify("  multiple   spaces  "))
