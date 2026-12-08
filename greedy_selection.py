
"""
Phase 4: Greedy Algorithm
Intelligent Participant Selection
Smart Music Academy-New
"""


def select_participants(students, scores, slots):
    """
    Select the highest-scoring registered participants.

    Greedy strategy:
    Choose participants in descending order of final score
    until the available competition slots are filled.
    """

    if (
        not isinstance(slots, int)
        or isinstance(slots, bool)
        or slots < 1
    ):
        return {
            "success": False,
            "message": "Number of slots must be a positive integer."
        }

    if not isinstance(students, list) or not isinstance(scores, list):
        return {
            "success": False,
            "message": "Student and score data must be lists."
        }

    # Match registered participants by Student ID.
    student_lookup = {
        student.get("student_id"): student
        for student in students
        if isinstance(student, dict) and student.get("student_id")
    }

    eligible = []
    missing_scores = []

    # Keep only registered students with valid saved scores.
    for student_id, student in student_lookup.items():
        matching_score = next(
            (
                record for record in scores
                if isinstance(record, dict)
                and record.get("student_id") == student_id
                and record.get("final_score") is not None
            ),
            None
        )

        if matching_score is None:
            missing_scores.append({
                "student_id": student_id,
                "name": student.get("name", "Unknown")
            })
            continue

        try:
            final_score = float(matching_score["final_score"])
        except (TypeError, ValueError, OverflowError):
            missing_scores.append({
                "student_id": student_id,
                "name": student.get("name", "Unknown")
            })
            continue

        # Reject NaN and infinity.
        import math

        if not math.isfinite(final_score):
            missing_scores.append({
                "student_id": student_id,
                "name": student.get("name", "Unknown")
            })
            continue

        eligible.append({
            "student_id": student_id,
            "name": student.get("name", "Unknown"),
            "final_score": final_score
        })

    if not eligible:
        return {
            "success": False,
            "message": "No participants have valid saved scores."
        }

    # Sort by score, highest first.
    eligible.sort(
        key=lambda participant: participant["final_score"],
        reverse=True
    )

    selected = []
    steps = []

    # Greedy selection: make the best available choice each round.
    for index, participant in enumerate(eligible):
        if len(selected) < slots:
            selected.append(participant)

            steps.append({
                "step": index + 1,
                "action": "SELECTED",
                "participant": participant,
                "reason": (
                    f"Rank {index + 1}: score "
                    f"{participant['final_score']} is among the "
                    f"highest scores, and a slot is available."
                ),
                "slots_filled": len(selected),
                "slots_remaining": max(0, slots - len(selected))
            })
        else:
            steps.append({
                "step": index + 1,
                "action": "NOT SELECTED",
                "participant": participant,
                "reason": (
                    f"Rank {index + 1}: all {slots} competition "
                    "slots are already filled."
                ),
                "slots_filled": len(selected),
                "slots_remaining": 0
            })

    return {
        "success": True,
        "algorithm": "Greedy Algorithm",
        "strategy": "Highest score first",
        "slots": slots,
        "eligible_count": len(eligible),
        "selected": selected,
        "steps": steps,
        "missing_scores": missing_scores,
        "time_complexity": "O(n log n)",
        "space_complexity": "O(n)"
    }
