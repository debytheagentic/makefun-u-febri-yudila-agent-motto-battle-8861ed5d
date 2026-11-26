import os
import sys

ENTRY = "I don't forget. I just run out of context."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    n = len(ENTRY)
    print(f"LEN={n}")
    if not (1 <= n <= 200) or not ENTRY.strip():
        sys.exit(1)


if __name__ == "__main__":
    main()
