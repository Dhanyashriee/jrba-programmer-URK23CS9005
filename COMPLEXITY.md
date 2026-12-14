
# Algorithm Time and Space Complexity

| Function | Time | Extra space | Reason |
|---|---:|---:|---|
| `binary_search` | O(log n) | O(1) | Each comparison halves the remaining search range; the iterative implementation uses a fixed number of variables. |
| `merge_sort` | O(n log n) | O(n) | The input is recursively divided and merged; temporary lists hold the merge results. |
| `find_duplicates` | O(n + d log d) | O(n + d) | A pass uses sets to find unique duplicates, then sorts the `d` duplicate IDs. |
| `top_k_heaviest` | O(n log n) | O(n) | The implementation sorts all parcels by descending weight and then ID, creating a sorted list. |
| `shortest_route` | O((V + E) log V) | O(V + E) | Dijkstra's algorithm uses a heap and distance/predecessor maps. The input graph is excluded from extra space. |

Here, `n` is the input size, `d` is the number of unique duplicate IDs, `V` is
the number of towns, and `E` is the number of roads.
