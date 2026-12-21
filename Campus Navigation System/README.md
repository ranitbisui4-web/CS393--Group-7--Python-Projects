# Campus Navigation System

A multi-algorithm weighted graph routing console application built in pure standard-library Python. It models campus locations and two-way roads as a bidirectional graph, finds optimal and alternative routes, supports wheelchair-accessible filtering and mandatory stops, and automatically recalculates routes when roads are blocked or reopened.

- **Source Code:** [campas_navigation_system.py](./campas_navigation_system.py) (646 lines, standard library only: `heapq`, `collections.deque`)
- **Project Report:** [Campus_Navigation_Report.pdf](./Campus_Navigation_Report.pdf) (Sections 1–11)
- **Course:** Python Lab (CS 393) — Group 7, Dr. B. C. Roy Engineering College, Durgapur

## Default Campus Road Network (`SAMPLE_ROADS`)

All roads are bidirectional and store `(distance_meters, time_minutes, wheelchair_accessible)`.

| From | To | Distance | Time | Wheelchair Accessible |
| :--- | :--- | :---: | :---: | :---: |
| Main Gate | CSE | 120 m | 2 min | Yes |
| Main Gate | Library | 180 m | 3 min | Yes |
| CSE | Library | 70 m | 1 min | No |
| CSE | Canteen | 100 m | 2 min | Yes |
| Library | Auditorium | 80 m | 2 min | Yes |
| Canteen | Auditorium | 50 m | 1 min | Yes |

## Algorithms & Data Structures

- **Adjacency Graph (`campus`):** Nested dictionary mapping each location to connected neighbors and edge attributes `(distance, time, accessible)`.
- **Road Closure Tracking (`blocked`):** Set of immutable `frozenset((a, b))` pairs so blocking or unblocking a road applies symmetrically in both directions.
- **Dijkstra's Algorithm (`dijkstra`):** Uses a min-priority queue (`heapq`) to find the shortest-distance valid route.
- **Breadth-First Search (`bfs`):** Uses a FIFO queue (`collections.deque`) to find the alternative route with the fewest intermediate locations.
- **Backup Route Finder (`backup_route`):** When the BFS route matches the shortest route, temporarily blocks each edge on the shortest path and re-runs Dijkstra to surface the next best alternative.
- **Mandatory Stops (`make_route`):** Chains route segments across `[start] + stops + [end]` without duplicating connecting nodes (`part[1:]`).

## Features

1. **Show Campus** — Prints all roads in an aligned table with distance, time, wheelchair flag, and `OPEN` / `BLOCKED` status.
2. **Add New Road** — Validates and inserts a new bidirectional road between two locations.
3. **Find Route** — Accepts start, destination, optional comma-separated mandatory stops, and wheelchair-only preference; displays the shortest route and an alternative route.
4. **Block Road** — Marks an existing road as `BLOCKED` and automatically recalculates the last saved route (`last_query`).
5. **Unblock Road** — Reopens a blocked road and automatically recalculates the last saved route (`last_query`).
6. **Exit** — Cleanly terminates the interactive menu loop.

Includes defensive input validation for case-insensitive location matching, duplicate stop rejection, positive-integer distances/times, and `y/n` confirmations.

## How to Run

Requires **Python 3** (uses only the Python standard library).

```bash
python campas_navigation_system.py
```

## Verification Test Cases

| Test | Input / Condition | Expected Output | Status |
| :---: | :--- | :--- | :---: |
| 1 | Choice 1: Show Campus | Displays all 6 roads with distances, times, wheelchair flags, and `OPEN` status | Pass |
| 2 | Choice 3: `Main Gate` → `Auditorium` (no stops, wheelchair: `n`) | Shortest: `Main Gate → Library → Auditorium` (260 m, 5 min); Alt: `Main Gate → CSE → Canteen → Auditorium` (270 m, 5 min) | Pass |
| 3 | Choice 4: Block `Library`–`Auditorium` after Test 2 | Marks road `BLOCKED` and auto-reroutes to `Main Gate → CSE → Canteen → Auditorium` (270 m) | Pass |
| 4 | Choice 3: `CSE` → `Library` (wheelchair: `y`) | Skips non-accessible `CSE`–`Library` road and returns an accessible route | Pass |

## Limitations & Future Scope

- **Limitations:** Custom roads and blocked-road states are stored in memory only and reset to `SAMPLE_ROADS` when the program exits.
- **Future Scope:**
  - Persist custom roads and blocked states in a JSON file.
  - Add a graphical campus map interface (e.g., Tkinter or web frontend) to visually highlight shortest and accessible routes.
