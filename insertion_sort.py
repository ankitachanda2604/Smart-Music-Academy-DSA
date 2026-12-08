
import json
import os

DATA_FILE = os.path.join(
    os.path.dirname(__file__),
    "data",
    "scores.json"
)


def load_scores():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        # Accept either a list or a dictionary containing scores.
        if isinstance(data, list):
            return data

        if isinstance(data, dict):
            return data.get("scores", [])

        return []

    except (FileNotFoundError, json.JSONDecodeError):
        return []


def insertion_sort(scores, descending=True):
    sorted_scores = [score.copy() for score in scores]

    for i in range(1, len(sorted_scores)):
        current = sorted_scores[i]
        j = i - 1

        while j >= 0:
            current_score = float(
                current.get("final_score", 0) or 0
            )
            previous_score = float(
                sorted_scores[j].get("final_score", 0) or 0
            )

            if descending:
                should_shift = previous_score < current_score
            else:
                should_shift = previous_score > current_score

            if not should_shift:
                break

            sorted_scores[j + 1] = sorted_scores[j]
            j -= 1

        sorted_scores[j + 1] = current

    return sorted_scores


if __name__ == "__main__":
    scores = load_scores()

    if not scores:
        print("No competition scores found in data/scores.json.")
    else:
        print("\nCompetition Scores — Highest to Lowest")
        print("-" * 45)

        for score in insertion_sort(scores):
            print(
                f"Student: {score.get('name', 'Unknown')} | "
                f"ID: {score.get('student_id', 'N/A')} | "
                f"Score: {score.get('final_score', 0)}"
            )