"""Write the one-line sick-day excuse to /output/entry.txt."""

import os

ENTRY = (
    "Boss, I can't come in: I sneezed once and my smartwatch logged "
    "a workout, a fall, and a cry for help."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    line = ENTRY.strip()
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
