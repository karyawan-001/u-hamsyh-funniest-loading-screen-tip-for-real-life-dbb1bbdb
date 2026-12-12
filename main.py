import os

TIP = "Tip: Ball up that fitted sheet with confidence; adulthood, mercifully, has no linen-closet inspection."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
