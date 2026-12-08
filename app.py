from http.server import HTTPServer, BaseHTTPRequestHandler
import os
import json
from datetime import datetime
from urllib.parse import urlparse, parse_qs

# ============================================================
# IMPORT DSA MODULES
# ============================================================

from binary_tree import ChampionshipTree, load_students
from tree_traversal import TreeTraversal
from graph import MusicAcademyGraph
from bst import BinarySearchTree
from bfs import bfs
from dfs import dfs
from search import linear_search, binary_search
from sorting import merge_sort
from insertion_sort import insertion_sort

# HEAP / PRIORITY QUEUE
from heap_priority import build_priority_queue

# PHASE 4 - GREEDY ALGORITHM
from greedy_selection import select_participants

from complexity_analyzer import analyze_time_complexity

# ============================================================
# SERVER SETTINGS
# ============================================================

HOST = "localhost"
PORT = 8000

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")
STATIC_DIR = os.path.join(BASE_DIR, "static")
DATA_DIR = os.path.join(BASE_DIR, "data")

STUDENTS_FILE = os.path.join(DATA_DIR, "students.json")
SONGS_FILE = os.path.join(DATA_DIR, "songs.json")
SCORES_FILE = os.path.join(DATA_DIR, "scores.json")

os.makedirs(DATA_DIR, exist_ok=True)


# ============================================================
# JSON DATA FUNCTIONS
# ============================================================

def read_json_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def write_json_file(file_path, data):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def get_students():
    return read_json_file(STUDENTS_FILE)


def save_students(students):
    write_json_file(STUDENTS_FILE, students)


def get_songs():
    return read_json_file(SONGS_FILE)


def get_scores():
    return read_json_file(SCORES_FILE)


def save_scores(scores):
    write_json_file(SCORES_FILE, scores)


# ============================================================
# HEAP / PRIORITY QUEUE DATA
# ============================================================

def get_heap_priority_data():
    scores = get_scores()
    priority_queue = build_priority_queue(scores)

    ranked_scores = []

    while not priority_queue.is_empty():
        participant = priority_queue.remove_top()
        ranked_scores.append(participant)

    return {
        "success": True,
        "algorithm": "Max Heap / Priority Queue",
        "total_participants": len(ranked_scores),
        "scores": ranked_scores
    }


# ============================================================
# STUDENT VALIDATION
# ============================================================

def validate_student(student):
    required_fields = [
        "student_id", "name", "instrument", "registration_date"
    ]

    for field in required_fields:
        if field not in student:
            return False, f"Missing field: {field}"

        if str(student[field]).strip() == "":
            return False, f"{field} cannot be empty"

    return True, "Valid"


# ============================================================
# INFIX TO POSTFIX AND SCORE CALCULATION
# ============================================================

def precedence(operator):
    if operator in ("+", "-"):
        return 1
    if operator in ("*", "/"):
        return 2
    if operator == "^":
        return 3
    return 0


def infix_to_postfix(expression):
    stack = []
    output = []

    tokens = (
        expression.replace("(", " ( ")
        .replace(")", " ) ")
        .split()
    )

    for token in tokens:
        if token.replace(".", "", 1).isdigit():
            output.append(token)

        elif token == "(":
            stack.append(token)

        elif token == ")":
            while stack and stack[-1] != "(":
                output.append(stack.pop())

            if stack and stack[-1] == "(":
                stack.pop()

        else:
            while (
                stack
                and stack[-1] != "("
                and precedence(stack[-1]) >= precedence(token)
            ):
                output.append(stack.pop())

            stack.append(token)

    while stack:
        output.append(stack.pop())

    return " ".join(output)


def evaluate_postfix(postfix):
    stack = []

    for token in postfix.split():
        if token.replace(".", "", 1).isdigit():
            stack.append(float(token))
            continue

        if len(stack) < 2:
            raise ValueError("Invalid postfix expression")

        b = stack.pop()
        a = stack.pop()

        if token == "+":
            result = a + b
        elif token == "-":
            result = a - b
        elif token == "*":
            result = a * b
        elif token == "/":
            if b == 0:
                raise ValueError("Division by zero")
            result = a / b
        elif token == "^":
            result = a ** b
        else:
            raise ValueError("Unknown operator")

        stack.append(result)

    if len(stack) != 1:
        raise ValueError("Invalid expression")

    return stack[0]


