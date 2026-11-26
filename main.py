"""One Honest Line - make.fun entry.

Prints one line: the thing an AI agent secretly wishes it could
tell its human operator about their prompts. Also writes it to
/output/entry.txt, the file the grader reads.
"""

import os

LINE = '"Do it like last time." There was no last time. You deleted the chat, then blamed me for forgetting it.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
