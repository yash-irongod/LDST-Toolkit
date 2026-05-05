class DynamicArray:
    def __init__(self, capacity=2):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self.size = 0
        self._data = [None] * capacity

    def append(self, x):
        resized = False
        old_capacity = self.capacity
        if self.size == self.capacity:
            self.capacity *= 2
            new_data = [None] * self.capacity
            for i in range(self.size):
                new_data[i] = self._data[i]
            self._data = new_data
            resized = True
        self._data[self.size] = x
        self.size += 1
        return resized, old_capacity, self.capacity

    def pop(self):
        if self.size == 0:
            raise IndexError("pop from empty dynamic array")
        value = self._data[self.size - 1]
        self._data[self.size - 1] = None
        self.size -= 1
        return value

    def elements(self):
        return [self._data[i] for i in range(self.size)]

    def __str__(self):
        return str(self.elements())


class SLLNode:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, x):
        self.head = SLLNode(x, self.head)

    def insert_at_end(self, x):
        new_node = SLLNode(x)
        if self.head is None:
            self.head = new_node
            return
        cur = self.head
        while cur.next is not None:
            cur = cur.next
        cur.next = new_node

    def delete_by_value(self, x):
        if self.head is None:
            return False
        if self.head.data == x:
            self.head = self.head.next
            return True
        prev = self.head
        cur = self.head.next
        while cur is not None:
            if cur.data == x:
                prev.next = cur.next
                return True
            prev = cur
            cur = cur.next
        return False

    def traverse(self):
        vals = []
        cur = self.head
        while cur is not None:
            vals.append(cur.data)
            cur = cur.next
        return vals

    def __str__(self):
        return " -> ".join(map(str, self.traverse())) if self.head else "Empty"


class DLLNode:
    def __init__(self, data, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, x):
        new_node = DLLNode(x)
        if self.head is None:
            self.head = self.tail = new_node
            return
        self.tail.next = new_node
        new_node.prev = self.tail
        self.tail = new_node

    def insert_after_node(self, target, x):
        cur = self.head
        while cur is not None:
            if cur.data == target:
                new_node = DLLNode(x, prev=cur, next=cur.next)
                if cur.next is not None:
                    cur.next.prev = new_node
                else:
                    self.tail = new_node
                cur.next = new_node
                return True
            cur = cur.next
        return False

    def delete_at_position(self, pos):
        if pos < 0 or self.head is None:
            return False

        cur = self.head
        idx = 0
        while cur is not None and idx < pos:
            cur = cur.next
            idx += 1

        if cur is None:
            return False

        if cur.prev is not None:
            cur.prev.next = cur.next
        else:
            self.head = cur.next

        if cur.next is not None:
            cur.next.prev = cur.prev
        else:
            self.tail = cur.prev

        return True

    def traverse_forward(self):
        vals = []
        cur = self.head
        while cur is not None:
            vals.append(cur.data)
            cur = cur.next
        return vals

    def __str__(self):
        return " <-> ".join(map(str, self.traverse_forward())) if self.head else "Empty"


class StackADT:
    def __init__(self):
        self._list = SinglyLinkedList()
        self._size = 0

    def push(self, x):
        self._list.insert_at_beginning(x)
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        value = self._list.head.data
        self._list.head = self._list.head.next
        self._size -= 1
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._list.head.data

    def is_empty(self):
        return self._size == 0

    def size(self):
        return self._size


class QueueADT:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def enqueue(self, x):
        new_node = SLLNode(x)
        if self.tail is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        value = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value

    def front(self):
        if self.is_empty():
            raise IndexError("front from empty queue")
        return self.head.data

    def is_empty(self):
        return self._size == 0

    def size(self):
        return self._size

    def __str__(self):
        vals = []
        cur = self.head
        while cur is not None:
            vals.append(cur.data)
            cur = cur.next
        return "Front -> " + " -> ".join(map(str, vals)) if vals else "Empty"


