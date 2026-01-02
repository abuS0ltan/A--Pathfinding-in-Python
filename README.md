# Task 1 – A* Pathfinding in Python

## Course: SkillStack Paths (AI with Python)

## Description

This project implements the A* (A-Star) algorithm in Python to find the shortest path on a grid-based map.
The algorithm:

Expands nodes based on the lowest f = g + h value.

## Calculates:

g → cost from start to current node

h → heuristic estimate to the goal (Manhattan distance)

f → total estimated cost (f = g + h)

Tracks visited nodes to avoid revisiting.

Reconstructs the shortest path from start to goal.

Outputs both the path and the total path cost.

## Features

Handles obstacles (#) and open spaces (.).

Chooses the optimal path among multiple options.

Easy to test with custom maps.

## How to Run

Clone the repository:

git clone https://github.com/abuS0ltan/A-Star-Pathfinding-in-Python.git 


Navigate to the folder:

cd SkillStack-AI-Python


Run the main script:

python main.py


## Output example:

Shortest path: [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 3), (2, 4), (3, 4), (4, 4)]
The total cost = 8

## Files

main.py → Main script implementing A* on a sample grid map.

node.py → Node class handling positions, parent nodes, and cost calculations.
