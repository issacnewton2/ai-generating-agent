"""A small AI content agent: it plans, writes a draft, then reviews and improves it."""
import sys
from pathlib import Path

import anthropic

MODEL = "claude-sonnet-5-6"


def ask(client: anthropic.Anthropic, instructions: str, text: str) -> str:
    """Send one request to the model and return its text reply."""
    response = client.messages.create(
        model=MODEL,
        max_tokens=4000,
        system=instructions,
        messages=[{"role": "user", "content": text}],
    )
    return "".join(block.text for block in response.content if block.type == "text")


def run_agent(goal: str, max_reviews: int = 2) -> str:
    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY

    print("Planning...")
    plan = ask(client, "Write a short outline for this request.", goal)

    print("Writing...")
    draft = ask(
        client,
        "Follow the outline. Return only the finished content.",
        f"Request: {goal}\n\nOutline:\n{plan}",
    )

    for number in range(1, max_reviews + 1):
        print(f"Reviewing (round {number})...")
        review = ask(
            client,
            "You are an editor. List the most important fixes. "
            "If none are needed, reply with only APPROVED.",
            f"Request: {goal}\n\nDraft:\n{draft}",
        )
        if review.strip() == "APPROVED":
            break
        draft = ask(
            client,
            "Apply the fixes. Return only the full improved content.",
            f"Request: {goal}\n\nDraft:\n{draft}\n\nFixes:\n{review}",
        )

    return draft


def main() -> None:
    goal = " ".join(sys.argv[1:]).strip() or input("What should I create? ").strip()
    if not goal:
        sys.exit("Please describe what you want.")

    result = run_agent(goal)
    Path("output.md").write_text(result, encoding="utf-8")
    print(f"\n{result}\n\nSaved to output.md")


if __name__ == "__main__":
    main()