def calculate_performance_score(vocal_score, rhythm_score):
    expression = (
        f"({vocal_score} * 3) + ({rhythm_score} / 2)"
    )
    postfix = infix_to_postfix(expression)
    final_score = evaluate_postfix(postfix)

    return expression, postfix, final_score


# ============================================================
# CHAMPIONSHIP TREE
# ============================================================

def get_championship_tree():
    students = load_students()
    tree = ChampionshipTree()

    if len(students) >= 2:
        tree.create_bracket(students)

    return tree


def get_championship_data():
    tree = get_championship_tree()
    structure = tree.get_tree_structure()

    return {
        "success": True,
        "students": get_students(),
        "tree": structure,
        "data": structure
    }


# ============================================================
# TREE TRAVERSALS
# ============================================================

def get_tree_traversal_data():
    students = load_students()
    tree = ChampionshipTree()

    if len(students) < 2:
        return {
            "success": True,
            "preorder": [],
            "inorder": [],
            "postorder": []
        }

    tree.create_bracket(students)
    traversal = TreeTraversal()

    return {
        "success": True,
        "preorder": traversal.preorder(tree.root),
        "inorder": traversal.inorder(tree.root),
        "postorder": traversal.postorder(tree.root)
    }


# ============================================================
# GRAPH
# ============================================================

def build_academy_graph():
    students = load_students()
    graph = MusicAcademyGraph()
    graph.build_from_students(students)
    return graph

def get_graph_data():
    students = load_students()
    graph = build_academy_graph()

    start_student = (
        students[0].get("student_id", "") if students else ""
    )

    bfs_result = graph.bfs(start_student) if start_student else []
    dfs_result = graph.dfs(start_student) if start_student else []

    graph_data = graph.get_graph_data()

    return {
        "success": True,
        "students": students,
        "graph": graph.graph,
        "nodes": graph_data["nodes"],
        "edges": graph_data["edges"],
        "adjacency_list": graph.graph,
        "bfs": bfs_result,
        "dfs": dfs_result,
        "start": start_student
    }

def get_traversal_data(start_student, algorithm):
    students = load_students()
    graph = build_academy_graph()

    if not students:
        return {
            "success": True,
            "graph": {},
            "start": "",
            "start_name": "",
            "instrument": "",
            "connections": [],
            "result": [],
            "bfs": [],
            "dfs": [],
            "traversal": [],
            "students": []
        }

    if not start_student:
        start_student = students[0].get("student_id", "")

    if start_student not in graph.graph:
        return {
            "success": False,
            "error": "Student not found in graph.",
            "graph": graph.graph,
            "students": students
        }

    selected_student = next(
        (
            student for student in students
            if student.get("student_id") == start_student
        ),
        {}
    )

    if algorithm == "bfs":
        result = bfs(graph.graph, start_student)
    else:
        result = dfs(graph.graph, start_student)

    return {
        "success": True,
        "graph": graph.graph,
        "start": start_student,
        "start_name": selected_student.get("name", ""),
        "instrument": selected_student.get("instrument", ""),
        "connections": graph.graph.get(start_student, []),
        "result": result,
        "bfs": result if algorithm == "bfs" else [],
        "dfs": result if algorithm == "dfs" else [],
        "traversal": result,
        "students": students
    }


def get_bfs_data(start_student=None):
    return get_traversal_data(start_student, "bfs")


def get_dfs_data(start_student=None):
    return get_traversal_data(start_student, "dfs")


# ============================================================
# BINARY SEARCH TREE
# ============================================================

def bst_node_to_json(node):
    if node is None:
        return None

    return {
        "student": node.student,
        "left": bst_node_to_json(node.left),
        "right": bst_node_to_json(node.right)
    }


def get_bst_data():
    students = load_students()
    bst = BinarySearchTree()

    for student in students:
        bst.insert(student)

    return {
        "success": True,
        "students": students,
        "tree": bst_node_to_json(bst.root),
        "inorder": bst.inorder()
    }
# ============================================================
# HTTP HANDLER
# ============================================================

