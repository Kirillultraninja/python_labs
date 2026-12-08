# Отчет по лабораторной работе №10

## Структуры данных: Стек, Очередь, Связный список и Бенчмарки

В ходе работы были реализованы базовые структуры данных на языке Python (функциональный подход), а также проведено сравнение их производительности со встроенными структурами языка.

## 1. Теоретическая часть и сложность операций

*   **Стек (Stack, LIFO)**: Последним пришел — первым ушел. Реализован на базе `list`. Вершина — конец списка.
    *   Добавление (`push`), извлечение (`pop`), просмотр (`peek`): **O(1)**.
*   **Очередь (Queue, FIFO)**: Первым пришел — первым ушел. Реализована на базе `collections.deque`.
    *   Добавление (`enqueue`), извлечение (`dequeue`), просмотр (`peek`): **O(1)**. Использование обычного списка и `pop(0)` дало бы O(n) из-за сдвига элементов.
*   **Односвязный список (Linked List)**: Каждый узел хранит значение и ссылку на следующий.
    *   Вставка в начало (`ll_prepend`): **O(1)**.
    *   Вставка в конец, по индексу, поиск и удаление: **O(n)**.
    *   Разворот списка (`ll_reverse`): **O(n)**.

---

## 2. Реализация стека и очереди (`src/lab10/structures.py`)

```python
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
```

### Проверка работы структур (Скриншот 1)
Запустите в консоли из корня проекта:
```powershell
python -c "from src.lab10.structures import *; st=[]; stack_push(st, 1); stack_push(st, 2); print('Стек:', st); print('Pop:', stack_pop(st)); print('Скобки ([{}]):', is_balanced('([{}])')); print('Скобки ([)]:', is_balanced('([)]'))"
```

---

## 3. Реализация односвязного списка (`src/lab10/linked_list.py`)

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def ll_from_list(values: list):
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head

def ll_to_list(head) -> list:
    res = []
    cur = head
    while cur:
        res.append(cur.value)
        cur = cur.next
    return res

def ll_length(head) -> int:
    count = 0
    cur = head
    while cur:
        count += 1
        cur = cur.next
    return count

def ll_prepend(head, value):
    return Node(value, head)

def ll_append(head, value):
    new_node = Node(value)
    if not head:
        return new_node
    cur = head
    while cur.next:
        cur = cur.next
    cur.next = new_node
    return head

def ll_insert(head, idx: int, value):
    if idx < 0:
        raise IndexError("negative index")
    if idx == 0:
        return ll_prepend(head, value)
    cur = head
    for _ in range(idx - 1):
        if cur is None:
            raise IndexError("index out of range")
        cur = cur.next
    if cur is None:
        raise IndexError("index out of range")
    cur.next = Node(value, cur.next)
    return head

def ll_remove(head, value):
    if not head:
        raise ValueError("list is empty")
    if head.value == value:
        return head.next
    cur = head
    while cur.next:
        if cur.next.value == value:
            cur.next = cur.next.next
            return head
        cur = cur.next
    raise ValueError(f"value {value} not found")

def ll_reverse(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev

def ll_repr(head) -> str:
    if not head: return "None"
    parts = []
    cur = head
    while cur:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    parts.append("None")
    return " -> ".join(parts)
```

### Проверка работы списка (Скриншот 2)
Запустите в консоли:
```powershell
python -c "from src.lab10.linked_list import *; head = ll_from_list([1, 2, 3]); head = ll_prepend(head, 0); print('Список:', ll_repr(head)); head = ll_reverse(head); print('Развернутый:', ll_repr(head))"
```

---

## 4. Бенчмарки (`src/lab10/bench.py`)

Сравнение `list.pop(0)` с `deque.popleft()`, а также `list.insert(0, x)` с `ll_prepend`. Результаты сохраняются в `data/lab10/bench.csv`.

```python
import timeit
import csv
import os
from collections import deque
from src.lab10.linked_list import ll_prepend

def main():
    os.makedirs("data/lab10", exist_ok=True)
    results = []
    
    for n in (10_000, 100_000):
        # 1. Очередь: list.pop(0) vs deque.popleft()
        lst_q = list(range(n))
        t_list_q = timeit.timeit(lambda: lst_q.pop(0), number=n)
        
        dq = deque(range(n))
        t_deque = timeit.timeit(lambda: dq.popleft(), number=n)
        
        results.append(("queue_pop", n, t_list_q, t_deque, t_list_q / t_deque if t_deque else 0))
        
        # 2. Вставка в начало: list.insert(0) vs ll_prepend
        def bench_list_insert():
            lst = []
            for i in range(n):
                lst.insert(0, i)
        t_list_p = timeit.timeit(bench_list_insert, number=1)
        
        def bench_ll_prepend():
            head = None
            for i in range(n):
                head = ll_prepend(head, i)
        t_ll = timeit.timeit(bench_ll_prepend, number=1)
        
        results.append(("prepend", n, t_list_p, t_ll, t_list_p / t_ll if t_ll else 0))
    
    # Вывод в консоль и сохранение в CSV
    print(f"{'Operation':<12} | {'n':<8} | {'list':<10} | {'deque/ll':<10} | {'ratio':<5}")
    print("-" * 55)
    
    with open("data/lab10/bench.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["operation", "n", "list_time", "alt_time", "ratio"])
        
        for op, n, t1, t2, ratio in results:
            print(f"{op:<12} | {n:<8} | {t1:<10.5f} | {t2:<10.5f} | {ratio:<5.1f}")
            writer.writerow([op, n, f"{t1:.5f}", f"{t2:.5f}", f"{ratio:.1f}"])

if __name__ == "__main__":
    main()
```

### Запуск бенчмарков (Скриншот 3)
Запустите в консоли:
```powershell
python -m src.lab10.bench
```

---

## 5. Анализ результатов

1.  **Очередь (list vs deque):** Операция `pop(0)` у списка требует сдвига всех оставшихся элементов влево (сложность O(n)), поэтому при 100 000 элементов она работает в сотни раз медленнее, чем `popleft()` у `deque` (сложность O(1)).
2.  **Вставка в начало (list.insert vs ll_prepend):** Вставка в начало обычного массива также требует сдвига всех элементов (O(n)). В связном списке мы просто создаем новый узел и меняем ссылку на голову, что занимает O(1) времени независимо от длины списка. Колонка `ratio` наглядно показывает, во сколько раз альтернативные структуры быстрее.

## Что сдать:
1.  Код: `src/lab10/structures.py`, `src/lab10/linked_list.py`, `src/lab10/bench.py`
2.  README: этот файл.
3.  Скриншоты: терминал с выводом проверок и таблицы бенчмарков (положить в `images/lab10/`).
4.  Данные: файл `data/lab10/bench.csv`, созданный после запуска `bench.py`.