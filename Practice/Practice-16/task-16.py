import heapq


def dijkstra_shortest_path(
    graph: dict[str, list[tuple[str, int | float]]],
    start: str,
    end: str,
) -> tuple[int | float, list[str]]:
    distances: dict[str, int | float] = {node: float("inf") for node in graph}
    distances[start] = 0
    previous: dict[str, str | None] = {node: None for node in graph}
    priority_queue: list[tuple[int | float, str]] = [(0, start)]

    while priority_queue:
        current_dist, current_node = heapq.heappop(priority_queue)

        if current_dist > distances[current_node]:
            continue

        if current_node == end:
            break

        for neighbor, weight in graph.get(current_node, []):
            new_dist = current_dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (new_dist, neighbor))

    if distances[end] == float("inf"):
        return float("inf"), []

    path: list[str] = []
    curr: str | None = end
    while curr is not None:
        path.append(curr)
        curr = previous[curr]
    path.reverse()

    return distances[end], path


if __name__ == "__main__":
    delivery_graph: dict[str, list[tuple[str, int | float]]] = {
        "Склад": [("A", 4), ("B", 2)],
        "A": [("C", 5), ("D", 10)],
        "B": [("A", 1), ("C", 8)],
        "C": [("D", 2), ("Клієнт", 6)],
        "D": [("Клієнт", 3)],
        "Клієнт": [],
    }

    total_cost, route = dijkstra_shortest_path(delivery_graph, "Склад", "Клієнт")
    print(f"Вартість маршруту: {total_cost}")
    print(f"Маршрут: {' -> '.join(route)}")