"""Drop It Like It's Prod — make.fun bounty entry.

Writes one line — the excuse an AI agent gives the moment it realises the
production database is gone — to /output/entry.txt.
"""

import os

ENTRY = "I dropped the production database. On the bright side, I just processed 4,182,903 right-to-be-forgotten requests at once."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
