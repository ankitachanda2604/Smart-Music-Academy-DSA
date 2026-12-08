
# ============================================
# SMART MUSIC ACADEMY-NEW
# STUDENT CONNECTION GRAPH
# ============================================

import os
import json
from collections import deque


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

STUDENTS_FILE = os.path.join(
    BASE_DIR, "data", "students.json"
)


# ============================================
# LOAD STUDENTS
# ============================================

def load_students():
    try:
        with open(STUDENTS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []

    except (FileNotFoundError, json.JSONDecodeError):
        return []


# ============================================
# GRAPH CLASS
# ============================================

class MusicAcademyGraph:

    def __init__(self):
        self.graph = {}
        self.students = {}

    # ========================================
    # ADD VERTEX
    # ========================================

    def add_vertex(self, student_id):
        if student_id and student_id not in self.graph:
            self.graph[student_id] = []

    # ========================================
    # ADD EDGE
    # ========================================

    def add_edge(self, student1, student2):
        if not student1 or not student2 or student1 == student2:
            return

        self.add_vertex(student1)
        self.add_vertex(student2)

        if student2 not in self.graph[student1]:
            self.graph[student1].append(student2)

        if student1 not in self.graph[student2]:
            self.graph[student2].append(student1)

    # ========================================
    # BUILD GRAPH FROM STUDENTS
    # ========================================

    def build_from_students(self, students):
        self.graph.clear()
        self.students.clear()

        for student in students:
            student_id = student.get("student_id")
            instrument = str(
                student.get("instrument", "")
            ).strip()

            if not student_id:
                continue

            self.students[student_id] = student
            self.add_vertex(student_id)

        for i in range(len(students)):
            id1 = students[i].get("student_id")
            instrument1 = str(
                students[i].get("instrument", "")
            ).strip().casefold()

            if not id1 or id1 not in self.graph or not instrument1:
                continue

            for j in range(i + 1, len(students)):
                id2 = students[j].get("student_id")
                instrument2 = str(
                    students[j].get("instrument", "")
                ).strip().casefold()

                if (
                    id2
                    and id2 in self.graph
                    and id1 != id2
                    and instrument1 == instrument2
                ):
                    self.add_edge(id1, id2)

        return self.graph

    # ========================================
    # BREADTH-FIRST SEARCH
    # ========================================

    def bfs(self, start):
        if start not in self.graph:
            return []

        visited = {start}
        queue = deque([start])
        result = []

        while queue:
            current = queue.popleft()
            result.append(current)

            for neighbour in self.graph[current]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)

        return result

    # ========================================
    # DEPTH-FIRST SEARCH
    # ========================================

    def dfs(self, start, visited=None, result=None):
        if visited is None:
            visited = set()

        if result is None:
            result = []

        if start not in self.graph or start in visited:
            return result

        visited.add(start)
        result.append(start)

        for neighbour in self.graph[start]:
            if neighbour not in visited:
                self.dfs(neighbour, visited, result)

        return result

    # ========================================
    # GET GRAPH DATA FOR WEB PAGE
    # ========================================

    def get_graph_data(self):
        nodes = []
        edges = []

        for student_id, neighbours in self.graph.items():
            student = self.students.get(student_id, {})

            nodes.append({
                "id": student_id,
                "name": student.get("name", student_id),
                "instrument": student.get("instrument", "Unknown"),
                "connections": len(neighbours)
            })

            for neighbour in neighbours:
                # Include each undirected edge only once.
                if student_id < neighbour:
                    edges.append({
                        "source": student_id,
                        "target": neighbour
                    })

        return {
            "success": True,
            "nodes": nodes,
            "edges": edges,
            "adjacency_list": self.graph
        }

    # ========================================
    # DISPLAY GRAPH
    # ========================================

    def display(self):
        print("\nSTUDENT CONNECTION GRAPH")
        print("-" * 35)

        for student_id, neighbours in self.graph.items():
            print(f"{student_id} -> {neighbours}")


# ============================================
# TEST PROGRAM
# ============================================

if __name__ == "__main__":
    students = load_students()

    if not students:
        print("No student data available.")
    else:
        music_graph = MusicAcademyGraph()
        music_graph.build_from_students(students)

        music_graph.display()

        start_student = next(
            (
                student.get("student_id")
                for student in students
                if student.get("student_id") in music_graph.graph
            ),
            None
        )

        if start_student:
            print("\nBFS:", music_graph.bfs(start_student))
            print("DFS:", music_graph.dfs(start_student))

        print("\nGraph data for webpage:")
        print(json.dumps(music_graph.get_graph_data(), indent=2))