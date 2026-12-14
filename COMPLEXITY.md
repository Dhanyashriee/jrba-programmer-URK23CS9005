
# Algorithm Time and Space Complexity

## 1. Binary Search

- Time Complexity: O(log n)
- Space Complexity: O(1)
- Reason: The search range is divided into half during every iteration. Only a fixed number of variables are used.

## 2. Merge Sort

- Time Complexity: O(n log n)
- Space Complexity: O(n)
- Reason: The list is divided into smaller halves and merged at each level. Additional lists are used during merging.

## 3. Find Duplicates

- Time Complexity: O(n + d log d)
- Space Complexity: O(n + d)
- Reason: A set is used to identify duplicates in one traversal. The unique duplicates are then sorted alphabetically. Here, d represents the number of unique duplicate IDs.

## 4. Top K Heaviest

- Time Complexity: O(n log n)
- Space Complexity: O(n)
- Reason: The parcels are sorted by weight and parcel ID. A new sorted list is created.

## 5. Shortest Route (Dijkstra's Algorithm)

- Time Complexity: O((V + E) log V)
- Space Complexity: O(V)
- Reason: A priority queue is used to select the nearest unvisited town. Distance and previous-town dictionaries store route information.

Here, V represents the number of towns and E represents the number of roads. Space complexity excludes the input graph.
