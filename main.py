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
    # Gate: exactly one sentence, 1-199 characters, as the scorer requires.
    assert 1 <= len(JOKE) <= 199, f"joke is {len(JOKE)} chars, must be 1-199"
    assert JOKE.count(".") == 1 and JOKE.endswith("."), "joke must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
