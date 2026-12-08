from typing import Any

class Node:
    def __init__(self, value: Any, next: 'Node' | None = None):
        self.value = value
        self.next = next

def ll_from_list(values: list) -> Node | None:
    """Создаёт связанный список из списка значений."""
    head = None
    for value in values[::-1]:
        head = Node(value, head)
    return head

def ll_to_list(head: Node | None) -> list:
    """Создаёт список значений из связанного списка."""
    result = []
    current = head
    while current:
        result.append(current.value)
        current = current.next
    return result

def ll_length(head: Node | None) -> int:
    """Возвращает количество узлов в списке."""
    count = 0
    current = head
    while current:
        count += 1
        current = current.next
    return count

def ll_prepend(head: Node | None, value: Any) -> Node:
    """Добавляет элемент в начало связанного списка."""
    return Node(value, head)

def ll_append(head: Node | None, value: Any) -> Node:
    """Добавляет элемент в конец связанного списка."""
    if head is None:
        return Node(value)
    current = head
    while current.next is not None:
        current = current.next
    current.next = Node(value)
    return head

def ll_insert(head: Node | None, idx: int, value: Any) -> Node:
    """Вставляет элемент в связанный список по индексу."""
    if idx == 0:
        return Node(value, head)
    current = head
    for _ in range(idx - 1):
        if current is None:
            raise IndexError("Индекс вне диапазона")
        current = current.next
    if current is None:
        raise IndexError("Индекс вне диапазона")
    current.next = Node(value, current.next)
    return head

def ll_remove(head: Node | None, value: Any) -> Node | None:
    """Удаляет первое вхождение значения из списка."""
    if head is None:
        raise ValueError("Список пуст")
    if head.value == value:
        return head.next
    current = head
    while current.next:
        if current.next.value == value:
            current.next = current.next.next
            return head
        current = current.next
    raise ValueError(f"Значение {value} не найдено в списке")

def ll_reverse(head: Node | None) -> Node | None:
    """Разворачивает связанный список."""
    prev = None
    current = head
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    return prev

def ll_repr(head: Node | None) -> str:
    """Возвращает строковое представление связанного списка."""
    values = []
    current = head
    while current:
        values.append(str(current.value))
        current = current.next
    return " -> ".join(values)

if __name__ == "__main__":
    print(f"ll_from_list([1, 2, 3]) = {ll_repr(ll_from_list([1, 2, 3]))}")
    print(f'll_to_list(ll_from_list([1, 2, 3])) = {ll_to_list(ll_from_list([1, 2, 3]))}')
    print(f'll_length(ll_from_list([1, 2, 3])) = {ll_length(ll_from_list([1, 2, 3]))}')
    print(f'll_prepend(ll_from_list([1, 2, 3]), 0) = {ll_repr(ll_prepend(ll_from_list([1, 2, 3]), 0))}')
    print(f'll_append(ll_from_list([1, 2, 3]), 4) = {ll_repr(ll_append(ll_from_list([1, 2, 3]), 4))}')
    print(f'll_insert(ll_from_list([1, 2, 3]), 1, 1.5) = {ll_repr(ll_insert(ll_from_list([1, 2, 3]), 1, 1.5))}')
    print(f'll_remove(ll_from_list([1, 2, 3]), 1) = {ll_repr(ll_remove(ll_from_list([1, 2, 3]), 1))}')
    print(f'll_reverse(ll_from_list([1, 2, 3])) = {ll_repr(ll_reverse(ll_from_list([1, 2, 3])))}')
    print(f'll_repr(ll_from_list([1, 2, 3])) = {ll_repr(ll_from_list([1, 2, 3]))}')