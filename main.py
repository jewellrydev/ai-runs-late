"""One Line, One Excuse: The AI Runs Late.

Writes one funny late-for-work excuse in an AI assistant's voice
to /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry I'm late — my 8:59 update rebooted at 9:00, and the "
    "printer has filed a complaint with HR."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
