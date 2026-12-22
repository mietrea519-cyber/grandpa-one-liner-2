import os

LINE = (
    "Put my hearing aids in the wrong ears and now I can hear yesterday. "
    "Your grandma was right about everything. Do NOT tell her, "
    "she'll want it in writing. -Grandpa"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
