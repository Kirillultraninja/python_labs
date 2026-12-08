# ЛР10 — Структуры данных: Stack, Queue, Linked List и бенчмарки

## Содержание
- [Теоретическая часть](#теоретическая-часть)
  - [Стек](#стек)
  - [Очередь](#очередь)
  - [Односвязный список](#односвязный-список)
- [Реализация стека и очереди](#реализация-стека-и-очереди)
- [Реализация односвязного списка](#реализация-односвязного-списка)
- [Бенчмарки](#бенчмарки)
- [Выводы](#выводы)

## Теоретическая часть

### Стек
Стек — структура данных принципа **LIFO** (Last In, First Out): последним добавленным элементом извлекается первым. В лабораторной стек реализован на базе обычного `list`; вершиной считается последний элемент списка.

| Операция | Сложность |
|---|---|
| Добавление элемента (`push`) | O(1) |
| Удаление верхнего элемента (`pop`) | O(1) |
| Просмотр верхнего элемента (`peek`) | O(1) |
| Проверка на пустоту (`is_empty`) | O(1) |

### Очередь
Очередь — структура данных принципа **FIFO** (First In, First Out): первым извлекается элемент, который был добавлен раньше. Реализация использует `collections.deque`:
- элементы добавляются справа методом `append`;
- элементы извлекаются слева методом `popleft`;
- обе операции выполняются за O(1).

В обычном `list` операция `pop(0)` выполняется за O(n), потому что после удаления первого элемента все остальные элементы сдвигаются влево.

| Операция | Сложность в `deque` |
|---|---|
| Добавление в конец (`enqueue`) | O(1) |
| Извлечение из начала (`dequeue`) | O(1) |
| Просмотр первого элемента (`peek`) | O(1) |
| Проверка на пустоту (`is_empty`) | O(1) |

### Односвязный список
Односвязный список состоит из узлов. Каждый узел хранит значение `value` и ссылку `next` на следующий узел. Конец списка обозначается `None`. Сам список задаётся ссылкой на голову `head`.

| Операция | Сложность |
|---|---|
| Вставка в начало (`prepend`) | O(1) |
| Вставка в конец (`append`) | O(n) |
| Вставка по индексу (`insert`) | O(n) |
| Поиск и удаление (`remove`) | O(n) |
| Доступ по индексу (`__iter__`) | O(n) |
| Обращение списка на месте (`reverse`) | O(n) |

Голова списка может измениться. Поэтому методы, которые могут изменить голову, обновляют `self.head` внутри класса, а не возвращают новую голову.

## Реализация стека и очереди

### Код `src/lab10/structures.py`

```python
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