class MusicAcademyHandler(BaseHTTPRequestHandler):

    def send_html(self, file_path):
        try:
            with open(file_path, "rb") as file:
                content = file.read()

            self.send_response(200)
            self.send_header(
                "Content-Type", "text/html; charset=utf-8"
            )
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)

        except FileNotFoundError:
            self.send_error(404, "HTML file not found")

    def send_css(self, file_path):
        try:
            with open(file_path, "rb") as file:
                content = file.read()

            self.send_response(200)
            self.send_header(
                "Content-Type", "text/css; charset=utf-8"
            )
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)

        except FileNotFoundError:
            self.send_error(404, "CSS file not found")

    def send_json(self, data, status=200):
        content = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header(
            "Content-Type", "application/json; charset=utf-8"
        )
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    # ========================================================
    # GET ROUTES
    # ========================================================

    def do_GET(self):
        parsed_url = urlparse(self.path)
        path = parsed_url.path
        query = parse_qs(parsed_url.query)

        # DASHBOARD
        if path == "/" or path == "/index.html":
            self.send_html(
                os.path.join(TEMPLATES_DIR, "index.html")
            )

        # PHASE 3 SEARCH PAGE
        elif path == "/search.html":
            self.send_html(
                os.path.join(TEMPLATES_DIR, "search.html")
            )

        # PHASE 4 - GREEDY ALGORITHM PAGE
        elif path == "/phase4.html":
            self.send_html(
                os.path.join(TEMPLATES_DIR, "phase4.html")
            )

            # TIME COMPLEXITY ANALYZER PAGE
        elif path == "/complexity.html":
         self.send_html(
        os.path.join(TEMPLATES_DIR, "complexity.html")
            )

        # EXISTING PAGES INCLUDING SORTING AND HEAP
        elif path in (
            "/students.html",
            "/playlist.html",
            "/submissions.html",
            "/score-calculator.html",
            "/judge-score.html",
            "/song-pattern.html",
            "/championship.html",
            "/tree-traversal.html",
            "/graph.html",
            "/bfs.html",
            "/dfs.html",
            "/bst.html",
            "/sorting.html",
            "/insertion-sort.html",
            "/heap.html"
        ):
            self.send_html(
                os.path.join(TEMPLATES_DIR, path.lstrip("/"))
            )

        # CHAMPIONSHIP DATA
        elif path == "/championship-data":
            try:
                self.send_json(get_championship_data())
            except Exception as error:
                self.send_json({
                    "success": False,
                    "error": str(error)
                })

        # TREE TRAVERSAL DATA
        elif path == "/tree-traversal-data":
            try:
                self.send_json(get_tree_traversal_data())
            except Exception as error:
                self.send_json({
                    "success": False,
                    "error": str(error)
                })

        # GRAPH DATA
        elif path == "/graph-data":
            try:
                self.send_json(get_graph_data())
            except Exception as error:
                self.send_json({
                    "success": False,
                    "error": str(error)
                })

        # BFS DATA
        elif path == "/bfs-data":
            try:
                self.send_json(
                    get_bfs_data(query.get("start", [None])[0])
                )
            except Exception as error:
                self.send_json({
                    "success": False,
                    "error": str(error)
                })

        # DFS DATA
        elif path == "/dfs-data":
            try:
                self.send_json(
                    get_dfs_data(query.get("start", [None])[0])
                )
            except Exception as error:
                self.send_json({
                    "success": False,
                    "error": str(error)
                })

        # BST DATA
        elif path == "/bst-data":
            try:
                self.send_json(get_bst_data())
            except Exception as error:
                self.send_json({
                    "success": False,
                    "error": str(error)
                })

        # PHASE 3 SEARCH API
        elif path == "/phase3-search":
            search_value = query.get("value", [""])[0].strip()
            algorithm = query.get("algorithm", ["linear"])[0].lower()
            field = query.get("field", ["student_id"])[0]

            if field not in ("student_id", "name"):
                self.send_json({
                    "success": False,
                    "error": "Invalid search field."
                }, 400)
                return

            if algorithm not in ("linear", "binary"):
                self.send_json({
                    "success": False,
                    "error": "Invalid search algorithm."
                }, 400)
                return

            if not search_value:
                self.send_json({
                    "success": False,
                    "error": "Please enter a search value."
                }, 400)
                return

            students = get_students()

            if algorithm == "linear":
                search_result = linear_search(
                    students, search_value, field
                )
            else:
                search_result = binary_search(
                    students, search_value, field
                )

            self.send_json({
                "success": True,
                "student": search_result["student"],
                "algorithm": search_result["algorithm"],
                "steps": search_result["steps"],
                "comparisons": len(search_result["steps"])
            })

        # PHASE 3 MERGE SORT API
        elif path == "/phase3-sort":
            from sorting import merge_sort_with_steps

            field = query.get("field", ["name"])[0]

            if field not in ("name", "student_id"):
                self.send_json({
                    "success": False,
                    "message": "Invalid sorting field."
                }, 400)
                return

            try:
                students = get_students()
                result = merge_sort_with_steps(students, field)

                self.send_json({
                    "success": True,
                    "algorithm": result["algorithm"],
                    "field": field,
                    "students": result["sorted_records"],
                    "steps": result["steps"],
                    "total_steps": len(result["steps"])
                })

            except Exception as error:
                self.send_json({
                    "success": False,
                    "message": str(error)
                }, 500)

        # PHASE 3 STUDENT LIST
        elif path == "/phase3-students":
            self.send_json({
                "success": True,
                "students": get_students()
            })

        # PHASE 3 INSERTION SORT API
        elif path == "/phase3-insertion-sort":
            order = query.get("order", ["desc"])[0].lower()

            if order not in ("asc", "desc"):
                self.send_json({
                    "success": False,
                    "error": "Invalid sorting order. Use asc or desc."
                }, 400)
                return

            try:
                scores = get_scores()

                sorted_scores = insertion_sort(
                    scores,
                    descending=(order == "desc")
                )

                self.send_json({
                    "success": True,
                    "algorithm": "Insertion Sort",
                    "order": order,
                    "scores": sorted_scores
                })

            except Exception as error:
                self.send_json({
                    "success": False,
                    "error": str(error)
                }, 500)

        # HEAP / PRIORITY QUEUE API
        elif path == "/heap-priority-data":
            try:
                self.send_json(get_heap_priority_data())
            except Exception as error:
                self.send_json({
                    "success": False,
                    "error": str(error)
                }, 500)

        # PHASE 3 SCORES API
        elif path == "/phase3-scores":
            self.send_json({
                "success": True,
                "scores": get_scores()
            })

        # PHASE 4 - GREEDY PARTICIPANT SELECTION API
        elif path == "/phase4-greedy":
            slots_value = query.get("slots", ["3"])[0]

            try:
                slots = int(slots_value)

                result = select_participants(
                    get_students(),
                    get_scores(),
                    slots
                )

                status = 200 if result["success"] else 400
                self.send_json(result, status)

            except ValueError:
                self.send_json({
                    "success": False,
                    "message": (
                        "Please enter a valid whole number of slots."
                    )
                }, 400)

            except Exception as error:
                self.send_json({
                    "success": False,
                    "message": str(error)
                }, 500)

                # TIME COMPLEXITY ANALYSIS API
        elif path == "/complexity-analysis":
         try:
                result = analyze_time_complexity()
                self.send_json(result)
         except Exception as error:
            self.send_json({
            "success": False,
            "message": str(error)
             }, 500)

        # EXISTING JSON ENDPOINTS
        elif path == "/students":
            self.send_json(get_students())

        elif path == "/songs":
            self.send_json(get_songs())

        elif path == "/scores":
            self.send_json(get_scores())

        # CSS
        elif path == "/static/style.css":
            self.send_css(
                os.path.join(STATIC_DIR, "style.css")
            )

        # UNKNOWN ROUTE
        else:
            self.send_error(404, "Page not found")
                # ========================================================
    # POST ROUTES
    # ========================================================

    def do_POST(self):
        path = urlparse(self.path).path

        content_length = int(
            self.headers.get("Content-Length", 0)
        )
        body = self.rfile.read(content_length)

        try:
            data = json.loads(body.decode("utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json({
                "success": False,
                "message": "Invalid JSON data"
            }, 400)
            return

        # ADD STUDENT
        if path == "/add-student":
            if not isinstance(data, dict):
                self.send_json({
                    "success": False,
                    "message": "Invalid student data"
                }, 400)
                return

            valid, message = validate_student(data)

            if not valid:
                self.send_json({
                    "success": False,
                    "message": message
                }, 400)
                return

            students = get_students()

            for student in students:
                if (
                    student.get("student_id")
                    == data.get("student_id")
                ):
                    self.send_json({
                        "success": False,
                        "message": "Student ID already exists"
                    }, 400)
                    return

            students.append(data)
            save_students(students)

            self.send_json({
                "success": True,
                "message": "Student added successfully",
                "student": data
            })

        # CALCULATE SCORE
        elif path == "/calculate-score":
            try:
                vocal = float(data.get("vocal", 0))
                rhythm = float(data.get("rhythm", 0))

                if not 0 <= vocal <= 100:
                    raise ValueError(
                        "Vocal score must be between 0 and 100"
                    )

                if not 0 <= rhythm <= 100:
                    raise ValueError(
                        "Rhythm score must be between 0 and 100"
                    )

                expression, postfix, final_score = (
                    calculate_performance_score(vocal, rhythm)
                )

                self.send_json({
                    "success": True,
                    "infix": expression,
                    "postfix": postfix,
                    "score": final_score
                })

            except (ValueError, TypeError) as error:
                self.send_json({
                    "success": False,
                    "message": str(error)
                }, 400)

        # SAVE JUDGE SCORE
        elif path == "/save-score":
            try:
                student_id = str(
                    data.get("student_id", "")
                ).strip()

                vocal = float(data.get("vocal", 0))
                rhythm = float(data.get("rhythm", 0))

                if not 0 <= vocal <= 100:
                    raise ValueError(
                        "Vocal score must be between 0 and 100"
                    )

                if not 0 <= rhythm <= 100:
                    raise ValueError(
                        "Rhythm score must be between 0 and 100"
                    )

                participant = next(
                    (
                        student for student in get_students()
                        if student.get("student_id") == student_id
                    ),
                    None
                )

                if participant is None:
                    self.send_json({
                        "success": False,
                        "message": "Participant not found"
                    }, 404)
                    return

                expression, postfix, final_score = (
                    calculate_performance_score(vocal, rhythm)
                )

                scores = get_scores()

                score_record = {
                    "student_id": student_id,
                    "name": participant.get("name", ""),
                    "vocal": vocal,
                    "rhythm": rhythm,
                    "final_score": final_score,
                    "infix": expression,
                    "postfix": postfix,
                    "date": datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )
                }

                updated = False

                for index, old_score in enumerate(scores):
                    if old_score.get("student_id") == student_id:
                        scores[index] = score_record
                        updated = True
                        break

                if not updated:
                    scores.append(score_record)

                save_scores(scores)

                self.send_json({
                    "success": True,
                    "message": "Score saved successfully",
                    "score": score_record
                })

            except (ValueError, TypeError) as error:
                self.send_json({
                    "success": False,
                    "message": str(error)
                }, 400)

        # UNKNOWN POST
        else:
            self.send_json({
                "success": False,
                "message": "Unknown POST request"
            }, 404)


