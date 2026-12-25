import time
import tracemalloc
from collections import deque

def measure_performance(f):
    def w(*a):
        tracemalloc.start()
        t = time.perf_counter_ns()
        r = f(*a)
        elapsed_ns = time.perf_counter_ns() - t
        peak = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
        print(f"Время: {elapsed_ns} нс, Память: {peak / 1024:.2f} КБ")
        return r
    return w

@measure_performance
def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    result = []

    while queue:
        vertex = queue.popleft()
        result.append(vertex)

        for neighbor in graph.get(vertex, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result

graph = {}
n = int(input("Введите количество вершин: "))

for _ in range(n):
    node = input("Вершина: ").strip()
    neighbors = input(f"Соседи вершины {node} (через пробел): ").split()
    graph[node] = neighbors

start_node = input("Стартовая вершина: ").strip()

if start_node in graph:
    print("Обход в ширину:", bfs(graph, start_node))
else:
    print("Такой вершины нет в графе.")
