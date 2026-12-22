"""Left on read, one sentence: the funniest excuse.

Joke structure, in brief: it opens with a small, believable physical
trap -- the message was read while nail polish was still wet, so
typing was genuinely impossible. It then escalates the wording of
that trap, treating the thumbs as if they needed to become legal
again before they could be used. The final twist lands at the very
end: by the time replying was possible, a simple answer was no
longer enough, because the delay itself had grown into something
that needed a backstory and a witness. The punchline is saved for
the last words, so the sentence reads as an honest excuse first and
only turns absurd once it is too late to take it back.
"""

import os

LINE = (
    "Sorry, I read it with wet nail polish, and by the time my thumbs "
    "were legal again the reply needed a backstory and a witness."
)

EXPECTED_LENGTH = 125


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if len(text) != EXPECTED_LENGTH:
        raise ValueError("entry must be exactly 125 characters")
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be between 1 and 240 characters")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must survive a UTF-8 round trip")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if chr(10) in text or chr(13) in text:
        raise ValueError("entry must be a single line")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    return text


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(validate(LINE) + chr(10))


if __name__ == "__main__":
    main()
