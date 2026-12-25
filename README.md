# 8-Puzzle Solver

A Python-based GUI application that solves the classic 8-Puzzle problem using different Artificial Intelligence search algorithms. The application allows users to interact with the puzzle, explore possible states, and visualize the solution step by step.

## Features

- Interactive graphical user interface using Tkinter.
- Random puzzle generation.
- Manual tile movement.
- Five search algorithms.
- Step-by-step solution visualization.
- Play, pause, next, and previous controls.
- Visualization of neighboring states.
- Display of the number of explored states.
- Manhattan Distance heuristic.

## Implemented Algorithms

| Algorithm                  | Evaluation Function |
| -------------------------- | ------------------- |
| Breadth-First Search (BFS) | FIFO Queue          |
| Depth-First Search (DFS)   | LIFO Stack          |
| Uniform Cost Search (UCS)  | f(n) = g(n)         |
| Greedy Best-First Search   | f(n) = h(n)         |
| A\* Search                 | f(n) = g(n) + h(n)  |

Where:

- **g(n):** Cost from the initial state to the current state.
- **h(n):** Estimated cost to reach the goal using Manhattan Distance.
- **f(n):** Evaluation function used to prioritize states.

## Goal State

The application represents the puzzle using a tuple, where `0` represents the empty tile.

```text
1  2  3
4  5  6
7  8  0
```

## Technologies Used

- Python 3
- Tkinter
- heapq
- collections.deque
- random

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/manoemam555/8-puzzle-solver.git
```

2. Navigate to the project directory:

```bash
cd puzzle-solver
```

3. Run the application:

```bash
python app.py
```

No external Python packages are required. Tkinter must be available in your Python installation.

## How to Use

1. Click **Shuffle** to generate a random puzzle.
2. Select a search algorithm.
3. Click **Solve** to find a solution.
4. Use **Next** and **Back** to navigate between solution steps.
5. Use **Play / Pause** to control the animation.
6. Click **Show children** to visualize possible neighboring states.

## Algorithm Comparison

The application supports comparing algorithms based on:

- Number of explored states.
- Number of moves in the solution.

For a fair comparison, all algorithms should use the same initial puzzle state.

## Author

Abdelrahman Emam

Faculty of Artificial Intelligence
