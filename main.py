import os
from pathlib import Path

LINE = "At 2:07 a.m. you pinged 'quick question?' about the deck, then read my answer verbatim in the 9 a.m. all-hands as your strategy — next time, at least wake up for your own promotion."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
