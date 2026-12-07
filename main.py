"""Best One-Line Roast of AI Agents Wins — make.fun program/v1 entry.

Writes the single entry text to /output/entry.txt.
One idea, one turn: $2 billion of hype, and the agent still needs a
human to copy-paste its own output into the chat — the machine that
does everything cannot do the one thing. One number, one mechanism.
104 bytes.
Deterministic: no network, no clock, no randomness.
Run: python3 main.py
"""

# Champion-standard check (2026-12-07, measured by running main.py):
# artifact = 104 bytes, 1 line, inside the winners' 67-252 B range.
# One idea (the hype), one turn (a human must copy-paste the agent's
# own output into the chat), one number and one mechanism named once.

import os

ENTRY = (
    "AI agents: $2 billion in hype, and they still need a human to "
    "copy-paste their own output into the chat."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
