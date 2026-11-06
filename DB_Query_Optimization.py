import numpy as np
import math

# Database table information
tables = {
    "Student": 1000,
    "Course": 100,
    "Faculty": 50,
    "Department": 10
}

# Join selectivity between tables
selectivity = {
    ("Student", "Course"): 0.01,
    ("Student", "Faculty"): 0.02,
    ("Student", "Department"): 0.05,
    ("Course", "Faculty"): 0.02,
    ("Course", "Department"): 0.03,
    ("Faculty", "Department"): 0.10
}


# Get join selectivity
def get_selectivity(a, b):
    return selectivity.get(
        (a, b), selectivity.get((b, a), 1.0)
    )


# Convert nest into table join order
def decode(nest):
    indexes = np.argsort(nest)
    names = list(tables.keys())
    return [names[i] for i in indexes]


# Calculate query execution cost
def fitness(nest):
    order = decode(nest)

    result_rows = tables[order[0]]
    total_cost = 0

    joined = [order[0]]

    for table in order[1:]:
        sel = min(
            get_selectivity(table, t) for t in joined
        )

        result_rows = (
            result_rows * tables[table] * sel
        )

        total_cost += result_rows
        joined.append(table)

    return total_cost


# Generate Levy flight step
def levy_flight(size):
    beta = 1.5

    sigma = (
        math.gamma(1 + beta)
        * np.sin(np.pi * beta / 2)
        / (
            math.gamma((1 + beta) / 2)
            * beta
            * 2 ** ((beta - 1) / 2)
        )
    ) ** (1 / beta)

    u = np.random.normal(0, sigma, size)
    v = np.random.normal(0, 1, size)

    return u / (np.abs(v) ** (1 / beta))


# Cuckoo Search Algorithm
def cuckoo_search():

    # STEP 1: Start

    # STEP 2: Initialize parameters
    n = 15                  # Number of nests
    Pa = 0.25               # Discovery probability
    alpha = 0.1             # Step size
    max_iterations = 100    # Maximum iterations
    dimensions = len(tables)

    # STEP 3: Generate initial population of nests
    nests = np.random.rand(n, dimensions)

    # STEP 4: Evaluate fitness of each nest
    costs = np.array([fitness(x) for x in nests])

    # Find initial best solution
    best_index = np.argmin(costs)
    best_nest = nests[best_index].copy()
    best_cost = costs[best_index]

    # STEP 5: Generate a new solution using Levy flight
    for iteration in range(max_iterations):

        for i in range(n):

            new_nest = (
                nests[i]
                + alpha * levy_flight(dimensions)
            )

            # STEP 6: Select a random nest
            j = np.random.randint(n)

            # STEP 7: Compare fitness of new and selected nest
            new_cost = fitness(new_nest)

            # Replace selected nest if new solution is better
            if new_cost < costs[j]:
                nests[j] = new_nest
                costs[j] = new_cost

        # STEP 8: Abandon worst nests and generate new solutions
        abandon_count = max(1, int(Pa * n))

        worst_indices = np.argsort(costs)[-abandon_count:]

        for j in worst_indices:
            nests[j] = np.random.rand(dimensions)
            costs[j] = fitness(nests[j])

        # STEP 9: Evaluate newly generated solutions
        # Fitness is calculated when new nests are generated above.

        # STEP 10: Keep best nests and update best solution
        best_index = np.argmin(costs)

        if costs[best_index] < best_cost:
            best_cost = costs[best_index]
            best_nest = nests[best_index].copy()

        if (iteration + 1) % 10 == 0:
            print(
                "Iteration", iteration + 1,
                "| Best Query Cost:", round(best_cost, 2)
                )

        # STEP 11: Check stopping condition
        # If maximum iterations are not reached,
        # repeat from STEP 5.

    # STEP 12: Display best solution and fitness
    print("\nOptimal Join Order:")
    print(" -> ".join(decode(best_nest)))

    print("\nMinimum Query Execution Cost:")
    print(round(best_cost, 2))

    # STEP 13: Stop


# Run the algorithm
cuckoo_search()
