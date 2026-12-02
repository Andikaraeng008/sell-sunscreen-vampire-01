import os

LINE = "I am 847 years old, I used to burst into flames in 4 seconds, and this SPF 5000 is the first sunscreen that lets me attend my own beach wedding."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
