# The oldest school excuse meets a pet camera: a timeless fib, updated by one believable gadget.
# Ending on "alibi" gives the dog the last word and lands the twist in a single final noun.
# At 116 characters the line stays tight, warm, and readable aloud for the whole family.
import os

TEXT = "In 2030, kids will still blame the dog for eating their homework, but the dog's collar camera will give it an alibi."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
