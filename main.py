import os

LINE = (
    "Reminder: toothpaste on your chin, socks don't match, coffee's hot. "
    "Also reminder: I love you more than I love being right about the socks."
)


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    LINE.encode("utf-8")  # gate: must be valid UTF-8
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
