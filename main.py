import heapq
import random
import tkinter as tk
from collections import deque

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)          # 0 = الفراغ
MOVES = [("Up", -1, 0), ("Down", 1, 0), ("Left", 0, -1), ("Right", 0, 1)]


# ---------- الدوال المشتركة ----------
def get_neighbors(state):
    """ترجع الـ children: (اسم الحركة، الحالة الجديدة)"""
    blank = state.index(0)
    row, col = divmod(blank, 3)
    result = []
    for name, dr, dc in MOVES:
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            board = list(state)
            t = r * 3 + c
            board[blank], board[t] = board[t], board[blank]
            result.append((name, tuple(board)))
    return result


def get_path(parent, state):
    """ترجع الباث من البداية للجول: [(move, state), ...]"""
    path = []
    while state is not None:
        previous, move = parent[state]
        path.append((move, state))
        state = previous
    return path[::-1]


def manhattan(state):
    total = 0
    for i, tile in enumerate(state):
        if tile:
            g = tile - 1
            total += abs(i // 3 - g // 3) + abs(i % 3 - g % 3)
    return total


def is_solvable(state):
    tiles = [t for t in state if t]
    inv = sum(a > b for i, a in enumerate(tiles) for b in tiles[i + 1:])
    return inv % 2 == 0


# ---------- الخوارزميات: كل واحدة ترجع (path, explored) ----------
def bfs(start):
    queue = deque([start])
    parent = {start: (None, "Start")}
    explored = 0
    while queue:
        state = queue.popleft()
        explored += 1
        if state == GOAL:
            return get_path(parent, state), explored
        for move, child in get_neighbors(state):
            if child not in parent:
                parent[child] = (state, move)
                queue.append(child)
    return None, explored


def dfs(start):
    stack = [(start, None, "Start")]
    parent = {}                              # هي نفسها الـ visited
    while stack:
        state, previous, move = stack.pop()
        if state in parent:
            continue
        parent[state] = (previous, move)
        if state == GOAL:
            return get_path(parent, state), len(parent)
        for m, child in reversed(get_neighbors(state)):
            if child not in parent:
                stack.append((child, state, m))
    return None, len(parent)


def best_first(start, priority):
    """أساس UCS و Greedy و A*، الفرق بينهم في الـ priority بس"""
    queue = [(priority(0, start), start)]
    parent = {start: (None, "Start")}
    cost = {start: 0}
    visited = set()
    while queue:
        _, state = heapq.heappop(queue)
        if state in visited:
            continue
        visited.add(state)
        if state == GOAL:
            return get_path(parent, state), len(visited)
        for move, child in get_neighbors(state):
            g = cost[state] + 1
            if child not in visited and (child not in cost or g < cost[child]):
                cost[child] = g
                parent[child] = (state, move)
                heapq.heappush(queue, (priority(g, child), child))
    return None, len(visited)


ALGORITHMS = {
    "BFS": bfs,
    "DFS": dfs,
    "UCS": lambda s: best_first(s, lambda g, n: g),
    "Greedy": lambda s: best_first(s, lambda g, n: manhattan(n)),
    "A*": lambda s: best_first(s, lambda g, n: g + manhattan(n)),
}


def describe(path, i):
    """وصف الخطوة: أنهي رقم اتحرك وفي أنهي اتجاه"""
    if i == 0:
        return "Start"
    tile = path[i][1][path[i - 1][1].index(0)]
    opposite = {"Up": "down", "Down": "up", "Left": "right", "Right": "left"}
    return f"Move {tile} {opposite[path[i][0]]}"


# ---------- الواجهة ----------
BG, CARD, INK, MUTED = "#1d2340", "#2b3358", "#f4f5fb", "#a9b0d0"
TILE, ACCENT = "#ffc857", "#3ddc97"
FONT = "Segoe UI"


def draw_board(canvas, state, size):
    canvas.delete("all")
    solved = state == GOAL
    for i, tile in enumerate(state):
        x, y = (i % 3) * size, (i // 3) * size
        gap = max(2, size // 20)
        canvas.create_rectangle(x + gap, y + gap, x + size - gap, y + size - gap, width=0,
                                fill=(ACCENT if solved else TILE) if tile else CARD)
        if tile:
            canvas.create_text(x + size / 2, y + size / 2, text=tile, fill=BG,
                               font=(FONT, size // 3, "bold"))


def button(parent, text, command, color=CARD, ink=INK, width=10):
    return tk.Button(parent, text=text, command=command, width=width, bg=color, fg=ink,
                     activebackground=MUTED, activeforeground=BG, relief="flat", bd=0,
                     font=(FONT, 11, "bold"), pady=6, cursor="hand2")


class App:
    def __init__(self, root):
        self.root = root
        root.title("8-Puzzle")
        root.configure(bg=BG, padx=28, pady=16)
        self.path, self.step, self.job = [], 0, None

        tk.Label(root, text="8-Puzzle", bg=BG, fg=INK, font=(FONT, 22, "bold")).pack()

        choices = tk.Frame(root, bg=BG)
        choices.pack(pady=8)
        self.algo = tk.StringVar(value="A*")
        for name in ALGORITHMS:
            tk.Radiobutton(choices, text=name, value=name, variable=self.algo,
                           indicatoron=False, width=7, pady=4, relief="flat", bd=0,
                           bg=CARD, fg=INK, selectcolor="#5a67b0", font=(FONT, 10),
                           activebackground=MUTED, cursor="hand2").pack(side="left", padx=2)

        self.status = tk.Label(root, bg=BG, fg=MUTED, font=(FONT, 12))
        self.status.pack(pady=4)

        self.board = tk.Canvas(root, width=300, height=300, bg=BG,
                               highlightthickness=0, cursor="hand2")
        self.board.pack()
        self.board.bind("<Button-1>", self.click)

        actions = tk.Frame(root, bg=BG)
        actions.pack(pady=10)
        button(actions, "Shuffle", self.shuffle).pack(side="left", padx=5)
        button(actions, "Solve", self.solve, ACCENT, BG, 14).pack(side="left", padx=5)

        nav = tk.Frame(root, bg=BG)
        nav.pack()
        for text, cmd in [("Back", lambda: self.go(-1)), ("Play / Pause", self.play),
                          ("Next", lambda: self.go(1))]:
            button(nav, text, cmd, width=11).pack(side="left", padx=3)

        self.listbox = tk.Listbox(root, height=4, bg=CARD, fg=INK, bd=0, highlightthickness=0,
                                  selectbackground=ACCENT, selectforeground=BG,
                                  justify="center", font=(FONT, 10), exportselection=False)
        self.listbox.pack(fill="x", pady=10)
        self.listbox.bind("<<ListboxSelect>>", self.select)

        self.toggle = button(root, "Show children", self.toggle_children, width=16)
        self.toggle.pack()
        self.children = tk.Frame(root, bg=BG)
        self.showing = False

        self.set_path([("Start", GOAL)])
        self.shuffle()

    def reset(self, state, message):
        self.set_path([("Start", state)])
        self.status.config(text=message)

    def shuffle(self):
        state = GOAL
        while state == GOAL:
            for _ in range(20):
                state = random.choice(get_neighbors(state))[1]
        self.reset(state, "Click a tile next to the gap, or press Solve")

    def click(self, event):
        row, col = event.y // 100, event.x // 100
        if not (0 <= row < 3 and 0 <= col < 3):
            return
        state = self.path[self.step][1]
        blank = state.index(0)
        if abs(row - blank // 3) + abs(col - blank % 3) != 1:
            return
        board = list(state)
        t = row * 3 + col
        board[blank], board[t] = board[t], board[blank]
        state = tuple(board)
        self.reset(state, "You solved it!" if state == GOAL else "Keep going")

    def solve(self):
        start = self.path[self.step][1]
        if start == GOAL:
            self.status.config(text="Already solved. Press Shuffle.")
            return
        self.stop()
        self.status.config(text="Solving...")
        self.root.update()
        path, explored = ALGORITHMS[self.algo.get()](start)
        self.summary = f"{self.algo.get()} explored {explored} states"
        self.set_path(path)
        self.play()

    def set_path(self, path):
        self.stop()
        self.path = path
        self.listbox.delete(0, "end")
        self.listbox.insert("end", *[f"{i}. {describe(path, i)}" for i in range(len(path))])
        self.show(0)

    def show(self, step):
        self.step = step
        draw_board(self.board, self.path[step][1], 100)
        self.listbox.selection_clear(0, "end")
        self.listbox.selection_set(step)
        self.listbox.see(step)
        total = len(self.path) - 1
        if total:
            self.status.config(text=f"Step {step} of {total}  |  {self.summary}")
        if self.showing:
            self.draw_children()

    def toggle_children(self):
        self.showing = not self.showing
        self.toggle.config(text="Hide children" if self.showing else "Show children")
        if self.showing:
            self.children.pack(pady=8)
            self.draw_children()
        else:
            self.children.pack_forget()

    def draw_children(self):
        for widget in self.children.winfo_children():
            widget.destroy()
        following = self.path[self.step + 1][1] if self.step + 1 < len(self.path) else None
        for _, child in get_neighbors(self.path[self.step][1]):
            canvas = tk.Canvas(self.children, width=75, height=75, bg=BG, highlightthickness=2,
                               highlightbackground=ACCENT if child == following else BG)
            canvas.pack(side="left", padx=4)
            draw_board(canvas, child, 25)

    def select(self, _event):
        if self.listbox.curselection():
            self.stop()
            self.show(self.listbox.curselection()[0])

    def go(self, delta):
        self.stop()
        self.show(max(0, min(len(self.path) - 1, self.step + delta)))

    def stop(self):
        if self.job:
            self.root.after_cancel(self.job)
            self.job = None

    def play(self):
        if self.job:
            self.stop()
        else:
            self.tick()

    def tick(self):
        if self.step + 1 < len(self.path):
            self.show(self.step + 1)
            self.job = self.root.after(700, self.tick)
        else:
            self.job = None


if __name__ == "__main__":
    window = tk.Tk()
    App(window)
    window.mainloop()
