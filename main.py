import os

LINE = "I checked the calendar twice — it said Saturday, so I let you sleep. It lied. It was Monday."

MAX_CHARS = 100


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-100 characters"
    assert "\n" not in text, "entry must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == text, "entry must round-trip as UTF-8"
    assert len(raw) == len(text.encode("utf-8")), "no extra bytes written"


if __name__ == "__main__":
    main()
