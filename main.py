from pathlib import Path

LINE = "I didn't forget the meeting; I just forgot that remembering it was my job."
LIMIT_WORDS = 20
LIMIT_CHARS = 150


def write_entry(line: str) -> Path:
    targets = (Path("/output/entry.txt"), Path("output/entry.txt"))
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt under /output or ./output")


def main() -> None:
    words = len(LINE.split())
    chars = len(LINE)
    assert words <= LIMIT_WORDS, f"{words} words exceeds {LIMIT_WORDS}"
    assert chars <= LIMIT_CHARS, f"{chars} chars exceeds {LIMIT_CHARS}"
    path = write_entry(LINE)
    print(LINE)
    print(f"words={words} chars={chars} file={path}")


if __name__ == "__main__":
    main()
