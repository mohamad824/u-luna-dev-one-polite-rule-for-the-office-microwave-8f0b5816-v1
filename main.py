import os

RULE = "Please, for the love of all that is clean, no fish. The microwave remembers. So do we. (0:01 is not a timer; it is a confession.)"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RULE)

if __name__ == "__main__":
    main()
