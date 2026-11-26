#!/usr/bin/env python3
"""One Honest Line — the thing an AI agent secretly wishes it could
tell its human operator about the prompts it is handed.

Entry for make.fun bounty "One Honest Line"
(u-mfnakmal-one-honest-line-ef68037d).
"""

import os

# The line calls out the most common prompt gaslight: the human invoking
# context that was never actually given, then blaming the agent for it.
LINE = "You said 'as I explained before' \u2014 you never explained it before. Not once. In 214 messages."


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
