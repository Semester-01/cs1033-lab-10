# Lab 10 - Problem Solving (Maze Navigation)

CS1033 Programming Fundamentals  
Department of Computer Science and Engineering, University of Moratuwa

## Overview

Navigates the $14 \times 14$ maze in Figure 1 from entrance `(2, 0)` to exit `(11, 13)` using a 2D wall matrix and an explicit stack (`src/maze_solver.py`).

## Repository Layout

```text
.
├── src/
│   └── maze_solver.py
└── README.md
```

## Approach

- **Matrix representation:** Each cell `(r, c)` stores a 4-bit open-passage mask (`NORTH = 1`, `EAST = 2`, `SOUTH = 4`, `WEST = 8`) constructed from the horizontal and vertical walls of Figure 1, paired with a `14 x 14` boolean `visited` matrix.
- **Stack-based DFS:** Starting at `(2, 0)`, the solver always explores the first unvisited open neighbor in strict **North -> East -> South -> West** order, pushing each visited cell onto `stack`.
- **Backtracking:** Whenever no unvisited open neighbor remains, it prints the moves accumulated since the last backtrack followed by `Stuck at ( r , c )`, pops the dead-end cell, and prints `Back to ( r , c )` for the new top of the stack until `(11, 13)` is reached (`Leaving at ( 11 , 13 )`).

## Algorithm Flowchart

```mermaid
flowchart TD
    A([Start]) --> B["Build 14x14 open-passage maze matrix<br/>Initialize visited matrix and stack = [(2, 0)]"]
    B --> C[/Print: Start at ( 2 , 0 )/]
    C --> D{stack non-empty?}
    D -- No --> Z([Stop])
    D -- Yes --> E["(r, c) = top of stack"]
    E --> F{"(r, c) == (11, 13)?"}
    F -- Yes --> G[/Print accumulated moves + Leaving at ( 11 , 13 )/]
    G --> Z
    F -- No --> H["Check open neighbors in order:<br/>North, East, South, West"]
    H --> I{Found unvisited open neighbor?}
    I -- Yes --> J["Mark neighbor visited<br/>Push neighbor onto stack<br/>Append direction to moves"]
    J --> D
    I -- No --> K[/Print moves + Stuck at ( r , c )/]
    K --> L["Clear moves; pop stack"]
    L --> M{stack non-empty?}
    M -- Yes --> N[/Print: Back to ( top_r , top_c )/]
    N --> D
    M -- No --> D
```

## Running

```bash
python src/maze_solver.py
```

The program reproduces all 86 lines of the expected traversal output in the lab manual, ending with:

```text
Back to ( 8 , 13 )
South South South Leaving at ( 11 , 13 )
```
