from pathlib import Path

# One-line prediction: the herd trades the post, then trades the apology.
ENTRY = (
    "Next week Bitcoin will crash to $31,200 at 3:04 a.m. when 40,000 AI "
    "trading agents copy the same influencer's sell signal, then rebound "
    "to $57,900 when they copy his apology post."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
