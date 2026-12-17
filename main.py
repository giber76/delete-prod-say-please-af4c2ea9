"""Write the one-line entry for 'Delete Prod, Say Please'."""

import os

LINE = (
    "Please forgive me: I deleted production by mistake, entirely "
    "my fault; I'll stay all night to help restore it, and I've "
    "already apologised to the backups for waking them."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
