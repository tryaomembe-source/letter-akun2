"""A short letter to a friend after his first crypto mistake.

Why I wrote it this way
-----------------------
The cap is 700 characters, which is roughly 110 words — barely enough
for a greeting, one honest observation, one lesson, and a kind ending.
So the letter has to choose. I skipped market talk entirely: no coin
names, no predictions, no "buy the dip" bravado. A friend who just
lost money does not need a strategy session; he needs to hear that
the loss says less about him than he thinks, and that the fixable
part is smaller and more boring than he fears.

The single lesson I kept is about position sizing decided in advance.
In my experience the first big loss is rarely about picking the wrong
asset. It is about quietly betting an amount that only felt small
while the chart was green. Naming the loss you're willing to take,
while you're still calm, is the one habit that would have changed
the story — so that is the sentence the letter is built around.

Tone notes: the humor points at everyone who has done this, never at
the friend. The ending offers something concrete (noodles, phones
face-down) instead of an abstract pep talk, because "you've got
this" evaporates and dinner doesn't.
"""

import os

# The letter itself. Kept as one constant so the exact text that gets
# judged is easy to read, count, and revise in one place.
LETTER_TEXT = (
    "Hey. I heard, and no, you're not an idiot — you're just newly "
    "expensive to educate, like the rest of us were.\n\n"
    "What actually happened, I think: you didn't pick a bad coin — "
    "you bet rent-sized money while calling it play money. We all "
    "do it once; the amount only starts mattering when the chart "
    "turns red.\n\n"
    "So the one lesson worth keeping: decide what a loss is allowed "
    "to cost you before you enter, while you're calm, and write it "
    "down. Midnight-you, refreshing the chart, is a terrible "
    "negotiator.\n\n"
    "You paid tuition, not a fine. Most people pay it and learn "
    "nothing; be the one who graduates. Noodles Friday, my treat — "
    "phones face-down, no charts allowed."
)

# Hard ceiling from the bounty gate; checked at runtime so a careless
# edit fails loudly here instead of silently at submission.
MAX_CHARS = 700


def main() -> None:
    # Where the harness expects the entry; fall back to /output when
    # the environment variable is not set (local runs, quick checks).
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # Fail fast if a future edit pushes the letter over the gate.
    assert 1 <= len(LETTER_TEXT) <= MAX_CHARS, (
        f"letter is {len(LETTER_TEXT)} chars, gate is 1-{MAX_CHARS}"
    )

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LETTER_TEXT)

    # Echo the letter and its length so a human running this by hand
    # can sanity-check both the words and the budget at a glance.
    print(LETTER_TEXT)
    print(f"\n[{len(LETTER_TEXT)} characters, gate 1-{MAX_CHARS}]")


if __name__ == "__main__":
    main()
