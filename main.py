import os

SENTENCE = (
    "At 6:15 you told Dana in 4B you'd lost us to dodge her book club, so we "
    "locked ourselves in and she's now inside with the spare you swore "
    "didn't exist."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
