import os

TEXT = (
    "Sorry I'm late: at 7:03 my neighbor's toddler locked my keys "
    "in his toy oven and charged a sticker; his mom witnessed "
    "the 9-minute rescue."
)


def validate(text: str) -> str:
    # Gate from RULES.txt: UTF-8 text of 1 to 160 characters, one line.
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
