# Submission builder: cold email formula a sales team can reuse.
# Slug u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.
# Shape: subject options, trigger opener, proof, soft CTA, day-3 bump.
import os

LINES = [
    "SUBJECTS: [FirstName], quick idea for [Company] / Saw [Trigger] - one fix / 2-min look, [FirstName]?",
    "Hi [FirstName],",
    "Saw [Company] [specific trigger: hiring/launch/new location]. Teams like yours usually lose [pain: hours/leads] to [problem].",
    "[Product] fixes that by [one concrete mechanism] - [similar company] cut [metric] by [number] in [timeframe], no [common objection: new headcount/long setup].",
    "Worth a 15-minute look Thursday? I'll bring a one-page plan for [Company], yours to keep either way.",
    "- [Name], [Role]",
    "FOLLOW-UP (day 3): [FirstName], floating this up - if [problem] isn't a priority, a 'not now' helps me close the loop. If it is, Thursday still works.",
]
ENTRY = "\n".join(LINES)
LIMIT = 1000
DEST = "/output/entry.txt"
REQUIRED = ("SUBJECTS:", "[FirstName]", "[Company]", "15-minute", "FOLLOW-UP")


def gate(text):
    """Check the template keeps every reusable slot and stays in budget."""
    if text != text.strip() or not text:
        raise ValueError("blank or padded entry")
    if len(text) > LIMIT:
        raise ValueError(f"over limit: {len(text)}")
    missing = [token for token in REQUIRED if token not in text]
    if missing:
        raise ValueError(f"missing slots: {missing}")
    text.encode("utf-8")  # plain encodable text only
    return text


def emit():
    final = gate(ENTRY)
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as fh:
        fh.write(final + "\n")
    print(f"cold email ready ({len(final)}/{LIMIT} chars)")


if __name__ == "__main__":
    emit()
