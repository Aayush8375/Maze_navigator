
import pygame
import random
import time
import heapq
from collections import deque

pygame.init()


ROWS = 10
COLS = 10
CELL = 48

GRID_X = 20
GRID_Y = 90

WIDTH = 800
HEIGHT = 620

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Intelligent Maze Navigator")

font = pygame.font.SysFont("Arial", 18)
small_font = pygame.font.SysFont("Arial", 14)
title_font = pygame.font.SysFont("Arial", 25, bold=True)


WHITE = (255, 255, 255)
BLACK = (30, 30, 30)
GREEN = (0, 190, 70)
RED = (220, 50, 50)
BLUE = (30, 90, 210)
LIGHT_BLUE = (150, 210, 255)
GRAY = (180, 180, 180)
DARK = (35, 40, 50)
YELLOW = (255, 210, 70)


maze = [
    [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 0, 1, 1, 1, 1, 1, 0],
    [1, 0, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 0, 1, 1, 1, 1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    [1, 1, 1, 1, 1, 0, 1, 1, 1, 0],
    [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
    [0, 1, 1, 0, 1, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 0, 0, 0]
]

start = (0, 0)
goal = (9, 9)

# Movement directions
directions = [
    (0, 1),
    (1, 0),
    (0, -1),
    (-1, 0)
]


def valid(x, y):

    return (
        0 <= x < ROWS and
        0 <= y < COLS and
        maze[x][y] != 1
    )


def bfs():

    q = deque([(start, [start])])

    visited = {start}
    explored = []

    begin = time.perf_counter()

    while q:

        pos, path = q.popleft()

        explored.append(pos)

        x, y = pos

        if pos == goal:

            elapsed = time.perf_counter() - begin

            return path, explored, elapsed

        for dx, dy in directions:

            nx = x + dx
            ny = y + dy

            if valid(nx, ny) and (nx, ny) not in visited:

                visited.add((nx, ny))

                q.append((
                    (nx, ny),
                    path + [(nx, ny)]
                ))

    elapsed = time.perf_counter() - begin

    return [], explored, elapsed


def dfs():

    stack = [(start, [start])]

    visited = {start}
    explored = []

    begin = time.perf_counter()

    while stack:

        pos, path = stack.pop()

        explored.append(pos)

        x, y = pos

        if pos == goal:

            elapsed = time.perf_counter() - begin

            return path, explored, elapsed

        for dx, dy in directions:

            nx = x + dx
            ny = y + dy

            if valid(nx, ny) and (nx, ny) not in visited:

                visited.add((nx, ny))

                stack.append((
                    (nx, ny),
                    path + [(nx, ny)]
                ))

    elapsed = time.perf_counter() - begin

    return [], explored, elapsed



def heuristic(a, b):

    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar():

    counter = 0

    pq = [(0, counter, start)]

    parent = {}
    g_score = {start: 0}

    visited = set()
    explored = []

    begin = time.perf_counter()

    while pq:

        f, _, pos = heapq.heappop(pq)

        if pos in visited:
            continue

        visited.add(pos)
        explored.append(pos)

        if pos == goal:

            path = [goal]

            while path[-1] != start:
                path.append(parent[path[-1]])

            path.reverse()

            elapsed = time.perf_counter() - begin

            return path, explored, elapsed

        x, y = pos

        for dx, dy in directions:

            nx = x + dx
            ny = y + dy

            neighbor = (nx, ny)

            if valid(nx, ny) and neighbor not in visited:

                new_g = g_score[pos] + 1

                if new_g < g_score.get(neighbor, float('inf')):

                    g_score[neighbor] = new_g

                    parent[neighbor] = pos

                    h = heuristic(neighbor, goal)

                    f = new_g + h

                    counter += 1

                    heapq.heappush(
                        pq,
                        (f, counter, neighbor)
                    )

    elapsed = time.perf_counter() - begin

    return [], explored, elapsed


explored = []
path = []
stats = {}
status = "Select an algorithm"


def draw_maze():

    screen.fill(WHITE)

    explored_set = set(explored)
    path_set = set(path)

    for i in range(ROWS):

        for j in range(COLS):

            pos = (i, j)

            rect = pygame.Rect(
                GRID_X + j * CELL,
                GRID_Y + i * CELL,
                CELL,
                CELL
            )

            if maze[i][j] == 1:
                color = BLACK

            elif pos == start:
                color = GREEN

            elif pos == goal:
                color = RED

            elif pos in path_set:
                color = BLUE

            elif pos in explored_set:
                color = LIGHT_BLUE

            else:
                color = WHITE

            pygame.draw.rect(screen, color, rect)

            pygame.draw.rect(screen, GRAY, rect, 1)

    # Header

    title = title_font.render(
        "2D Maze Navigator",
        True,
        DARK
    )

    screen.blit(title, (20, 20))

    # Side panel

    panel = pygame.Rect(510, 75, 275, 510)

    pygame.draw.rect(screen, DARK, panel, border_radius=10)

    def write(text, x, y, color=WHITE):

        image = font.render(text, True, color)
        screen.blit(image, (x, y))

    write("ALGORITHMS", 530, 95, YELLOW)

    write("1 - BFS", 530, 130)
    write("2 - DFS", 530, 160)
    write("3 - A*", 530, 190)

    write("C - Compare All", 530, 230, YELLOW)

    write("MAZE EDITOR", 530, 280, YELLOW)

    write("Left click: Draw wall", 530, 315)
    write("Right click: Set start", 530, 340)
    write("Shift + Right: Set goal", 530, 365)
    write("R - Random maze", 530, 390)
    write("X - Clear search", 530, 415)

    write("RESULT", 530, 455, YELLOW)

    write(status[:32], 530, 485)

    if stats:

        write(
            "Path: " + str(stats.get("path", 0)),
            530, 510
        )

        write(
            "Explored: " + str(stats.get("explored", 0)),
            530, 535
        )

        write(
            "Time: " + str(round(stats.get("time", 0) * 1000, 3)) + " ms",
            530, 560
        )

    # Legend

    pygame.draw.rect(screen, GREEN, (20, 580, 15, 15))
    write("Start", 40, 577, DARK)

    pygame.draw.rect(screen, RED, (110, 580, 15, 15))
    write("Goal", 130, 577, DARK)

    pygame.draw.rect(screen, LIGHT_BLUE, (200, 580, 15, 15))
    write("Explored", 220, 577, DARK)

    pygame.draw.rect(screen, BLUE, (320, 580, 15, 15))
    write("Path", 340, 577, DARK)

    pygame.display.update()


def animate_search(new_path, new_explored):

    global explored, path

    explored = []
    path = []

    # Show explored nodes one by one

    for node in new_explored:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

        explored.append(node)

        draw_maze()

        pygame.time.delay(35)

    for node in new_path:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

        path.append(node)

        draw_maze()

        pygame.time.delay(100)


def run_algorithm(name):

    global path, explored, stats, status

    if name == "BFS":
        new_path, new_explored, elapsed = bfs()

    elif name == "DFS":
        new_path, new_explored, elapsed = dfs()

    else:
        new_path, new_explored, elapsed = astar()

    path = []
    explored = []

    stats = {
        "path": len(new_path) - 1 if new_path else 0,
        "explored": len(new_explored),
        "time": elapsed
    }

    if new_path:
        status = name + " Path Found"
    else:
        status = name + " No Path"

    animate_search(new_path, new_explored)


def compare_algorithms():

    global stats, status

    algorithms = [
        ("BFS", bfs),
        ("DFS", dfs),
        ("A*", astar)
    ]

    results = {}

    for name, algorithm in algorithms:

        p, e, t = algorithm()

        results[name] = {
            "path": len(p) - 1 if p else 0,
            "explored": len(e),
            "time": t,
            "found": bool(p)
        }

    stats = {}

    print("\n------ ALGORITHM COMPARISON ------")

    for name, result in results.items():

        print("\n", name)

        print("Path length:", result["path"])
        print("Explored nodes:", result["explored"])
        print("Time:", round(result["time"] * 1000, 3), "ms")
        print("Solution found:", result["found"])

    print("\nComparison completed!")

    status = "Comparison in terminal"

    # Animate A* result after comparison

    run_algorithm("A*")


def random_maze():

    global maze, path, explored, stats, status

    maze = []

    for i in range(ROWS):

        row = []

        for j in range(COLS):

            if random.random() < 0.25:
                row.append(1)
            else:
                row.append(0)

        maze.append(row)

    maze[start[0]][start[1]] = 0
    maze[goal[0]][goal[1]] = 0

    path = []
    explored = []
    stats = {}

    status = "Random maze generated"


def clear_search():

    global path, explored, stats, status

    path = []
    explored = []
    stats = {}

    status = "Search cleared"


running = True

draw_maze()

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        # Keyboard controls

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_1:
                run_algorithm("BFS")

            elif event.key == pygame.K_2:
                run_algorithm("DFS")

            elif event.key == pygame.K_3:
                run_algorithm("A*")

            elif event.key == pygame.K_c:
                compare_algorithms()

            elif event.key == pygame.K_r:
                random_maze()

            elif event.key == pygame.K_x:
                clear_search()

            elif event.key == pygame.K_ESCAPE:
                running = False

        # Mouse controls

        elif event.type == pygame.MOUSEBUTTONDOWN:

            mx, my = event.pos

            col = (mx - GRID_X) // CELL
            row = (my - GRID_Y) // CELL

            if (
                0 <= row < ROWS and
                0 <= col < COLS
            ):

                pos = (row, col)

                if event.button == 1:

                    if pos != start and pos != goal:

                        maze[row][col] = 1 - maze[row][col]

                        clear_search()

                elif event.button == 3:

                    if pygame.key.get_mods() & pygame.KMOD_SHIFT:

                        if maze[row][col] != 1 and pos != start:

                            goal = pos
                            clear_search()

                    else:

                        if maze[row][col] != 1 and pos != goal:

                            start = pos
                            clear_search()

    draw_maze()

pygame.quit()
