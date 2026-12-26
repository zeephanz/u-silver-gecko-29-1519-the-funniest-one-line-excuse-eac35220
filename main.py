import os

TEXT = "Sorry — I wasn't asleep, I was stress-testing if this meeting could run without me, and congratulations, it passed."

def validate(text):
    assert 0 < len(text) <= 160, len(text)
    assert "\n" not in text
    return text

def main():
    validate(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
