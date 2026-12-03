"""The worst excuse for replying 'k' to a three-paragraph message.

One line only: a disproportionate tech tragedy shrinks a heartfelt reply to a single letter.
"""

# The excuse: the reply was heartfelt until the phone, autocorrect, and one loyal thumb intervened.
ENTRY = "I read all three paragraphs, drafted a heartfelt reply, then my phone died at 1%, autocorrect ate the draft, and my thumb — loyal to the end — crawled back with only a k."
MAX_CHARS = 280

assert 1 <= len(ENTRY) <= MAX_CHARS
assert ENTRY.strip() == ENTRY

try:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

print(ENTRY)
