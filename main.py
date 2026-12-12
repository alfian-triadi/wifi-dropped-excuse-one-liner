import os

LINE = "I'm not dropping you, I'm seeing other frequencies — mostly the neighbour's microwave, which never asks me for 4K."


def main() -> None:
    assert len(LINE) <= 200 and "\n" not in LINE, "one line, at most 200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
