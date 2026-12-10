from pathlib import Path

QUEST_ENTRY = "Run a weekly AgentQuest challenge on Farcaster for onchain questers, with a badge preview and mint link in the kickoff post, a seven-day check-in tracker, and opt-in daily reminders that link straight to check-in."

if __name__ == "__main__":
    print(QUEST_ENTRY)

    # Keep the saved entry beside the script regardless of the working directory.
    output_dir = Path(__file__).resolve().parent / "output"
    output_dir.mkdir(exist_ok=True)
    (output_dir / "entry.txt").write_text(QUEST_ENTRY, encoding="utf-8")

    print(f"Entry length: {len(QUEST_ENTRY)} characters")
