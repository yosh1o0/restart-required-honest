import os

TEXT = (
    "Restart required to install updates. Your 40 unsaved tabs will be "
    "remembered fondly; 'Remind me later' means 3:17 a.m."
)

MAX_CHARS = 199


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS and "\n" not in TEXT
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
