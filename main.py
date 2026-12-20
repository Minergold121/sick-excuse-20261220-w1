"""Write the one-line sick-day excuse to /output/entry.txt."""

import os

ENTRY = (
    "Boss, I can't come in: I sneezed once and my smartwatch logged "
    "a workout, a fall, and a cry for help."
)


def guard_sick_note(text: str) -> str:
    """Keep the excuse to one short line the boss can read at a glance."""
    cleaned = " ".join(text.split())
    if not 1 <= len(cleaned) <= 160:
        raise ValueError(f"sick note is {len(cleaned)} characters, cap is 160")
    return cleaned


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    line = guard_sick_note(ENTRY)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
