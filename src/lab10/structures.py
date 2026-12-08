from collections import deque


class Stack:
    def __init__(self):
        self._data = []

    def push(self, item):
        self._data.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._data.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self._data[-1]

    def is_empty(self) -> bool:
        return not self._data


class Queue:
    def __init__(self):
        self._data = deque()

    def enqueue(self, item):
        self._data.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._data.popleft()

    def peek(self):
        if self.is_empty():
            return None
        return self._data[0]

    def is_empty(self) -> bool:
        return not self._data


def is_balanced(s: str) -> bool:
    """Проверка правильности скобочной последовательности (), [], {}."""
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for char in s:
        if char in '([{':
            stack.append(char)
        elif char in ')]}':
            if not stack or stack.pop() != pairs[char]:
                return False
    return len(stack) == 0


# --- БЛОК ДЛЯ ПРОВЕРКИ ---
if __name__ == "__main__":
    print("=== ТЕСТ СТЕКА ===")
    s = Stack()
    s.push(10)
    s.push(20)
    print(f"Верхний элемент: {s.peek()}") 
    print(f"Извлечен: {s.pop()}")         
    print(f"Стек пуст? {s.is_empty()}")   

    print("\n=== ТЕСТ ОЧЕРЕДИ ===")
    q = Queue()
    q.enqueue('A')
    q.enqueue('B')
    print(f"Первый в очереди: {q.peek()}") 
    print(f"Извлечен: {q.dequeue()}")      
    print(f"Очередь пуста? {q.is_empty()}") 

    print("\n=== ТЕСТ СКОБОК ===")
    print(f"Строка '([{{}}])' правильная? {is_balanced('([{}])')}") 
    print(f"Строка '([)]' правильная? {is_balanced('([)]')}")     