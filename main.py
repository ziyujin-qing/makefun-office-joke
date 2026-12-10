"""One-sentence office joke entry for make.fun.

Writes exactly one original office-life joke, in a single sentence
under 200 characters, to /output/entry.txt.
"""
import os

JOKE = (
    "My boss asked me to dress for the job I want, so I came in as the "
    "office printer \u2014 noisy, jammed, and only working when someone "
    "threatens to replace me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
