# Exercise L10.E1 - Maze Navigation using a 2D Wall Matrix and a Stack
# Enters at (2, 0) and exits at (11, 13), traversing in North, East, South, West order.

NORTH, EAST, SOUTH, WEST = 1, 2, 4, 8

DIRECTIONS = [
    ("North", NORTH, -1, 0),
    ("East", EAST, 0, 1),
    ("South", SOUTH, 1, 0),
    ("West", WEST, 0, -1),
]

ROWS = 14
COLS = 14
START = (2, 0)
EXIT = (11, 13)

# Internal walls of the 14x14 maze from Figure 1:
# HORIZONTAL_WALLS[r] lists columns c with a wall between (r, c) and (r + 1, c).
HORIZONTAL_WALLS = {
    0: {1, 3, 5, 7, 9, 10, 12},
    1: {1, 2, 3, 5, 6, 9, 10, 11, 12},
    2: {2, 4, 6, 8, 9, 10},
    3: {4, 5, 6, 7, 8, 10, 11},
    4: {5, 6, 9, 11, 12},
    5: {2, 6, 13},
    6: {0, 7, 8},
    7: {9},
    8: {1, 3, 5, 6, 7, 8, 12},
    9: {1, 2, 3, 4, 5, 7, 8, 9},
    10: {0, 3, 4, 9, 10},
    11: {6, 8, 9, 12, 13},
    12: {1, 2, 4, 6, 7, 9, 10, 11, 12},
}

# VERTICAL_WALLS[r] lists columns c with a wall between (r, c) and (r, c + 1).
VERTICAL_WALLS = {
    0: {3, 6, 10},
    1: {0, 3, 4, 8, 12},
    2: {2, 4, 6, 7, 11},
    3: {0, 1, 2, 3, 5, 8, 11, 12},
    4: {0, 1, 2, 3, 7, 9, 12},
    5: {0, 1, 2, 3, 4, 5, 7, 8, 10, 12},
    6: {0, 2, 3, 4, 5, 6, 8, 9, 10, 12},
    7: {0, 1, 2, 3, 4, 5, 7, 8, 9, 11, 12},
    8: {0, 1, 3, 4, 6, 8, 9, 10},
    9: {0, 3, 6, 9, 10, 11, 12},
    10: {0, 1, 5, 7, 10, 11, 12},
    11: {1, 2, 4, 6, 7, 10, 11},
    12: {0, 2, 3, 6, 7, 10, 12},
    13: {4},
}


def build_maze_matrix():
    """Build a 14x14 matrix where each cell holds a bitmask of open directions (N/E/S/W)."""
    matrix = [[0] * COLS for _ in range(ROWS)]
    for r in range(ROWS):
        for c in range(COLS):
            mask = 0
            if r > 0 and c not in HORIZONTAL_WALLS.get(r - 1, set()):
                mask |= NORTH
            if c < COLS - 1 and c not in VERTICAL_WALLS.get(r, set()):
                mask |= EAST
            if r < ROWS - 1 and c not in HORIZONTAL_WALLS.get(r, set()):
                mask |= SOUTH
            if c > 0 and (c - 1) not in VERTICAL_WALLS.get(r, set()):
                mask |= WEST
            matrix[r][c] = mask
    return matrix


def solve_maze(maze, start=START, exit_cell=EXIT):
    """Traverse the maze using depth-first search with an explicit stack."""
    visited = [[False] * COLS for _ in range(ROWS)]
    stack = [start]
    visited[start[0]][start[1]] = True

    trace = [f"Start at ( {start[0]} , {start[1]} )"]
    moves_since_turn = []

    while stack:
        r, c = stack[-1]
        if (r, c) == exit_cell:
            prefix = (" ".join(moves_since_turn) + " ") if moves_since_turn else ""
            trace.append(f"{prefix}Leaving at ( {r} , {c} )")
            break

        moved = False
        for dir_name, bit, dr, dc in DIRECTIONS:
            if maze[r][c] & bit:
                nr, nc = r + dr, c + dc
                if not visited[nr][nc]:
                    visited[nr][nc] = True
                    stack.append((nr, nc))
                    moves_since_turn.append(dir_name)
                    moved = True
                    break

        if not moved:
            prefix = (" ".join(moves_since_turn) + " ") if moves_since_turn else ""
            trace.append(f"{prefix}Stuck at ( {r} , {c} )")
            moves_since_turn = []
            stack.pop()
            if stack:
                br, bc = stack[-1]
                trace.append(f"Back to ( {br} , {bc} )")

    return trace


def main():
    maze = build_maze_matrix()
    for line in solve_maze(maze):
        print(line)


if __name__ == "__main__":
    main()
