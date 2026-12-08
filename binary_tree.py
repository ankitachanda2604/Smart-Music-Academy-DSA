import json


# Load students from JSON file
def load_students():
    with open("data/students.json", "r") as file:
        return json.load(file)


# Binary Tree Node
class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# Championship Binary Tree
class ChampionshipTree:

    def __init__(self):
        self.root = None

    def create_bracket(self, students):

        if len(students) < 5:
            self.root = None
            return

        # Create student nodes
        student_nodes = []

        for student in students:
            node = TreeNode({
                "student_id": student["student_id"],
                "name": student["name"],
                "instrument": student.get("instrument", ""),
                "registration_date": student.get("registration_date", "")
            })

            student_nodes.append(node)

        # ------------------------------------------------
        # MATCH 1
        # ------------------------------------------------
        match_1 = TreeNode("MATCH 1")

        match_1.left = student_nodes[3]       # S004
        match_1.right = student_nodes[4]      # S1002

        # ------------------------------------------------
        # MATCH 2
        # ------------------------------------------------
        match_2 = TreeNode("MATCH 2")

        match_2.left = match_1                # MATCH 1
        match_2.right = student_nodes[2]      # S003

        # ------------------------------------------------
        # MATCH 3
        # ------------------------------------------------
        match_3 = TreeNode("MATCH 3")

        match_3.left = match_2                # MATCH 2
        match_3.right = student_nodes[1]      # S002

        # ------------------------------------------------
        # CHAMPIONSHIP
        # ------------------------------------------------
        championship = TreeNode("CHAMPIONSHIP")

        championship.left = match_3            # MATCH 3
        championship.right = student_nodes[0]  # S001

        # Root
        self.root = championship

    # Convert tree into a structure for Flask/JavaScript
    def get_tree_structure(self):

        def convert(node):

            if node is None:
                return None

            # Student node
            if isinstance(node.value, dict):

                return {
                    "type": "student",
                    "student_id": node.value["student_id"],
                    "name": node.value["name"],
                    "instrument": node.value["instrument"],
                    "registration_date": node.value["registration_date"],
                    "left": convert(node.left),
                    "right": convert(node.right)
                }

            # Match / Championship node
            return {
                "type": "match",
                "label": node.value,
                "left": convert(node.left),
                "right": convert(node.right)
            }

        return convert(self.root)


# ------------------------------------------------
# TEST THE TREE
# ------------------------------------------------

if __name__ == "__main__":

    students = load_students()

    tree = ChampionshipTree()

    tree.create_bracket(students)

    print("\nCHAMPIONSHIP BINARY TREE\n")

    print("Root:", tree.root.value)

    print("Left Child:", tree.root.left.value)

    print(
        "Right Child:",
        tree.root.right.value["student_id"]
        if isinstance(tree.root.right.value, dict)
        else tree.root.right.value
    )

    print("\nTree Structure:")

    print(json.dumps(tree.get_tree_structure(), indent=4))