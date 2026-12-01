import os

ENTRY = "Sorry about your keyboard, but you set a full cup of coffee in my path to the window, and I do not detour for beverages."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt mismatch"
    assert 1 <= len(written) <= 200, "gate: length"
    assert written.strip(), "gate: whitespace only"
    assert "\n" not in written and "\r" not in written, "gate: single line"
    assert written.endswith(".") and written.count(".") == 1, "gate: one sentence"


if __name__ == "__main__":
    main()
