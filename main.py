"""Funniest One-Line Review of Being Human Wins."""

LINE = "One star: the body needs charging every night, the brain replays embarrassing moments from 2014, and there is no skip button for Mondays."
MAX_CHARS = 180


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1..{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")


def main() -> None:
    validate(LINE)
    data = LINE.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != data:
        raise RuntimeError("read-back mismatch: /output/entry.txt != LINE bytes")
    print(LINE)


if __name__ == "__main__":
    main()
