import os

LINE = 'Dad, the good towel is yours today. I hid the scratchy one behind the bleach like a criminal with standards.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
