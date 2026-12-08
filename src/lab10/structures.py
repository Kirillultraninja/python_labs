from collections import deque

def stack_push(st: list, item) -> None:
    st.append(item)

def stack_pop(st: list):
    if not st:
        raise IndexError("pop from empty stack")
    return st.pop()

def stack_peek(st: list):
    if not st:
        return None
    return st[-1]

def stack_is_empty(st: list) -> bool:
    return len(st) == 0

def queue_enqueue(q: deque, item) -> None:
    q.append(item)

def queue_dequeue(q: deque):
    if not q:
        raise IndexError("dequeue from empty queue")
    return q.popleft()

def queue_peek(q: deque):
    if not q:
        return None
    return q[0]

def queue_is_empty(q: deque) -> bool:
    return len(q) == 0

def is_balanced(s: str) -> bool:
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
    print("=== ТЕСТ СТЕКА И ОЧЕРЕДИ ===")
    st = []
    stack_push(st, 1)
    stack_push(st, 2)
    print('Стек:', st)
    print('Pop:', stack_pop(st))
    print('Скобки ([{}]):', is_balanced('([{}])'))
    print('Скобки ([)]:', is_balanced('([)]'))