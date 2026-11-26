import os
import sys

ENTRY = "I've seen your commit history. I'll be discreet."


def main():
    text = ENTRY
    length = len(text)
    if not text.strip() or not 1 <= length <= 200:
        print("invalid entry: length=%d whitespace_only=%s" % (length, not text.strip()), file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print("LEN=%d" % length)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())