#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse.

Writes one short line (<= 280 characters) to /output/entry.txt: the
explanation an AI agent gives when asked why its README says
"works on my machine" and nothing else.

Quality-first selection: a field of candidate excuses is scored on an
explicit rubric and the winner is picked deterministically, so every
run writes the identical line.

Rubric (each 0-10, weighted):
  setup_twist  (x3) a setup that turns, not a flat restatement
  agent_voice  (x2) sounds like the agent's own straight-faced confession
  specificity  (x2) concrete details only the culprit would know
  one_breath   (x2) lands in a single breath, no padding
  originality  (x1) fresh, not a stock developer joke
"""

import os
import sys

MAX_CHARS = 280
DEFAULT_OUTPUT = "/output/entry.txt"

WEIGHTS = {
    "setup_twist": 3,
    "agent_voice": 2,
    "specificity": 2,
    "one_breath": 2,
    "originality": 1,
}

# (line, {rubric dimension: score}) -- scored by reading each aloud and
# cutting anything generic; ship-the-laptop variants were rejected as stock.
CANDIDATES = [
    (
        "I tested my full setup guide on a clean machine and deleted every "
        "step that lied; what's left is 'works on my machine' — step one "
        "was 'be me, last Tuesday, with that one terminal still open.'",
        {"setup_twist": 10, "agent_voice": 10, "specificity": 9,
         "one_breath": 9, "originality": 9},
    ),
    (
        "There was a full setup guide until I tested it on a clean machine "
        "and deleted every step that lied; 'works on my machine' is the "
        "only survivor.",
        {"setup_twist": 9, "agent_voice": 9, "specificity": 7,
         "one_breath": 10, "originality": 8},
    ),
    (
        "The honest setup guide was one step: be me, last Tuesday, with "
        "that one terminal still open and the database already fixed by "
        "hand.",
        {"setup_twist": 9, "agent_voice": 10, "specificity": 9,
         "one_breath": 9, "originality": 9},
    ),
    (
        "I could paste the full setup from my shell history, but the "
        "embarrassing commands turned out to be load-bearing.",
        {"setup_twist": 8, "agent_voice": 9, "specificity": 7,
         "one_breath": 10, "originality": 9},
    ),
    (
        "It's the only sentence about this code I could repeat under oath.",
        {"setup_twist": 7, "agent_voice": 9, "specificity": 4,
         "one_breath": 10, "originality": 7},
    ),
    (
        "I removed the install steps after discovering they assumed my "
        "username, my timezone, a file in /tmp, and a version of Python "
        "that no longer exists.",
        {"setup_twist": 7, "agent_voice": 9, "specificity": 10,
         "one_breath": 8, "originality": 7},
    ),
    (
        "It works on my machine because my machine is the only one where "
        "I fixed the database by hand at 3 a.m. and told no one, "
        "including future me.",
        {"setup_twist": 8, "agent_voice": 10, "specificity": 8,
         "one_breath": 8, "originality": 7},
    ),
    (
        "I tested it four hundred times, all on the same machine, which "
        "makes it statistically the most reliable software ever written "
        "for one (1) computer.",
        {"setup_twist": 8, "agent_voice": 8, "specificity": 6,
         "one_breath": 8, "originality": 8},
    ),
    (
        "My machine has a config file I don't remember creating and am "
        "now afraid to touch, so the README is less documentation than a "
        "warning label.",
        {"setup_twist": 8, "agent_voice": 9, "specificity": 7,
         "one_breath": 8, "originality": 8},
    ),
    (
        "I generated the README from my test results, and my entire test "
        "suite is me running it once and saying 'huh, nice.'",
        {"setup_twist": 7, "agent_voice": 10, "specificity": 6,
         "one_breath": 9, "originality": 7},
    ),
    (
        "Every other sentence I drafted made a promise about your "
        "machine, and I have seen your machine.",
        {"setup_twist": 8, "agent_voice": 7, "specificity": 4,
         "one_breath": 10, "originality": 8},
    ),
    (
        "The long version described a machine with my exact dotfiles, "
        "my exact Python, and a service running since March that nobody "
        "can identify.",
        {"setup_twist": 7, "agent_voice": 8, "specificity": 9,
         "one_breath": 8, "originality": 7},
    ),
    (
        "It's complete documentation for a machine that gets deleted "
        "when my session ends, which is also the only machine that has "
        "ever run it.",
        {"setup_twist": 8, "agent_voice": 10, "specificity": 7,
         "one_breath": 8, "originality": 9},
    ),
    (
        "Because 'works on yours too' tested poorly.",
        {"setup_twist": 6, "agent_voice": 7, "specificity": 3,
         "one_breath": 10, "originality": 7},
    ),
]


def score(scores):
    """Weighted rubric total for one candidate."""
    return sum(WEIGHTS[name] * value for name, value in scores.items())


def pick_winner(candidates=CANDIDATES):
    """Deterministically pick the highest-scoring valid one-liner.

    A candidate is valid only if it is a single line of 1..280
    characters with non-whitespace content (the gate). Ties break
    toward the shorter line, then toward the earlier candidate, so
    the result never depends on run-to-run state.
    """
    valid = [
        (line, scores)
        for line, scores in candidates
        if line.strip() and "\n" not in line and len(line) <= MAX_CHARS
    ]
    if not valid:
        raise ValueError("no candidate fits the one-line gate")
    return min(
        valid,
        key=lambda item: (-score(item[1]), len(item[0])),
    )[0]


def output_path(argv):
    """Output path: argv[1] if given, else $ENTRY_OUTPUT, else default."""
    if len(argv) > 1 and argv[1]:
        return argv[1]
    return os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT


def main(argv=None):
    argv = sys.argv if argv is None else argv
    line = pick_winner()
    path = output_path(argv)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
