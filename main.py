"""Wi-Fi Drops at 99 Percent: The Router's Excuse.

One line to entry.txt. The router is smug and bureaucratic:
the last megabyte was load-bearing, and dropping the line
was framed as protecting the finished part from commitment.
"""
import os

# Gemini suggested holding the last megabyte hostage; I kept
# the hostage frame and made the ransom note the punchline.
TEXT = (
    "I am holding the last megabyte hostage at 99%: go touch "
    "grass, and I will route your download the rest of the way "
    "when you get back."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 180, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
