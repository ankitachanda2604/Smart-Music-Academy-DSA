
# ============================================
# SMART MUSIC ACADEMY-NEW
# BREADTH FIRST SEARCH (BFS)
# ============================================

from collections import deque


def bfs(graph, start):
    visited = set()
    queue = deque()
    result = []
    steps = []

    if start not in graph:
        return result, steps

    queue.append(start)
    visited.add(start)

    while queue:
        current = queue.popleft()
        result.append(current)

        steps.append({
            "current": current,
            "queue": list(queue),
            "visited": list(result),
            "action": f"Visit {current}"
        })

        for neighbour in graph.get(current, []):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

                steps.append({
                    "current": current,
                    "queue": list(queue),
                    "visited": list(result),
                    "action": f"Add {neighbour} to queue"
                })

    return result, steps


if __name__ == "__main__":

    graph = {
        "S001": ["S002", "S003"],
        "S002": ["S001", "S004"],
        "S003": ["S001", "S005"],
        "S004": ["S002"],
        "S005": ["S003"]
    }

    print("\n" + "=" * 50)
    print("       SMART MUSIC ACADEMY-NEW")
    print("       BREADTH FIRST SEARCH")
    print("=" * 50)

    print("\nGraph:")
    for student, neighbours in graph.items():
        print(f"{student} -> {neighbours}")

    result, steps = bfs(graph, "S001")

    print("\nBFS STEP-BY-STEP EXECUTION")
    print("-" * 50)

    for number, step in enumerate(steps, start=1):
        print(f"\nStep {number}: {step['action']}")
        print(f"Current Student : {step['current']}")
        print(f"Queue           : {step['queue']}")
        print(f"Visited         : {step['visited']}")

    print("\n" + "=" * 50)
    print("FINAL BFS TRAVERSAL")
    print(" -> ".join(result))
    print("=" * 50)