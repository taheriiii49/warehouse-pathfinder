import pygame
import math
from queue import PriorityQueue

WIDTH = 1200
HEIGHT = 800
GRID_SIZE = 800
ROWS = 40

pygame.init()
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Smart Factory AGV Pathfinding (A* Algorithm)")

BG_COLOR = (20, 24, 30)
GRID_BG = (28, 34, 43)
LINE_COLOR = (45, 55, 65)
WALL = (96, 125, 139)
AGV_START = (0, 230, 118)
TARGET = (255, 23, 68)
PATH = (255, 234, 0)
SEARCHING_OPEN = (0, 176, 255)
SEARCHING_CLOSED = (0, 96, 100)
TEXT_COLOR = (210, 220, 230)
BRAND_COLOR = (130, 145, 165)

UI_FONT = pygame.font.SysFont("Consolas", 15)
TITLE_FONT = pygame.font.SysFont("Consolas", 18, bold=True)


class Node:
    def __init__(self, row, col, width, total_rows):
        self.row = row
        self.col = col
        self.x = row * width
        self.y = col * width
        self.color = GRID_BG
        self.neighbors = []
        self.width = width
        self.total_rows = total_rows

    def get_pos(self):
        return self.row, self.col

    def is_closed(self): return self.color == SEARCHING_CLOSED
    def is_open(self): return self.color == SEARCHING_OPEN
    def is_wall(self): return self.color == WALL
    def is_start(self): return self.color == AGV_START
    def is_end(self): return self.color == TARGET

    def reset(self): self.color = GRID_BG
    def make_start(self): self.color = AGV_START
    def make_closed(self): self.color = SEARCHING_CLOSED
    def make_open(self): self.color = SEARCHING_OPEN
    def make_wall(self): self.color = WALL
    def make_end(self): self.color = TARGET
    def make_path(self): self.color = PATH

    def draw(self, win):
        pygame.draw.rect(win, self.color, (self.x, self.y, self.width, self.width))

    def update_neighbors(self, grid):
        self.neighbors = []
        if self.row < self.total_rows - 1 and not grid[self.row + 1][self.col].is_wall():
            self.neighbors.append(grid[self.row + 1][self.col])
        if self.row > 0 and not grid[self.row - 1][self.col].is_wall():
            self.neighbors.append(grid[self.row - 1][self.col])
        if self.col < self.total_rows - 1 and not grid[self.row][self.col + 1].is_wall():
            self.neighbors.append(grid[self.row][self.col + 1])
        if self.col > 0 and not grid[self.row][self.col - 1].is_wall():
            self.neighbors.append(grid[self.row][self.col - 1])


