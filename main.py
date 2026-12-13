# A small act of love, left where the morning will find it.
import os

NOTE = "I put your glasses exactly where you swore you left them, so today you get to be right."


def main():
    configured_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = configured_dir if configured_dir else "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    note_text = NOTE.rstrip("\r\n") + "\n"
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(note_text)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
