import heapq
def binary_search(sorted_items, target):
    low = 0
    high = len(sorted_items) - 1

    while low <= high:
        middle = (low + high) // 2

        if sorted_items[middle] == target:
            return middle
        elif sorted_items[middle] < target:
            low = middle + 1
        else:
            high = middle - 1

    return -1


def merge_sort(items, key=None):
    """Return a new stable list sorted in ascending order."""

    if key is None:
        key = lambda x: x

    if len(items) <= 1:
        return items.copy()

    mid = len(items) // 2

    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def find_duplicates(ids):
    """Return unique duplicate IDs in alphabetical order."""

    seen = set()
    duplicates = set()

    for parcel_id in ids:
        if parcel_id in seen:
            duplicates.add(parcel_id)
        else:
            seen.add(parcel_id)

    return sorted(duplicates)


def top_k_heaviest(parcels, k):
    """Return IDs of the k heaviest parcels, heaviest first."""

    if k <= 0:
        return []

    sorted_parcels = sorted(
        parcels,
        key=lambda parcel: (-parcel[1], parcel[0])
    )

    return [parcel[0] for parcel in sorted_parcels[:k]]


def build_graph(rows):
    """Build an undirected weighted graph from road records."""

    graph = {}

    for town_a, town_b, km in rows:
        if town_a not in graph:
            graph[town_a] = {}

        if town_b not in graph:
            graph[town_b] = {}

        graph[town_a][town_b] = km
        graph[town_b][town_a] = km

    return graph


def shortest_route(graph, start, end):
    """Find the shortest route between two towns using Dijkstra's algorithm."""

    if start not in graph:
        raise ValueError(f"Unknown town: {start}")

    if end not in graph:
        raise ValueError(f"Unknown town: {end}")

    if start == end:
        return 0, [start]

    distances = {town: float("inf") for town in graph}
    distances[start] = 0

    previous = {}
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_town = heapq.heappop(priority_queue)

        if current_distance > distances[current_town]:
            continue

        if current_town == end:
            break

        for neighbour, km in graph[current_town].items():
            new_distance = current_distance + km

            if new_distance < distances[neighbour]:
                distances[neighbour] = new_distance
                previous[neighbour] = current_town

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbour)
                )

    if distances[end] == float("inf"):
        return None, []

    route = []
    town = end

    while town != start:
        route.append(town)
        town = previous[town]

    route.append(start)
    route.reverse()

    return distances[end], route

from algorithms import build_graph, shortest_route

roads = [
    ("Tiruchirappalli", "Dindigul", 100),
    ("Dindigul", "Madurai", 65),
    ("Tiruchirappalli", "Thanjavur", 58)
]

graph = build_graph(roads)

print(shortest_route(graph, "Tiruchirappalli", "Madurai"))