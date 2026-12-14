import os

ENTRY = (
    "Upload failed at 99%: our limit is 10 MB, and the sample file on our "
    "own help page is 12 MB, so we reject our own example. Shrink yours "
    "under 10 MB; we're fixing the page we never tested."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
