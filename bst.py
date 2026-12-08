
# ============================================
# SMART MUSIC ACADEMY-NEW
# IMPROVED BINARY SEARCH TREE
# ============================================

import os
import json


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

STUDENTS_FILE = os.path.join(
    BASE_DIR, "data", "students.json"
)


def load_students():
    try:
        with open(STUDENTS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []

    except (FileNotFoundError, json.JSONDecodeError):
        return []


class BSTNode:
    def __init__(self, student):
        self.student = student
        self.left = None
        self.right = None

    @property
    def student_id(self):
        return str(self.student.get("student_id", ""))


class BinarySearchTree:
    def __init__(self):
        self.root = None

    # INSERT
    def insert(self, student):
        student_id = str(student.get("student_id", "")).strip()

        if not student_id:
            return False

        student = dict(student)
        student["student_id"] = student_id

        if self.search(student_id):
            return False

        new_node = BSTNode(student)

        if self.root is None:
            self.root = new_node
            return True

        current = self.root

        while True:
            if student_id < current.student_id:
                if current.left is None:
                    current.left = new_node
                    return True
                current = current.left
            else:
                if current.right is None:
                    current.right = new_node
                    return True
                current = current.right

    # SEARCH WITH COMPARISON STEPS
    def search_with_steps(self, student_id):
        student_id = str(student_id).strip()
        current = self.root
        steps = []

        while current is not None:
            current_id = current.student_id

            steps.append({
                "student_id": current_id,
                "name": current.student.get("name", ""),
                "target": student_id
            })

            if student_id == current_id:
                return {
                    "found": True,
                    "student": current.student,
                    "steps": steps,
                    "comparisons": len(steps)
                }

            if student_id < current_id:
                current = current.left
            else:
                current = current.right

        return {
            "found": False,
            "student": None,
            "steps": steps,
            "comparisons": len(steps)
        }

    # SIMPLE SEARCH
    def search(self, student_id):
        return self.search_with_steps(student_id)["student"]

    # INORDER: LEFT, ROOT, RIGHT
    def inorder(self, node=None):
        result = []

        def visit(current):
            if current is None:
                return

            visit(current.left)
            result.append(current.student)
            visit(current.right)

        visit(self.root if node is None else node)
        return result

    # PREORDER: ROOT, LEFT, RIGHT
    def preorder(self):
        result = []

        def visit(node):
            if node is None:
                return

            result.append(node.student)
            visit(node.left)
            visit(node.right)

        visit(self.root)
        return result

    # POSTORDER: LEFT, RIGHT, ROOT
    def postorder(self):
        result = []

        def visit(node):
            if node is None:
                return

            visit(node.left)
            visit(node.right)
            result.append(node.student)

        visit(self.root)
        return result

    # FIND SMALLEST NODE IN A SUBTREE
    def _minimum(self, node):
        while node.left is not None:
            node = node.left
        return node

    # DELETE
    def delete(self, student_id):
        student_id = str(student_id).strip()
        self.root, deleted = self._delete_node(
            self.root, student_id
        )
        return deleted

    def _delete_node(self, node, student_id):
        if node is None:
            return None, False

        if student_id < node.student_id:
            node.left, deleted = self._delete_node(
                node.left, student_id
            )
            return node, deleted

        if student_id > node.student_id:
            node.right, deleted = self._delete_node(
                node.right, student_id
            )
            return node, deleted

        # Node found: no left child
        if node.left is None:
            return node.right, True

        # Node found: no right child
        if node.right is None:
            return node.left, True

        # Node has two children
        successor = self._minimum(node.right)
        node.student = successor.student

        node.right, _ = self._delete_node(
            node.right, successor.student_id
        )

        return node, True

    # TREE DATA FOR VISUALIZATION
    def get_tree_data(self):
        nodes = []
        edges = []

        def visit(node, parent=None):
            if node is None:
                return

            nodes.append({
                "student_id": node.student_id,
                "name": node.student.get("name", ""),
                "instrument": node.student.get("instrument", "")
            })

            if parent is not None:
                edges.append({
                    "from": parent.student_id,
                    "to": node.student_id
                })

            visit(node.left, node)
            visit(node.right, node)

        visit(self.root)

        return {
            "nodes": nodes,
            "edges": edges
        }


# ============================================
# BUILD BST FROM STUDENT DATA
# ============================================

def build_bst(students=None):
    if students is None:
        students = load_students()

    tree = BinarySearchTree()

    for student in students:
        tree.insert(student)

    return tree


# ============================================
# MAIN PROGRAM
# ============================================

if __name__ == "__main__":
    print("=" * 50)
    print("SMART MUSIC ACADEMY-NEW")
    print("BINARY SEARCH TREE")
    print("=" * 50)

    students = load_students()
    bst = build_bst(students)

    if not students:
        print("No student data available.")

    else:
        print("\nBST created successfully!")

        print("\nINORDER TRAVERSAL:")
        for student in bst.inorder():
            print(
                student.get("student_id", ""),
                "-",
                student.get("name", "")
            )

        print("\nPREORDER TRAVERSAL:")
        print([
            student.get("student_id", "")
            for student in bst.preorder()
        ])

        print("\nPOSTORDER TRAVERSAL:")
        print([
            student.get("student_id", "")
            for student in bst.postorder()
        ])

        print("\nSEARCHING FOR S003:")
        result = bst.search_with_steps("S003")

        for step in result["steps"]:
            print("Comparing with:", step["student_id"])

        if result["found"]:
            print("Student found:", result["student"]["name"])
        else:
            print("Student not found.")

        print("Comparisons:", result["comparisons"])

    print("\nBST program completed.")