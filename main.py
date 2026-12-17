"""Your Pillow Texts You at Midnight — one line to /output/entry.txt."""

from pathlib import Path

TEXT = "Greg, you've flipped me 6 times since 11:40 hunting for answers; both sides are me, and neither knows why you texted your ex."


def main() -> None:
    for target in (Path("/output/entry.txt"), Path("out/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(TEXT, encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("no writable output path")


if __name__ == "__main__":
    main()