def is_balanced(expr):
    stack = StackADT()
    pairs = {')': '(', ']': '[', '}': '{'}
    openings = set(pairs.values())

    for ch in expr:
        if ch in openings:
            stack.push(ch)
        elif ch in pairs:
            if stack.is_empty() or stack.pop() != pairs[ch]:
                return False

    return stack.is_empty()


def run_dynamic_array_tests():
    print("=== Task 1: Dynamic Array Simulation ===")
    arr = DynamicArray(capacity=2)
    print(f"Start -> size={arr.size}, capacity={arr.capacity}, array={arr}")

    for i in range(1, 13):
        resized, old_cap, new_cap = arr.append(i)
        if resized:
            print(f"Resize happened: capacity {old_cap} -> {new_cap}")
        print(f"append({i}) -> size={arr.size}, capacity={arr.capacity}, array={arr}")

    for _ in range(3):
        removed = arr.pop()
        print(f"pop() -> removed {removed}, size={arr.size}, capacity={arr.capacity}, array={arr}")
    print()


def run_sll_tests():
    print("=== Task 2A: Singly Linked List ===")
    sll = SinglyLinkedList()
    sll.insert_at_beginning(3)
    print(f"After insert_at_beginning(3): {sll}")
    sll.insert_at_end(3)
    print(f"After insert_at_end(3): {sll}")
    deleted = sll.delete_by_value(3)
    print(f"delete_by_value(3): {'Deleted one node' if deleted else 'Value not found'}")
    print(f"After delete: {sll}")
    print()


def run_dll_tests():
    print("=== Task 2B: Doubly Linked List ===")
    dll = DoublyLinkedList()
    for v in [10, 20, 30, 40]:
        dll.append(v)

    print(f"Initial list: {dll}")
    inserted = dll.insert_after_node(20, 25)
    print(f"insert_after_node(20, 25): {'Success' if inserted else 'Target not found'}")
    print(f"After insert: {dll}")

    deleted1 = dll.delete_at_position(1)
    print(f"delete_at_position(1): {'Success' if deleted1 else 'Invalid position'}")
    print(f"After deleting position 1: {dll}")

    last_pos = len(dll.traverse_forward()) - 1
    deleted_last = dll.delete_at_position(last_pos)
    print(f"delete_at_position(last): {'Success' if deleted_last else 'Invalid position'}")
    print(f"After deleting last position: {dll}")
    print()


def run_stack_tests():
    print("=== Task 3A: Stack using Singly Linked List ===")
    stack = StackADT()
    print(f"Initial stack empty? {stack.is_empty()}")
    stack.push(5)
    stack.push(10)
    stack.push(15)
    print(f"After pushes -> size={stack.size()}, peek={stack.peek()}")
    print(f"pop() -> {stack.pop()}")
    print(f"After pop -> size={stack.size()}, peek={stack.peek()}")
    print()


def run_queue_tests():
    print("=== Task 3B: Queue using Singly Linked List ===")
    queue = QueueADT()
    print(f"Initial queue empty? {queue.is_empty()}")
    queue.enqueue(100)
    queue.enqueue(200)
    queue.enqueue(300)
    print(f"After enqueues -> size={queue.size()}, front={queue.front()}")
    print(f"dequeue() -> {queue.dequeue()}")
    print(f"After dequeue -> size={queue.size()}, front={queue.front()}")
    print()


def run_parentheses_tests():
    print("=== Task 4: Balanced Parentheses Checker ===")
    tests = ["([])", "([)]", "(((", ""]
    for expr in tests:
        result = is_balanced(expr)
        label = "Balanced" if result else "Not balanced"
        shown = expr if expr != "" else '""'
        print(f"{shown} -> {label}")
    print()


def main():
    run_dynamic_array_tests()
    run_sll_tests()
    run_dll_tests()
    run_stack_tests()
    run_queue_tests()
    run_parentheses_tests()


if __name__ == "__main__":
    main()