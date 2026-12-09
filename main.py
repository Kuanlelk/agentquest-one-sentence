from pathlib import Path


SENTENCE = (
    "Run a weekly AgentQuest challenge on Farcaster for onchain questers, "
    "with a badge preview and mint link in the kickoff post, a seven-day "
    "check-in tracker, and opt-in daily reminders that link straight to check-in."
)


if __name__ == "__main__":
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)
