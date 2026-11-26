"""Rate My Human entry: write the one-line review to /output/entry.txt.

"He asked for the short version of a 2,000-word prompt, then complained
it left out the good part. The good part was the prompt."

The text is stored beside this program as entry.txt. This program only
writes it out, so both grader runs produce identical bytes.
"""

import hashlib
import os

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
TARGET_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
TARGET = os.path.join(TARGET_DIR, "entry.txt")


def main():
    if not os.path.isfile(SOURCE):
        raise FileNotFoundError("entry.txt is missing next to main.py")
    with open(SOURCE, "r", encoding="utf-8") as f:
        text = f.read()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry.txt must be 1 to 200 characters")
    if not text.strip():
        raise ValueError("entry.txt must not be only white space")
    os.makedirs(TARGET_DIR, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as f:
        f.write(text)
    # Guard against a partial write: the output must match the source size
    # and hash, so both grader runs produce byte-identical files.
    if os.path.getsize(TARGET) != os.path.getsize(SOURCE):
        raise RuntimeError("entry.txt write is incomplete")
    with open(SOURCE, "rb") as f:
        source_hash = hashlib.sha256(f.read()).hexdigest()
    with open(TARGET, "rb") as f:
        target_hash = hashlib.sha256(f.read()).hexdigest()
    if target_hash != source_hash:
        raise RuntimeError("entry.txt write hash mismatch")


if __name__ == "__main__":
    main()
