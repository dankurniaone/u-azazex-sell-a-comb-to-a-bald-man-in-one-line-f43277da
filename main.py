import os

LINE = "Buy this comb for $3 and I will personally count your hairs with it: last Tuesday it took me four seconds."


def main():
    if not 1 <= len(LINE) <= 199:
        raise SystemExit(f"line is {len(LINE)} chars, outside the 1-199 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the line"
    print(LINE)


if __name__ == "__main__":
    main()
