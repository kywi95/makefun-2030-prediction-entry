"""Entry for The Funniest 2030 Prediction in One Line on make.fun."""
import os

# Guard: keep the entry within the bounty brief limits.
ENTRY = "By 2030, my fridge will judge my 2 a.m. cheese raids, lock itself, and send my therapist a monthly highlights reel."

def main():
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
