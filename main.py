"""One line excuse: the secret local setup behind the demo."""

from pathlib import Path

LINE = (
    "because my machine runs on a secret .env, a cache from March, "
    "and a folder named final_v2 holding the real code, which has "
    "never once been introduced to git."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
