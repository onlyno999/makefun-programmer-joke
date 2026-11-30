"""Entry for make.fun: The One-Liner Room: Funniest Programmer Joke.

Writes one line of programmer comedy (at most 140 characters)
to /output/entry.txt. Python 3, standard library only, no network.
"""

import os

LINE = "I told my code it had one job. It took that personally — now its job is failing, and failing in production."


def main() -> None:
    assert 1 <= len(LINE) <= 140, "the joke must be 1 to 140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
