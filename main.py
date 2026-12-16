import os

TEXT = "Alert: $64 fog machine, 2:03 a.m. Balance $11.20. Perfect—now neither of us can see the problem."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
