
# ROBOT OBSTACLE AVOIDANCE USING GENE EXPRESSION ALGORITHM

import random

# STEP 1: Start
print("ROBOT OBSTACLE AVOIDANCE USING GEA")

# STEP 2: Initialize population of chromosomes
POPULATION_SIZE = 10
GENERATIONS = 20
GENE_LENGTH = 6

# Robot movement directions
# Up=0,Down=1,Left=2,Right=3

population = [
    [random.randint(0, 3) for _ in range(GENE_LENGTH)]
    for _ in range(POPULATION_SIZE)
]

# Environment
SIZE = 5
start = (0, 0)
goal = (4, 4)

obstacles = [(1, 1), (2, 2), (3, 1), (3, 3)]

# STEP 3: Encode each solution as a genetic sequence
# Each chromosome represents a sequence of robot movements.

# STEP 4: Define objective function and fitness
def fitness(chromosome):

    x, y = start
    penalty = 0

    for gene in chromosome:

        if gene == 0:
            x -= 1
        elif gene == 1:
            x += 1
        elif gene == 2:
            y -= 1
        elif gene == 3:
            y += 1

        # Check grid boundaries
        if x < 0 or x >= SIZE or y < 0 or y >= SIZE:
            penalty += 10
            x = max(0, min(SIZE - 1, x))
            y = max(0, min(SIZE - 1, y))

        # Check obstacles
        if (x, y) in obstacles:
            penalty += 20

    # Calculate distance from goal
    distance = abs(x - goal[0]) + abs(y - goal[1])

    # Higher fitness is better
    return 100 - (distance * 10) - penalty


# STEP 5: Select chromosomes with better fitness
def selection(population):

    population.sort(key=fitness, reverse=True)

    return population[:2]


# STEP 6: Apply crossover to generate offspring
def crossover(parent1, parent2):

    point = random.randint(1, GENE_LENGTH - 1)

    child = parent1[:point] + parent2[point:]

    return child


# STEP 7: Apply mutation
def mutation(chromosome):

    for i in range(GENE_LENGTH):

        if random.random() < 0.1:
            chromosome[i] = random.randint(0, 3)

    return chromosome


# STEP 8: Gene expression
# Convert genetic sequence into actual robot movements
def gene_expression(chromosome):

    directions = ["Up", "Down", "Left", "Right"]

    return [directions[gene] for gene in chromosome]


# STEP 9: Evaluate fitness of new solutions
# STEP 10: Replace less-fit chromosomes with better offspring

for generation in range(GENERATIONS):

    parents = selection(population)

    new_population = parents.copy()

    while len(new_population) < POPULATION_SIZE:

        child = crossover(parents[0], parents[1])

        child = mutation(child)

        new_population.append(child)

    population = new_population

    best = max(population, key=fitness)

    print("Generation:", generation + 1,
          "| Best Fitness:", fitness(best))


# STEP 11: Repeat until maximum generations
# The loop above performs the required generations.


# STEP 12: Select the best chromosome
best_solution = max(population, key=fitness)

# STEP 13: Display optimal solution
print("\nBEST ROBOT MOVEMENT SEQUENCE:")
print(gene_expression(best_solution))

print("Best Fitness:", fitness(best_solution))

# Display final robot position
x, y = start

for gene in best_solution:

    if gene == 0:
        x -= 1
    elif gene == 1:
        x += 1
    elif gene == 2:
        y -= 1
    elif gene == 3:
        y += 1

    x = max(0, min(SIZE - 1, x))
    y = max(0, min(SIZE - 1, y))

print("Starting Position:", start)
print("Goal Position:", goal)
print("Final Robot Position:", (x, y))

if (x, y) == goal:
    print("Goal Reached Successfully!")
else:
    print("Goal Not Reached. Try More Generations.")

# STEP 14: Stop
print("\nSimulation Completed!")
