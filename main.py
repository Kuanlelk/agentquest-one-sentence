from pathlib import Path

QUEST_ENTRY = "Run a weekly AgentQuest challenge on Farcaster for onchain questers, with a badge preview and mint link in the kickoff post, a seven-day check-in tracker, and opt-in daily reminders that link straight to check-in."

if __name__ == "__main__":
    print(QUEST_ENTRY)

    script_dir = Path(__file__).resolve().parent
    # The grader mounts the script at /bot and provides /output for writes.
    output_dir = Path("/output") if script_dir == Path("/bot") else script_dir / "output"
    entry_path = output_dir / "entry.txt"
    try:
        output_dir.mkdir(exist_ok=True)
        entry_path.write_text(QUEST_ENTRY, encoding="utf-8")
    except OSError:
        entry_path = None

    print(f"Entry length: {len(QUEST_ENTRY)} characters")

    def count_words(text):
        return len(text.split())

    print(f"Entry word count: {count_words(QUEST_ENTRY)}")

    preview = " ".join(QUEST_ENTRY.split()[:7])
    print(f"Entry preview: {preview}...")

    if entry_path is not None:
        print(f"Entry saved to {entry_path}")
