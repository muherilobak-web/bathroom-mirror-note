# A small act of love, left where the morning will find it.
import os

NOTE = "I put your glasses exactly where you swore you left them, so today you get to be right."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
