# Snake AI Battle

Two AI snakes race for apples on a 22 × 22 grid. Each apple earns one point and makes the snake grow. A snake loses if it hits a wall, itself, or its opponent. If both crash on the same turn, the match is a draw.

## Search algorithms

Before each move, both snakes plan a route to the apple around both snakes’ bodies. Each follows the first step of its route. If no route exists, the snake tries an open neighboring cell.

| Key | Algorithm | How it searches |
| --- | --- | --- |
| 1 | Breadth-first search (BFS) | Explores cells one step away, then two, and so on to find a shortest path. |
| 2 | A* | Adds the steps taken so far to the estimated steps remaining. |
| 3 | Depth-first search (DFS) | Follows one branch as far as possible before trying another. |
| 4 | Uniform-cost search (UCS) | Explores the lowest-cost path first. Each move costs one. |
| 5 | Greedy best-first search | Prioritizes cells estimated to be closest to the apple. |

A* and Greedy estimate distance by adding the horizontal and vertical steps to the apple (Manhattan distance).

The dashboard shows each snake’s score, planned path length, nodes explored, and search time. It also shows average nodes explored and time per search.

## Run the game

Run from the project directory with Python 3.

```sh
python3 -m pip install -r requirements.txt
python3 main.py
```

Press **1–5** to choose a different algorithm for each snake. **Space** pauses or resumes the match. **R** returns to algorithm selection.
