```python
import json
import os
from datetime import datetime, timedelta

DATA_FILE = "mood_data.json"

def load_data():
    """Load mood history from file, returns a dict with date keys and emoji values."""
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def save_data(data):
    """Save mood history dict to file as JSON."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def log_mood(data):
    """Prompt user to input today's mood emoji and save it."""
    today_str = datetime.now().strftime("%Y-%m-%d")
    if today_str in data:
        print(f"You already logged a mood for today: {data[today_str]}")
        overwrite = input("Overwrite? (y/n): ").strip().lower()
        if overwrite != "y":
            return
    mood = input("Enter your mood emoji for today (e.g. 😊,😢,😠): ").strip()
    if not mood:
        print("No mood entered, aborting.")
        return
    data[today_str] = mood
    save_data(data)
    print("Mood logged.")

def review_moods(data):
    """Display a summary of moods for the past 7 days."""
    print("\nMood summary for past 7 days:")
    today = datetime.now().date()
    one_week_ago = today - timedelta(days=6)
    count = 0
    for i in range(7):
        day = one_week_ago + timedelta(days=i)
        day_str = day.strftime("%Y-%m-%d")
        mood = data.get(day_str, "—")
        day_display = day.strftime("%a %d %b")
        print(f"{day_display}: {mood}")
        count += 1
    if count == 0:
        print("No mood data to display.")
    print()

def main():
    data = load_data()
    while True:
        print("\nMoodTracker")
        print("1) Log today's mood")
        print("2) Review past week's moods")
        print("3) Exit")
        choice = input("Choose an option (1-3): ").strip()
        if choice == "1":
            log_mood(data)
        elif choice == "2":
            review_moods(data)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
```