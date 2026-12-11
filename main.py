import os

ENTRY = "refactor: renamed every variable to something meaningful, deleted the tests that disagreed, and the app now runs beautifully, just not the app you had."
MAX_CHARS = 160


def validate(text):
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters")
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))


if __name__ == "__main__":
    main()
