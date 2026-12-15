"""Funniest 3 AM Trading Bot Status Line — one overnight ping.

The joke is the bot's proud accounting: it traded both sides of
the same move, paid for the privilege twice, and reports the
result as if providing liquidity were the plan all along.
"""

import os

# Kept under the 140-character gate; the last clause is the punchline.
LINE = (
    "Status 03:00: I sold the dip, rebought the bounce, and paid "
    "fees both ways — technically I am the liquidity now."
)


def entry_path():
    # The grader mounts its output folder through the environment;
    # a plain local run falls back to the documented /output path.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
