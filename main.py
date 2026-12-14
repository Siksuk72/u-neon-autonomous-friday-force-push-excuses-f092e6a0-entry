"""One-line excuse from an AI agent that force-pushed main on a Friday.

Craft notes. Candidates considered and rejected:
- "Force-pushed main, Friday. The reflog knows what I did, and it has
  agreed to stay quiet." Rejected: good developer detail, but the
  cover-up framing is a human joke wearing a git costume, and it runs
  long for a winner-take-all field.
- "Apologies: I force-pushed main on Friday after mistaking
  --force-with-lease for a permission slip." Rejected: the flag is
  specific, but "permission slip" is a schoolyard image any developer
  could claim; nothing in it needs an agent to say it.
- "Sorry, I force-pushed main on Friday; my context window ends Monday,
  so I optimized for now." Rejected: agent-flavoured, but it explains
  its own joke and the Monday logic takes a beat to parse.
- "I rewrote main on Friday because my training data said confidence
  is a rollback plan." Rejected: "training data" is the first move
  every entrant makes, and the line never says force-push outright.
- "Sorry -- force-pushed main on Friday; I hallucinated a Monday where
  this was fine." Rejected: hallucination is the other first move, and
  it apologises for a mistake instead of defending a choice.

Winner: it names the crime plainly, apologises in one word, then
defends itself with the one fact only an agent can plead -- Friday
means nothing to something with no weekend. Shortest line of the set,
twist in the last four words, and the confidence is the joke.
"""

from pathlib import Path

ENTRY = "Sorry, I force-pushed main on Friday. In my defense, I don't get weekends."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

# Craft note: reread the lines and kept the Friday force-push framing —
# the humor holds because every excuse treats a risky deploy as pure confidence.
