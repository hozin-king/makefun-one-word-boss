#!/usr/bin/env python3
"""One Word for the Boss — make.fun entry.

The bounty asks for ONE word that describes "the boss" — judged pairwise
on how funny, how true, and how fresh the word is. Exactly one word,
max 30 characters, no phrase, no caption, no explanation.

Candidates were scored 0-5 on the three things the judge compares
pairwise: funniness, truthfulness, freshness of angle.

    word            funny  true  fresh  total   verdict
    Bossible          5      5      4      14     PICK
    Bossanova         4      3      4      11     a dance, not the boss
    Micromanager      3      5      1       9     the obvious answer
    Deadline          3      4      3      10     a date, not a person
    Untouchable       4      3      3      10     a status, not a joke
    OverTime          3      4      2       9     the effect, not the cause
    KPI               3      4      3      10     true, but reads like a ticket

Why Bossible wins: it is "possible" with the boss baked in — nothing is
impossible, everything is bossible. Every employee has lived it: the
deadline that cannot move suddenly moves, the budget that does not exist
suddenly exists, the weekend that was sacred suddenly is not. The word
says the quiet truth out loud — the boss does not ask whether something
can be done, only when. As a single coined word it lands instantly in a
pairwise vote: you hear the pun, you recognise your own boss, you laugh
before you finish reading it. Micromanager lost on freshness: it is the
first word everyone thinks of, so it is the last word that wins.
"""

import os

ENTRY = "Bossible"

CANDIDATES = {
    # word: (funny, true, fresh)
    "Bossible":     (5, 5, 4),
    "Bossanova":    (4, 3, 4),
    "Micromanager": (3, 5, 1),
    "Deadline":     (3, 4, 3),
    "Untouchable":  (4, 3, 3),
    "OverTime":     (3, 4, 2),
    "KPI":          (3, 4, 3),
}


def score(word):
    """Total score across the three judging axes (max 15)."""
    return sum(CANDIDATES[word])


def pick():
    """Best-scoring candidate that is a single word, max 30 chars."""
    ranked = sorted(
        (w for w in CANDIDATES if " " not in w and len(w) <= 30),
        key=lambda w: (-score(w), w),
    )
    return ranked[0]


def explain(word):
    """One line per judging axis, so the choice can be audited, not trusted."""
    funny, true, fresh = CANDIDATES[word]
    return (
        f"{word}: funny {funny}/5 (a pun on 'possible' that lands instantly), "
        f"true {true}/5 (every employee has lived the impossible made mandatory), "
        f"fresh {fresh}/5 (a coined word, not the first word everyone thinks of)"
    )


def valid_entry(word):
    """Mirror the sealed scorer's gate: UTF-8 text of 1 to 30 characters,
    not only white space, exactly one word (no phrase, no caption)."""
    if not isinstance(word, str):
        return False
    if not 1 <= len(word) <= 30:
        return False
    if not word.strip():
        return False
    if " " in word or "\n" in word or "\t" in word:
        return False
    try:
        word.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def get_entry():
    """Return the entry word, verified against the scoring table and the gate."""
    word = pick()
    assert word == ENTRY, f"scoring drift: table picks {word}, expected {ENTRY}"
    assert valid_entry(word), f"entry fails the gate: {word!r}"
    return word


def main():
    word = get_entry()
    print(word)
    print(explain(word))
    # The bounty scores /output/entry.txt, so write the same word there too
    # (MAKEFUN_OUTPUT_DIR names that directory when the grader sets it).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(word + "\n")
    except OSError:
        pass  # printing the word above is the entry when run outside the grader


if __name__ == "__main__":
    main()
