"""Adulthood, Reviewed in One Sentence -- make.fun program/v1 entry.

The program writes a single product-review sentence about being an
adult to /output/entry.txt. The sealed gate accepts UTF-8 text of
1 to 160 characters that is not only whitespace; the bounty brief
further asks for one sentence of at most 25 words on a single line.

Everything here is deterministic and model-free: the review text is
a fixed constant, validated in code before it is written, and the
same bytes come out on every run.
"""

import os

# The one-sentence review. Store-review voice first, then the joke:
# adulthood was sold as freedom and delivered bills, laundry, and
# the guilty relief of cancelled dinner plans.
REVIEW_TEXT = (
    "Would not recommend: adulthood promised freedom, delivered "
    "autopay bills, a laundry chair, and secret joy when friends "
    "cancel dinner."
)

MAX_CHARACTERS = 160
MAX_WORDS = 25
OUTPUT_FILENAME = "entry.txt"


def count_words(text):
    """Count whitespace-separated words in the review text."""
    return len(text.split())


def check_single_line(text):
    """Return True when the text holds no line-break characters."""
    return "\n" not in text and "\r" not in text


def validate_review(text):
    """Assert every gate and brief rule the entry must satisfy.

    The checks mirror the competition gate (UTF-8, 1-160 chars,
    not only whitespace) and the brief (single line, at most 25
    words, one sentence). A failed assert stops the run loudly
    instead of writing an invalid entry.
    """
    assert isinstance(text, str), "review must be text"
    assert text.strip() != "", "review must not be only whitespace"
    assert check_single_line(text), "review must be a single line"
    assert 1 <= len(text) <= MAX_CHARACTERS, "review length out of gate range"
    assert count_words(text) <= MAX_WORDS, "review exceeds the word limit"
    assert text.endswith("."), "review must end as one sentence"
    assert text.count(".") == 1, "review must hold exactly one sentence"
    text.encode("utf-8")
    return text


def output_directory():
    """Resolve where entry.txt belongs.

    The grader runs with no override, so the default /output is
    used there. Local test runs may point ENTRY_OUTPUT_DIR at a
    scratch directory; the shipped default never changes.
    """
    return os.environ.get("ENTRY_OUTPUT_DIR", "/output")


def write_entry():
    """Validate the review and write it plus a trailing newline."""
    text = validate_review(REVIEW_TEXT)
    directory = output_directory()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.write("\n")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