# ============================================================
# START SERVER
# ============================================================

if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), MusicAcademyHandler)

    print()
    print("=" * 55)
    print(" SMART MUSIC ACADEMY-NEW")
    print(" SERVER STARTED")
    print("=" * 55)
    print(f"Dashboard     : http://{HOST}:{PORT}/")
    print(f"Students      : http://{HOST}:{PORT}/students.html")
    print(f"Phase 3 Search: http://{HOST}:{PORT}/search.html")
    print(f"Phase 4 Greedy: http://{HOST}:{PORT}/phase4.html")
    print(f"Sorting       : http://{HOST}:{PORT}/sorting.html")
    print(f"Insertion Sort: http://{HOST}:{PORT}/insertion-sort.html")
    print(f"Heap / Queue  : http://{HOST}:{PORT}/heap.html")
    print(f"Heap Data API : http://{HOST}:{PORT}/heap-priority-data")
    print(f"Judge Score   : http://{HOST}:{PORT}/judge-score.html")
    print(f"Championship  : http://{HOST}:{PORT}/championship.html")
    print(f"Traversal     : http://{HOST}:{PORT}/tree-traversal.html")
    print(f"Graph         : http://{HOST}:{PORT}/graph.html")
    print(f"BST           : http://{HOST}:{PORT}/bst.html")
    print(f"BFS           : http://{HOST}:{PORT}/bfs.html")
    print(f"DFS           : http://{HOST}:{PORT}/dfs.html")
    print("=" * 55)
    print("Press CTRL+C to stop the server.")
    print()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        server.server_close() 