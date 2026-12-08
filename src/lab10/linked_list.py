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

# --- БЛОК ДЛЯ ПРОВЕРКИ ---
if __name__ == "__main__":
    print("=== ТЕСТ СВЯЗНОГО СПИСКА ===")
    head = ll_from_list([1, 2, 3])
    head = ll_prepend(head, 0)
    print('Список:', ll_repr(head))
    head = ll_reverse(head)
    print('Развернутый:', ll_repr(head))