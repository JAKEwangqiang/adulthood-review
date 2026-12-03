"""Adulthood, Reviewed in One Sentence — a product review of grown-up life."""

import os


def line():
    """Return the entry line."""
    # No manual, no refunds, and the subscription fee rises every year.
    return "Adulthood arrived with no manual, no refund policy, and a subscription fee that rises every single year."


def main():
    """Print the entry and write it to /output/entry.txt for the grader."""
    text = line()
    print(text)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()


# Entry ready for the Dec-3 batch.
