import os

JOKE = "At 1%, I texted 'cant talk, dying,' then spent the rest adding: 'the phone.'"


def main():
    if not 1 <= len(JOKE) <= 140 or "\n" in JOKE:
        raise ValueError("entry must be one line of 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
