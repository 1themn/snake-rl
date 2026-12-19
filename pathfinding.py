from collections import deque
import heapq

def get_neighbors(position, blocked, grid_size=20):
    x, y = position

    directions = [
        (0, -1),  # Up
        (0, 1),   # Down
        (-1, 0),  # Left
        (1, 0)    # Right
    ]

    neighbors = []

    for dx, dy in directions:
        nx, ny = x + dx, y + dy

        if (
            0 <= nx < grid_size
            and 0 <= ny < grid_size
            and (nx, ny) not in blocked
        ):
            neighbors.append((nx, ny))

    return neighbors


def build_path(came_from, current, start):
    path = []
    while current != start:
        path.append(current)
        current = came_from[current]
    path.reverse()
    return path


def bfs(start, goal, blocked, grid_size=20):
    return queue_search(start, goal, blocked, grid_size, depth_first=False)


def dfs(start, goal, blocked, grid_size=20):
    return queue_search(start, goal, blocked, grid_size, depth_first=True)


def queue_search(start, goal, blocked, grid_size, depth_first):
    queue = deque([start])
    visited = {start}
    came_from = {}
    nodes_explored = 0

    while queue:
        current = queue.pop() if depth_first else queue.popleft()
        nodes_explored += 1

        if current == goal:
            return build_path(came_from, current, start), nodes_explored

        for neighbor in get_neighbors(current, blocked, grid_size):
            if neighbor not in visited:
                # Mark it when queued so another branch cannot queue it again.
                visited.add(neighbor)
                came_from[neighbor] = current
                queue.append(neighbor)

    return [], nodes_explored


def astar(start, goal, blocked, grid_size=20):
    return priority_search(start, goal, blocked, grid_size, lambda cost, distance: cost + distance)


def ucs(start, goal, blocked, grid_size=20):
    return priority_search(start, goal, blocked, grid_size, lambda cost, distance: cost)


def greedy(start, goal, blocked, grid_size=20):
    return priority_search(start, goal, blocked, grid_size, lambda cost, distance: distance)


def priority_search(start, goal, blocked, grid_size, priority):
    def heuristic(position):
        # Manhattan distance is the fewest steps possible on this grid without obstacles.
        return abs(position[0] - goal[0]) + abs(position[1] - goal[1])

    open_set = [(0, start)]
    came_from = {}
    g_score = {start: 0}
    visited = set()
    nodes_explored = 0

    while open_set:
        _, current = heapq.heappop(open_set)

        # A better route can add another heap entry for the same cell.
        if current in visited:
            continue
        nodes_explored += 1

        if current == goal:
            return build_path(came_from, current, start), nodes_explored

        visited.add(current)

        for neighbor in get_neighbors(current, blocked, grid_size):
            new_g = g_score[current] + 1

            if new_g < g_score.get(neighbor, float("inf")):
                came_from[neighbor] = current
                g_score[neighbor] = new_g

                f_score = priority(new_g, heuristic(neighbor))
                heapq.heappush(open_set, (f_score, neighbor))

    return [], nodes_explored
