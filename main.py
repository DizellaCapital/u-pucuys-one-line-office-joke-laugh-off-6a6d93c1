"""One-Line Office Joke Laugh-Off entry (86 characters, one line).

Writes a single office joke, one line, to MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt), validates the 1-200 character gate, and
verifies the write by reading it back. Stdlib only, deterministic.
"""

import os

ENTRY = "I put 'fewer meetings' in the suggestion box; HR replied with a meeting to discuss it."


def main():
    text = ENTRY
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == text, "round-trip mismatch"
    print("wrote %d characters to %s" % (len(text), path))


if __name__ == "__main__":
    main()
