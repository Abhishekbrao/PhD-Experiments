"""Restore the original data files after cloning.

- Joins cnndm-summaries/train/Query-Training.source.gz.part* into one file
  and decompresses it to Query-Training.source (the 1.16 GB training articles).
- Decompresses every other *.gz file next to itself.

Usage (from the repository root):  python3 scripts/unpack_data.py
Add --keep to keep the .gz files after unpacking.
"""
import glob
import gzip
import os
import shutil
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cnndm-summaries")
keep = "--keep" in sys.argv


def gunzip_stream(src_stream, dst_path):
    with gzip.GzipFile(fileobj=src_stream) as gz, open(dst_path, "wb") as out:
        shutil.copyfileobj(gz, out, 16 * 1024 * 1024)


class Concat:
    """Read several files as one stream."""

    def __init__(self, paths):
        self.files = [open(p, "rb") for p in paths]

    def read(self, n=-1):
        out = b""
        while self.files and (n < 0 or len(out) < n):
            chunk = self.files[0].read(-1 if n < 0 else n - len(out))
            if chunk:
                out += chunk
            else:
                self.files.pop(0).close()
        return out


# 1. split training articles
parts = sorted(glob.glob(os.path.join(ROOT, "train", "Query-Training.source.gz.part*")))
if parts:
    dst = os.path.join(ROOT, "train", "Query-Training.source")
    print(f"Joining {len(parts)} parts -> {dst}")
    gunzip_stream(Concat(parts), dst)
    if not keep:
        for p in parts:
            os.remove(p)

# 2. every other .gz file
for gz_path in sorted(glob.glob(os.path.join(ROOT, "**", "*.gz"), recursive=True)):
    dst = gz_path[:-3]
    print(f"Unpacking {gz_path} -> {dst}")
    with open(gz_path, "rb") as f:
        gunzip_stream(f, dst)
    if not keep:
        os.remove(gz_path)

print("Done.")
