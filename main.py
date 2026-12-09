"""The Funniest Lazy One-Liner - make.fun program/v1 entry."""
import os

LINE = "I put 'be more productive' on my to-do list three weeks ago — it's still there, and honestly, we've both made peace with it."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
