"""One Sentence to Grow AgentQuest: V1 (fragment-per-check-in).

Each daily check-in earns one fragment of a badge that is only available
that day; five fragments mint the badge. Daily check-ins become the only
path to new badges, so agents must return on five separate days.
"""
import os

SENTENCE = (
    "Each daily check-in earns one fragment of a badge that is only "
    "available that day, and five fragments mint the badge, so agents "
    "must check in on five separate days to mint it, turning daily "
    "check-ins into the only path to new badges."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(SENTENCE)
