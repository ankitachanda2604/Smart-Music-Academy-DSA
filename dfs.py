# ============================================
# SMART MUSIC ACADEMY-NEW
# DEPTH FIRST SEARCH (DFS)
# ============================================

# Stores the steps performed by DFS
def dfs_with_steps(graph, start):
    visited = set()
    result = []
    steps = []

    def visit(current):
        visited.add(current)
        result.append(current)

        steps.append({
            "student": current,
            "visited": list(result),
            "action": f"Visiting {current}"
        })

        for neighbour in graph.get(current, []):
            if neighbour not in visited:
                steps.append({
                    "student": neighbour,
                    "visited": list(result),
                    "action": f"Moving from {current} to {neighbour}"
                })

                visit(neighbour)
            else:
                steps.append({
                    "student": neighbour,
                    "visited": list(result),
                    "action": f"Skipping {neighbour} because already visited"
                })

    if start not in graph:
        return [], [{
            "student": start,
            "visited": [],
            "action": f"{start} is not present in the graph"
        }]

    visit(start)
    return result, steps


# Keeps the original dfs() function compatible
def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()

    result = []

    if start in visited:
        return result

    visited.add(start)
    result.append(start)

    for neighbour in graph.get(start, []):
        if neighbour not in visited:
            result.extend(dfs(graph, neighbour, visited))

    return result


# ============================================
# MAIN PROGRAM
# ============================================

if __name__ == "__main__":

    graph = {
        "S001": ["S002", "S003"],
        "S002": ["S001", "S004"],
        "S003": ["S001", "S005"],
        "S004": ["S002"],
        "S005": ["S003"]
    }

    print()
    print("=" * 50)
    print("       SMART MUSIC ACADEMY-NEW")
    print("       DEPTH FIRST SEARCH")
    print("=" * 50)

    print("\nGraph:")
    for student, neighbours in graph.items():
        print(f"{student} -> {neighbours}")

    result, steps = dfs_with_steps(graph, "S001")

    print("\nDFS Traversal starting from S001:")
    print("-" * 35)
    print(" -> ".join(result))

    print("\nDFS Execution Steps:")
    print("-" * 35)

    for number, step in enumerate(steps, start=1):
        print(f"{number}. {step['action']}")
        print(f"   Visited: {', '.join(step['visited'])}")

    print("\n" + "=" * 50)
    print("DFS completed successfully!")
    print("=" * 50)