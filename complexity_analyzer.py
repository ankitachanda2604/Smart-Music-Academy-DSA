
"""
Phase 4: Time Complexity Analyzer
Smart Music Academy-New

Analyzes the actual Greedy Algorithm using saved project data.
"""

import time
from greedy_selection import select_participants


def analyze_time_complexity(students, scores, slots=3):
    """
    Measure the execution time of the existing Greedy Algorithm
    using the actual students and scores saved in the project.
    """

    # Validate input data.
    if not isinstance(students, list):
        return {
            "success": False,
            "message": "Student data must be a list."
        }

    if not isinstance(scores, list):
        return {
            "success": False,
            "message": "Score data must be a list."
        }

    if (
        not isinstance(slots, int)
        or isinstance(slots, bool)
        or slots < 1
    ):
        return {
            "success": False,
            "message": "Number of slots must be a positive integer."
        }

    # Measure the actual Greedy Algorithm.
    start_time = time.perf_counter()

    result = select_participants(students, scores, slots)

    end_time = time.perf_counter()

    execution_time_ms = (end_time - start_time) * 1000

    # Return any error from the Greedy Algorithm.
    if not result.get("success"):
        return {
            "success": False,
            "message": result.get(
                "message",
                "Unable to analyze participant selection."
            ),
            "participants": len(students),
            "execution_time_ms": round(execution_time_ms, 6)
        }

    # Return actual project results.
    return {
        "success": True,
        "algorithm": "Greedy Algorithm",
        "strategy": "Highest final score first",
        "note": (
            "Analysis uses actual saved students and scores "
            "from Smart Music Academy-New."
        ),
        "participants": len(students),
        "eligible_count": result["eligible_count"],
        "slots": result["slots"],
        "selected": result["selected"],
        "steps": result["steps"],
        "missing_scores": result["missing_scores"],
        "execution_time_ms": round(execution_time_ms, 6),
        "time_complexity": "O(n² + n log n)",
        "space_complexity": "O(n)",
        "explanation": (
            "The algorithm matches students with their saved scores, "
            "sorts eligible participants from highest to lowest, "
            "and selects participants until all available slots are filled."
        )
    }
