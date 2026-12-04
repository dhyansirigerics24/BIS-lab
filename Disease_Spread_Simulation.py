# DISEASE SPREAD SIMULATION USING CELLULAR ALGORITHM

import numpy as np
import random

# STEP 1: Start
print("DISEASE SPREAD SIMULATION")
print("-------------------------")

# STEP 2: Initialize cellular grid
SIZE = 5
ITERATIONS = 5

grid = np.zeros((SIZE, SIZE), dtype=int)

# STEP 3: Assign initial states
# 0 = Healthy
# 1 = Infected
# 2 = Recovered

grid[2][2] = 1

print("\nInitial Grid:")
print(grid)

# STEP 4: Define updating rules
INFECTION_PROB = 0.4
RECOVERY_PROB = 0.2

# Function to update cells
def update_cells(old_grid, start, end):

    new_rows = []

    for i in range(start, end):
        row = []

        for j in range(SIZE):

            state = old_grid[i][j]

            # Healthy person
            if state == 0:

                infected_neighbors = 0

                # Check neighboring cells
                for x in range(max(0, i-1), min(SIZE, i+2)):
                    for y in range(max(0, j-1), min(SIZE, j+2)):

                        if (x, y) != (i, j):
                            if old_grid[x][y] == 1:
                                infected_neighbors += 1

                if infected_neighbors > 0:
                    if random.random() < INFECTION_PROB:
                        state = 1

            # Infected person
            elif state == 1:

                if random.random() < RECOVERY_PROB:
                    state = 2

            row.append(state)

        new_rows.append(row)

    return new_rows


# STEP 5: Divide cells into groups
chunk_size = 2

groups = []
for i in range(0, SIZE, chunk_size):
    end = min(i + chunk_size, SIZE)
    groups.append((i, end))

print("\nNumber of groups:", len(groups))

# STEP 6: Assign groups for processing
# STEP 7: Process each group sequentially
# This avoids thread creation restrictions in online Jupyter.

def parallel_update(old_grid):

    new_grid = np.zeros_like(old_grid)

    for start, end in groups:

        rows = update_cells(old_grid, start, end)

        # STEP 8: Collect neighboring information
        # Each group reads neighboring cells from old_grid.

        # STEP 9: Update cell values
        new_grid[start:end] = rows

    return new_grid


# STEP 10: Repeat simulation
for iteration in range(ITERATIONS):

    grid = parallel_update(grid)

    healthy = np.sum(grid == 0)
    infected = np.sum(grid == 1)
    recovered = np.sum(grid == 2)

    print("\nIteration:", iteration + 1)
    print("Healthy People :", healthy)
    print("Infected People:", infected)
    print("Recovered People:", recovered)


# STEP 11: Combine results
# All groups are combined into one complete grid.

# STEP 12: Display final output
print("\nFINAL DISEASE SPREAD GRID")
print(grid)

print("\nFinal Population Statistics:")
print("Healthy People :", np.sum(grid == 0))
print("Infected People:", np.sum(grid == 1))
print("Recovered People:", np.sum(grid == 2))

print("\nSimulation Completed Successfully!")

# STEP 13: Stop
