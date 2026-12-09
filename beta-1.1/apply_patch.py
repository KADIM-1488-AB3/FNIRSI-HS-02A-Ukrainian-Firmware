"""Build the tested FNIRSI HS-02A Ukrainian Beta 1.1 from exact stock."""
import argparse
import hashlib
import json
from pathlib import Path

def digest(data):
    return hashlib.sha256(data).hexdigest()

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("original", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()
    m = json.loads(Path(__file__).with_name("manifest.json").read_text(encoding="utf-8"))
    data = bytearray(args.original.read_bytes())
    if len(data) != m["size"] or digest(data) != m["sha256_original"]:
        p.error("Stock size or SHA-256 mismatch; no output written.")
    if args.output.exists() or args.output.resolve() == args.original.resolve():
        p.error("Output must be a new, distinct file.")
    last = count = 0
    for r in m["ranges"]:
        o = r["offset"]
        new = bytes.fromhex(r["new"])
        if not new or not last <= o <= len(data) - len(new):
            p.error("Invalid patch range.")
        if any(a == b for a, b in zip(data[o:o+len(new)], new)):
            p.error("Unexpected unchanged byte in patch range.")
        data[o:o+len(new)] = new
        last = o + len(new)
        count += len(new)
    if count != m["changed_bytes"] or digest(data) != m["sha256_ukr"]:
        p.error("Output SHA-256 mismatch; no output written.")
    with args.output.open("xb") as f:
        f.write(data)
    print(digest(data), args.output)

if __name__ == "__main__":
    main()
