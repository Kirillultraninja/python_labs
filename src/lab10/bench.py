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