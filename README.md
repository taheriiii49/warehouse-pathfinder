<img width="1202" height="832" alt="warehouse_pathfinder_python" src="https://github.com/user-attachments/assets/40be00d1-f90b-4eda-82cd-8cce06b04fdf" />
# 🏭 Smart Factory AGV Pathfinding Visualizer

## 🌐 Overview
This project is an interactive, offline simulation that demonstrates the **A* (A-Star) search algorithm** applied to Automated Guided Vehicles (AGVs) in a factory or warehouse environment. It visually simulates how an autonomous system calculates the most optimal, collision-free path using graph theory, discrete mathematics, and heuristic optimization.

## 🛠️ Technical Highlights & Architecture Decisions

As a student with a solid foundation in computer networks and **C++**, I developed this project to bridge theoretical data structures with practical, visual application. Here are the core engineering decisions:

* **Algorithm & Math:** Implemented the A* algorithm using a Priority Queue and **Manhattan Distance heuristics** (|x1 - x2| + |y1 - y2|) for optimal grid-based routing.
* **Data Structures:** Heavy reliance on Object-Oriented Programming (OOP). Custom `Node` classes are used to manage states, and Hash Sets are utilized for O(1) lookup times during algorithm execution.
* **Why Python over C++?** Python and Pygame were deliberately chosen for *rapid prototyping* and visual debugging. The core OOP logic, state management, and algorithmic structure are designed conceptually so they can be seamlessly ported to C++ (e.g., using Pointers and Qt/SFML) for embedded industrial systems.
* **Why a Single Monolithic File?** The script is intentionally designed as a standalone file to ensure 100% portability and offline security. It requires no external servers, APIs, or filesystems, making it an immediate, runnable sandbox environment.

## 🎮 Features & Controls

The simulator provides a custom UI dashboard and interactive grid.

* **Left Click:** Place objects on the grid.
  * *1st Click:* Place the AGV / Robot (Green)
  * *2nd Click:* Place the Target / Destination (Red)
  * *Subsequent Clicks:* Draw walls and warehouse obstacles (Grey)
* **Right Click:** Erase any placed object.
* **SPACE Bar:** Start the A* pathfinding algorithm.
* **'C' Key:** Clear the entire grid and reset the simulation.

## 🚀 How to Run

1. Ensure you have Python 3.x installed.
2. Install the Pygame library:
   `pip install pygame`
3. Run the script:
   `python warehouse_pathfinder.py`