def heuristic(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return abs(x1 - x2) + abs(y1 - y2)


def reconstruct_path(came_from, current, draw):
    while current in came_from:
        current = came_from[current]
        if not current.is_start():
            current.make_path()
        draw()


def algorithm(draw, grid, start, end):
    count = 0
    open_set = PriorityQueue()
    open_set.put((0, count, start))
    came_from = {}
    
    g_score = {node: float("inf") for row in grid for node in row}
    g_score[start] = 0
    
    f_score = {node: float("inf") for row in grid for node in row}
    f_score[start] = heuristic(start.get_pos(), end.get_pos())
    
    open_set_hash = {start}

    while not open_set.empty():
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        current = open_set.get()[2]
        open_set_hash.remove(current)

        if current == end:
            reconstruct_path(came_from, end, draw)
            end.make_end()
            start.make_start()
            return True

        for neighbor in current.neighbors:
            temp_g_score = g_score[current] + 1

            if temp_g_score < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = temp_g_score
                f_score[neighbor] = temp_g_score + heuristic(neighbor.get_pos(), end.get_pos())
                
                if neighbor not in open_set_hash:
                    count += 1
                    open_set.put((f_score[neighbor], count, neighbor))
                    open_set_hash.add(neighbor)
                    neighbor.make_open()

        draw()

        if current != start:
            current.make_closed()

    return False


def make_grid(rows, width):
    grid = []
    gap = width // rows
    for i in range(rows):
        grid.append([])
        for j in range(rows):
            node = Node(i, j, gap, rows)
            grid[i].append(node)
    return grid


def draw_grid_lines(win, rows, width):
    gap = width // rows
    for i in range(rows):
        pygame.draw.line(win, LINE_COLOR, (0, i * gap), (width, i * gap))
        for j in range(rows):
            pygame.draw.line(win, LINE_COLOR, (j * gap, 0), (j * gap, width))


def draw(win, grid, rows, width):
    win.fill(BG_COLOR)
    
    for row in grid:
        for node in row:
            node.draw(win)
            
    draw_grid_lines(win, rows, width)
    
    panel_x = GRID_SIZE + 20
    texts = [
        ("AGV PATHFINDING SIMULATOR", TITLE_FONT, (255, 255, 255)),
        ("---------------------------", UI_FONT, TEXT_COLOR),
        ("ALGORITHM: A* (A-Star)", UI_FONT, SEARCHING_OPEN),
        ("", UI_FONT, TEXT_COLOR),
        ("CONTROLS:", TITLE_FONT, (255, 255, 255)),
        ("1. Left Click: Place objects", UI_FONT, TEXT_COLOR),
        ("   - First click:  AGV (Start)", UI_FONT, AGV_START),
        ("   - Second click: Target (End)", UI_FONT, TARGET),
        ("   - Next clicks:  Obstacles/Walls", UI_FONT, WALL),
        ("", UI_FONT, TEXT_COLOR),
        ("2. Right Click: Erase objects", UI_FONT, TEXT_COLOR),
        ("", UI_FONT, TEXT_COLOR),
        ("3. Press 'SPACE': Start Algorithm", UI_FONT, PATH),
        ("4. Press 'C': Clear Screen", UI_FONT, TEXT_COLOR),
        ("", UI_FONT, TEXT_COLOR),
        ("HOW IT WORKS:", TITLE_FONT, (255, 255, 255)),
        ("Calculates the shortest path using", UI_FONT, TEXT_COLOR),
        ("Manhattan Distance Heuristics.", UI_FONT, TEXT_COLOR),
        ("Safe, Offline & Memory-Based.", UI_FONT, TEXT_COLOR),
    ]

    for i, (text, font, color) in enumerate(texts):
        surface = font.render(text, True, color)
        win.blit(surface, (panel_x, 30 + i * 25))

    brand_surface = UI_FONT.render("Developed by Erfan | C++ & Python Logic", True, BRAND_COLOR)
    win.blit(brand_surface, (panel_x, HEIGHT - 40))

    pygame.display.update()


def get_clicked_pos(pos, rows, width):
    gap = width // rows
    y, x = pos
    if y > width:
        return -1, -1
    row = y // gap
    col = x // gap
    return row, col


def main():
    grid = make_grid(ROWS, GRID_SIZE)
    start = None
    end = None
    run = True

    while run:
        draw(WIN, grid, ROWS, GRID_SIZE)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if pygame.mouse.get_pressed()[0]:
                pos = pygame.mouse.get_pos()
                row, col = get_clicked_pos(pos, ROWS, GRID_SIZE)
                if row != -1 and col != -1:
                    node = grid[row][col]
                    if not start and node != end:
                        start = node
                        start.make_start()
                    elif not end and node != start:
                        end = node
                        end.make_end()
                    elif node != start and node != end:
                        node.make_wall()

            elif pygame.mouse.get_pressed()[2]:
                pos = pygame.mouse.get_pos()
                row, col = get_clicked_pos(pos, ROWS, GRID_SIZE)
                if row != -1 and col != -1:
                    node = grid[row][col]
                    node.reset()
                    if node == start: start = None
                    elif node == end: end = None

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and start and end:
                    for row in grid:
                        for node in row:
                            node.update_neighbors(grid)
                    algorithm(lambda: draw(WIN, grid, ROWS, GRID_SIZE), grid, start, end)

                if event.key == pygame.K_c:
                    start = None
                    end = None
                    grid = make_grid(ROWS, GRID_SIZE)

    pygame.quit()


if __name__ == "__main__":
    main()