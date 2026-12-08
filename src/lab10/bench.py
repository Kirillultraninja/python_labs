import timeit
import csv
from collections import deque
from src.lab10.linked_list import ll_from_list, ll_prepend

def bench_queue(n: int):
    """Сравнение n операций pop(0) у list и popleft() у deque."""
    lst = list(range(n))
    dq = deque(range(n))
    
    # Замер для list
    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    
    # Замер для deque (нужно пересоздать, так как первый цикл всё удалил)
    dq = deque(range(n))
    t_deque = timeit.timeit(lambda: dq.popleft(), number=n)
    
    return t_list, t_deque


def bench_prepend(n: int):
    """Сравнение n вставок в начало list и ll_prepend."""
    # Для list
    lst = []
    t_list = timeit.timeit(lambda: lst.insert(0, 1), number=n)
    
    # Для связного списка
    head = None
    t_ll = timeit.timeit(lambda: ll_prepend(head, 1), number=n)
    
    return t_list, t_ll


def main():
    results = []
    for n in (10_000, 100_000):
        # Очередь
        t_list_q, t_deque = bench_queue(n)
        results.append({
            "operation": "queue_pop",
            "n": n,
            "list_time": t_list_q,
            "alt_time": t_deque,
            "ratio": t_list_q / t_deque if t_deque > 0 else float('inf')
        })
        
        # Вставка в начало
        t_list_p, t_ll = bench_prepend(n)
        results.append({
            "operation": "prepend",
            "n": n,
            "list_time": t_list_p,
            "alt_time": t_ll,
            "ratio": t_list_p / t_ll if t_ll > 0 else float('inf')
        })
    
    # Вывод в консоль
    print(f"{'Операция':<15} {'n':<10} {'list':<12} {'deque/ll':<12} {'во сколько раз':<15}")
    print("-" * 70)
    for r in results:
        print(f"{r['operation']:<15} {r['n']:<10} {r['list_time']:<12.6f} {r['alt_time']:<12.6f} {r['ratio']:<15.2f}")
    
    # Сохранение в CSV
    with open("data/lab10/bench.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["operation", "n", "list_time", "alt_time", "ratio"])
        writer.writeheader()
        writer.writerows(results)
    print("\nРезультаты сохранены в data/lab10/bench.csv")

if __name__ == "__main__":
    main()