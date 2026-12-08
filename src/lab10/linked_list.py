class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self._size = 0

    def append(self, value):
        """Добавить элемент в конец списка"""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        # ИСПРАВЛЕНО: увеличиваем размер
        self._size += 1

    def prepend(self, value):
        """Добавить элемент в начало списка"""
        new_node = Node(value, next=self.head)
        self.head = new_node
        # ИСПРАВЛЕНО: обновляем размер
        self._size += 1

    def insert(self, idx, value):
        """Вставка по индексу."""
        if idx < 0:
            raise IndexError("negative index is not supported")
        if idx == 0:
            self.prepend(value)
            return
        current = self.head
        # ИСПРАВЛЕНО: проверка выхода за границы
        for _ in range(idx - 1):
            if current is None:
                raise IndexError("index out of range")
            current = current.next
        if current is None:
            raise IndexError("index out of range")
        new_node = Node(value, next=current.next)
        current.next = new_node
        # ИСПРАВЛЕНО: увеличиваем размер
        self._size += 1

    def remove(self, value):
        """Удалить первое вхождение значения."""
        if self.head is None:
            raise ValueError("list is empty")
        if self.head.value == value:
            self.head = self.head.next
            self._size -= 1
            return
        current = self.head
        while current.next:
            if current.next.value == value:
                current.next = current.next.next
                self._size -= 1
                return
            current = current.next
        raise ValueError(f"value {value} not found")

    def reverse(self):
        """Развернуть список на месте."""
        prev = None
        current = self.head
        while current:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
        self.head = prev

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.value
            current = current.next

    def __len__(self):
        # ИСПРАВЛЕНО: возвращаем актуальный размер
        return self._size

    def __repr__(self):
        values = list(self)
        return f"SinglyLinkedList({values})"
if __name__ == "__main__":
    print("=== ТЕСТ СВЯЗНОГО СПИСКА ===")
    ll = SinglyLinkedList()
    ll.append(1)
    ll.append(2)
    ll.prepend(0)
    ll.insert(2, 1.5)
    print(f"Список после добавлений: {ll}")
    print(f"Размер списка: {len(ll)}")
    
    ll.remove(1.5)
    print(f"После удаления 1.5: {ll}")
    
    ll.reverse()
    print(f"После разворота: {ll}")