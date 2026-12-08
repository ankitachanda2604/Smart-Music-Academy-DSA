
import json
import os


# Location of competition score data
DATA_FILE = os.path.join(
    os.path.dirname(__file__),
    "data",
    "scores.json"
)


def load_scores():
    """Load competition scores from the JSON file."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        if isinstance(data, dict):
            return data.get("scores", [])

        return []

    except (FileNotFoundError, json.JSONDecodeError):
        return []


class MaxHeap:
    """Max Heap for prioritizing competition participants."""

    def __init__(self):
        self.heap = []

    def insert(self, participant):
        """Insert a participant into the Max Heap."""
        self.heap.append(participant)
        self._heapify_up(len(self.heap) - 1)

    def _heapify_up(self, index):
        """Move an element upward to maintain the heap property."""
        while index > 0:
            parent = (index - 1) // 2

            current_score = float(
                self.heap[index].get("final_score", 0) or 0
            )
            parent_score = float(
                self.heap[parent].get("final_score", 0) or 0
            )

            if current_score <= parent_score:
                break

            self.heap[index], self.heap[parent] = (
                self.heap[parent],
                self.heap[index]
            )

            index = parent

    def remove_top(self):
        """Remove and return the highest-scoring participant."""
        if not self.heap:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        highest = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._heapify_down(0)

        return highest

    def _heapify_down(self, index):
        """Move an element downward to maintain the heap property."""
        size = len(self.heap)

        while True:
            largest = index
            left = 2 * index + 1
            right = 2 * index + 2

            if left < size:
                left_score = float(
                    self.heap[left].get("final_score", 0) or 0
                )
                largest_score = float(
                    self.heap[largest].get("final_score", 0) or 0
                )

                if left_score > largest_score:
                    largest = left

            if right < size:
                right_score = float(
                    self.heap[right].get("final_score", 0) or 0
                )
                largest_score = float(
                    self.heap[largest].get("final_score", 0) or 0
                )

                if right_score > largest_score:
                    largest = right

            if largest == index:
                break

            self.heap[index], self.heap[largest] = (
                self.heap[largest],
                self.heap[index]
            )

            index = largest

    def get_priority_order(self):
        """Return participants from highest to lowest score."""
        result = []
        temp_heap = MaxHeap()

        for participant in self.heap:
            temp_heap.insert(participant.copy())

        while temp_heap.heap:
            result.append(temp_heap.remove_top())

        return result

    def is_empty(self):
        return len(self.heap) == 0

    def __len__(self):
        return len(self.heap)


def build_priority_queue(scores):
    """Build a Max Heap from competition scores."""
    priority_queue = MaxHeap()

    for participant in scores:
        priority_queue.insert(participant)

    return priority_queue


if __name__ == "__main__":
    scores = load_scores()

    if not scores:
        print("No competition scores found in data/scores.json.")

    else:
        priority_queue = build_priority_queue(scores)

        print("\nSMART MUSIC ACADEMY")
        print("Competition Priority Queue")
        print("-" * 55)

        rank = 1

        while not priority_queue.is_empty():
            participant = priority_queue.remove_top()

            print(
                f"Rank {rank}: "
                f"{participant.get('name', 'Unknown')} | "
                f"ID: {participant.get('student_id', 'N/A')} | "
                f"Score: {participant.get('final_score', 0)}"
            )

            rank += 1