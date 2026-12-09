"""Reproduce the FNIRSI HS-02A Ukrainian Beta 1.0 image locally."""
import argparse
import hashlib
import json
from pathlib import Path


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    patch = json.loads(Path(__file__).with_name("patch.json").read_text(encoding="utf-8"))
    data = bytearray(args.original.read_bytes())
    if len(data) != patch["size"] or sha256(data) != patch["sha256_original"]:
        parser.error("Original firmware size or SHA-256 mismatch. No output written.")
    if args.output.resolve() == args.original.resolve() or args.output.exists():
        parser.error("Output must be a new file, distinct from the original.")
    for change in patch["changes"]:
        offset = change["offset"]
        payload = bytes.fromhex(change["data"])
        if not 0 <= offset <= len(data) - len(payload):
            parser.error("Patch offset out of bounds.")
        data[offset:offset + len(payload)] = payload
    if sha256(data) != patch["sha256_ukr"]:
        parser.error("Output SHA-256 mismatch. No output written.")
    with args.output.open("xb") as f:
        f.write(data)
    print(f"SHA-256: {sha256(data)}")
    print(f"Created: {args.output}")


if __name__ == "__main__":
    main()
