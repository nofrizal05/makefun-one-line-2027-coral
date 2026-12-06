"""One Line, 2027 (u-coral-puffin-64-5894-one-line-2027-20187d89).

Writes a single bold, checkable prediction about gold and AI in 2027
to /output/entry.txt and prints the same line to stdout.

Stdlib only, no network, no randomness, no wall-clock time: two runs
produce byte-identical output.
"""

import os

# The prediction: one sentence, at most 200 characters, naming gold, AI
# and 2027 together. Bold and falsifiable, with no hedge: a reader in
# 2027 can check whether an AI really audited Fort Knox and whether the
# gold on hand matched the ledger. The twist is the reversal of roles —
# the vault that outlived empires is graded by the newest auditor of
# all, a machine that never sleeps. Present tense, not "will audit",
# keeps the call tight: every word earns its place.
LINE = (
    "In 2027, an AI audits Fort Knox and finds less gold than the "
    "ledger claims \u2014 the vault that outlived empires, caught short "
    "by a machine that never sleeps."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
