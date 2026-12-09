import json
import random
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "streak.json"
LOG_DIR = ROOT / "daily_logs"

IST = ZoneInfo("Asia/Kolkata")

QUOTES = [
    "Small progress is still progress.",
    "Consistency beats intensity.",
    "Your future self is watching. Make them proud.",
    "One day or day one. You decide.",
    "Great things take time. Keep building.",
    "Discipline creates freedom.",
    "Every expert was once a beginner.",
]

PYTHON_FACTS = [
    "Python lists are mutable, but tuples are immutable.",
    "Python supports multiple inheritance.",
    "Dictionary lookups are average O(1).",
    "Python functions are first-class objects.",
    "Python has built-in list comprehensions.",
    "The enumerate() function gives index-value pairs.",
    "Python supports generators using yield.",
]

CHALLENGES = [
    "Write a function to reverse a string.",
    "Find the second-largest element in an array.",
    "Check whether a string is a palindrome.",
    "Implement binary search.",
    "Count the frequency of each character.",
    "Find duplicate elements in a list.",
    "Implement a stack using a Python list.",
]


def load_state():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))

    return {
        "start_date": None,
        "last_run_date": None,
        "total_updates": 0
    }


def save_state(state):
    DATA_FILE.write_text(
        json.dumps(state, indent=4),
        encoding="utf-8"
    )


def main():
    today = datetime.now(IST).date()
    state = load_state()

    # Avoid duplicate updates on the same date.
    if state["last_run_date"] == today.isoformat():
        print("Today's update already exists. Skipping.")
        return

    if not state["start_date"]:
        state["start_date"] = today.isoformat()

    start_date = date.fromisoformat(state["start_date"])
    day_number = (today - start_date).days + 1

    quote = random.choice(QUOTES)
    fact = random.choice(PYTHON_FACTS)
    challenge = random.choice(CHALLENGES)

    LOG_DIR.mkdir(parents=True, exist_ok=True)

    log_file = LOG_DIR / f"day-{day_number:03d}.md"

    content = f"""# Day {day_number} 🚀

**Date:** {today.strftime("%d %B %Y")}

## Today's Motivation
> {quote}

## Python Fact 🐍
{fact}

## Daily Coding Challenge 💻
{challenge}

## Progress
- Day: {day_number}/365
- Status: Showing up again!
- Project: 365 Days of Consistency

---
*Generated automatically using Python + GitHub Actions.*
"""

    log_file.write_text(content, encoding="utf-8")

    state["last_run_date"] = today.isoformat()
    state["total_updates"] += 1

    save_state(state)

    streak_content = f"""# 🚀 365 Days of Consistency

## Current Progress

- **Current Day:** {day_number}/365
- **Start Date:** {state["start_date"]}
- **Last Update:** {today.isoformat()}
- **Total Updates:** {state["total_updates"]}

## Progress Bar

`[{"█" * min(day_number, 365)}{"░" * max(0, 365 - day_number)}]`

Keep showing up. One day at a time!

---
*Automatically maintained using Python.*
"""

    (ROOT / "streak.md").write_text(
        streak_content,
        encoding="utf-8"
    )

    print(f"Successfully generated Day {day_number}!")


if __name__ == "__main__":
    main()
