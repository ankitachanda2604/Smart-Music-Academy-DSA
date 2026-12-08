# ============================================
# SMART MUSIC ACADEMY-NEW
# TREE TRAVERSALS FOR CHAMPIONSHIP
# ============================================


class TreeTraversal:
    """
    Performs different Tree Traversals
    on the Championship Binary Tree.
    """

    # ----------------------------------------
    # INORDER TRAVERSAL
    # Left → Root → Right
    # ----------------------------------------

    def inorder(self, node):

        if node is None:
            return []

        result = []

        result.extend(
            self.inorder(node.left)
        )

        result.append(node.value)

        result.extend(
            self.inorder(node.right)
        )

        return result


    # ----------------------------------------
    # PREORDER TRAVERSAL
    # Root → Left → Right
    # ----------------------------------------

    def preorder(self, node):

        if node is None:
            return []

        result = []

        result.append(node.value)

        result.extend(
            self.preorder(node.left)
        )

        result.extend(
            self.preorder(node.right)
        )

        return result


    # ----------------------------------------
    # POSTORDER TRAVERSAL
    # Left → Right → Root
    # ----------------------------------------

    def postorder(self, node):

        if node is None:
            return []

        result = []

        result.extend(
            self.postorder(node.left)
        )

        result.extend(
            self.postorder(node.right)
        )

        result.append(node.value)

        return result


# ============================================
# DISPLAY NODE VALUE
# ============================================

def display_value(value):

    if isinstance(value, dict):

        # Match node
        if value.get("type") == "match":

            return value.get(
                "label",
                "MATCH"
            )

        # Student node
        if value.get("student_id"):

            return (
                value.get("student_id")
                + " - "
                + value.get("name", "")
            )

    return str(value)


# ============================================
# SIMPLE TEST
# ============================================

if __name__ == "__main__":

    from binary_tree import (
        ChampionshipTree,
        load_students
    )


    # ----------------------------------------
    # LOAD REAL STUDENT DATA
    # ----------------------------------------

    students = load_students()


    if len(students) < 5:

        print(
            "At least 5 students are required."
        )

    else:

        # ------------------------------------
        # CREATE CHAMPIONSHIP TREE
        # ------------------------------------

        championship = ChampionshipTree()

        championship.create_bracket(
            students
        )


        # ------------------------------------
        # CREATE TRAVERSAL OBJECT
        # ------------------------------------

        traversal = TreeTraversal()


        print()

        print("=" * 50)

        print("       SMART MUSIC ACADEMY-NEW")

        print("       CHAMPIONSHIP TREE TRAVERSALS")

        print("=" * 50)


        # ====================================
        # INORDER
        # ====================================

        print()

        print("INORDER TRAVERSAL")

        print("Left → Root → Right")

        print("-" * 30)


        inorder_result = traversal.inorder(
            championship.root
        )


        for i, value in enumerate(
            inorder_result,
            start=1
        ):

            print(
                f"{i}. {display_value(value)}"
            )


        # ====================================
        # PREORDER
        # ====================================

        print()

        print("PREORDER TRAVERSAL")

        print("Root → Left → Right")

        print("-" * 30)


        preorder_result = traversal.preorder(
            championship.root
        )


        for i, value in enumerate(
            preorder_result,
            start=1
        ):

            print(
                f"{i}. {display_value(value)}"
            )


        # ====================================
        # POSTORDER
        # ====================================

        print()

        print("POSTORDER TRAVERSAL")

        print("Left → Right → Root")

        print("-" * 30)


        postorder_result = traversal.postorder(
            championship.root
        )


        for i, value in enumerate(
            postorder_result,
            start=1
        ):

            print(
                f"{i}. {display_value(value)}"
            )


        print()

        print("=" * 50)

        print(
            "All tree traversals completed successfully."
        )

        print("=" * 50)