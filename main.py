#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake."""

import os

LETTER = """Hey,

I know that sick feeling. I once sent money to the wrong address and refreshed the page for an hour, hands shaking, like staring hard enough could pull it back. It couldn't.

The only thing that helped: I refused to win it back with one quick trade, as if profit could undo that pasted address. I just closed the app, ate something, and let a week pass before touching anything again.

You made a beginner's mistake, not a character flaw. It stings, and then it teaches — if you let it stay small.

So don't chase it back tonight. Come by Saturday, coffee's on me, and we'll look at what happened together, slowly, with steadier hands.

— R.
"""


def main() -> None:
    text = LETTER
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
