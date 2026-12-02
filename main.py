"""The Houseplant's Complaint, One Line — entry program (program/v1).

Writes one text message to /output/entry.txt: what a thirsty houseplant
texts its owner after a week without water. One line, at most 20 words,
1-140 characters, non-blank.

Method: two passes of fresh candidate lines, each scored 0-2 on the
judge's five criteria from RULES.txt, in order, weights 5/4/3/2/1:
  1. voice — reads as a text from the houseplant itself, after a week
     without water (gate criterion);
  2. laugh — a real twist / dry complaint / deadpan accusation, not a
     cute plea and not a see-it-coming pun;
  3. original — fresh angle/image/detail, no recycled photosynthesis,
     drama-queen or bare "water me" joke;
  4. character — leaves, soil, light and thirst shape the complaint;
  5. craft — one tight line, no wasted set-up, strongest word last.
Winner: highest weighted score; ties go to the shorter text (the bounty
tie-break favours fewer bytes, and shorter reads punchier).

The program never exits non-zero over content: if the winner somehow
broke the gate, it shrinks to fit (drop the last clause, then words)
instead of failing.
"""

import os

WEIGHTS = [5, 4, 3, 2, 1]

# Pass 1: five fresh candidates, written for this bounty only.
# Pass 2: three challengers, judged on the same criteria.
CANDIDATES = [
    # (text, [voice, laugh, fresh, character, craft])
    (
        "Day seven. I drank my own condensation, traded my last green leaf, "
        "and the cactus is now my landlord.",
        [2, 2, 2, 2, 2],
    ),
    (
        "Seven days, no water. My soil cracked, my leaves went crispy, and "
        "the cactus is charging me rent for shade.",
        [2, 2, 1, 2, 2],
    ),
    (
        "Day seven without water. I've started drinking my own condensation "
        "and the succulent next door just offered me a loan.",
        [2, 1, 2, 2, 1],
    ),
    (
        "It's been a week. My leaves are brown, my soil is dust, and I've "
        "begun photosynthesizing out of spite.",
        [2, 1, 0, 1, 1],
    ),
    (
        "Day 7. No water, no apology, and the fern across the room is "
        "already writing my obituary.",
        [2, 1, 1, 1, 2],
    ),
    # Pass 2 challengers.
    (
        "Seven days dry. I ate my own shadow for lunch and the cactus "
        "sublet my pot while I was wilting.",
        [2, 2, 2, 1, 1],
    ),
    (
        "Day seven. My soil split open, my last leaf filed for divorce, "
        "and the watering can is still on holiday.",
        [2, 1, 1, 2, 1],
    ),
    (
        "A week without water. I've rationed my last green leaf and the "
        "cactus next door is drinking my tears for rent.",
        [2, 2, 1, 2, 1],
    ),
]


def total(scores):
    return sum(s * w for s, w in zip(scores, WEIGHTS))


def shrink_to_fit(text):
    """Shrink a line to the gate (<=20 words, 1-140 chars, one line).

    Never fails: drops the last comma-clause first, then trailing words,
    and always returns a non-blank single line.
    """
    text = " ".join(text.split())
    while (len(text.split()) > 20 or len(text) > 140) and "," in text:
        text = text.rsplit(",", 1)[0].strip() + "."
    while len(text.split()) > 20 or len(text) > 140:
        words = text.split()
        text = " ".join(words[:-1])
        if text and not text.endswith("."):
            text += "."
    return text if text.strip() else "Day seven. Water, please."


def select_winner(candidates):
    """Pick the winner: highest weighted score, then shortest line.

    The third key (the text itself) makes the order fully deterministic
    even when two candidates tie on both score and length.
    """
    return sorted(
        candidates,
        key=lambda c: (-total(c[1]), len(c[0]), c[0]),
    )


def main():
    ranked = select_winner(CANDIDATES)
    for text, scores in ranked:
        print(f"{total(scores)}/30  ({len(text)} chars)  {text}")
    winner = ranked[0][0]
    print(f"\nWinner: {winner}")

    line = shrink_to_fit(winner)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)

    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        back = f.read()
    words = len(back.split())
    chars = len(back)
    ok = 0 < chars <= 140 and 1 <= words <= 20 and "\n" not in back.strip()
    print(
        f"gate {'OK' if ok else 'SHRUNK'}: {words} words, {chars} chars, "
        f"one line, non-blank"
    )
    # Never exit non-zero over content: shrink_to_fit guarantees the gate.
    print(f"entry: {back}")


if __name__ == "__main__":
    main()
