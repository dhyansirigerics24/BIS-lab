
# GREY WOLF OPTIMIZER FOR FEATURE SELECTION

import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

# Step 1: Start

# Step 2: Initialize parameters and load dataset
N = 10
MAX_ITER = 20

data = load_breast_cancer()
X = data.data
y = data.target

features = X.shape[1]

# Step 3: Initialize wolf positions
wolves = np.random.randint(0, 2, (N, features))

for w in wolves:
    if np.sum(w) == 0:
        w[np.random.randint(features)] = 1

# Step 4: Define fitness function
def fitness(w):
    selected = np.where(w == 1)[0]

    if len(selected) == 0:
        return 0

    model = make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=5)
    )

    score = cross_val_score(
        model, X[:, selected], y, cv=5
    ).mean()

    return 0.99 * score - 0.01 * len(selected) / features

# Step 5: Initialize Alpha, Beta and Delta
alpha = np.zeros(features)
beta = np.zeros(features)
delta = np.zeros(features)

alpha_score = beta_score = delta_score = -float('inf')

# Step 6: Initialize a = 2

# Step 7 to 14: Main GWO loop
for t in range(MAX_ITER):

    # Step 7: Evaluate wolves and update leaders
    for w in wolves:
        f = fitness(w)

        if f > alpha_score:
            delta, delta_score = beta.copy(), beta_score
            beta, beta_score = alpha.copy(), alpha_score
            alpha, alpha_score = w.copy(), f

        elif f > beta_score:
            delta, delta_score = beta.copy(), beta_score
            beta, beta_score = w.copy(), f

        elif f > delta_score:
            delta, delta_score = w.copy(), f

    # Step 8: Decrease a from 2 to 0
    a = 2 - 2 * t / MAX_ITER

    # Update each wolf
    for i in range(N):

        # Step 9: Calculate A and C
        A1, C1 = 2*a*np.random.rand(features)-a, 2*np.random.rand(features)
        A2, C2 = 2*a*np.random.rand(features)-a, 2*np.random.rand(features)
        A3, C3 = 2*a*np.random.rand(features)-a, 2*np.random.rand(features)

        # Step 10: Calculate distances
        D1 = abs(C1*alpha - wolves[i])
        D2 = abs(C2*beta - wolves[i])
        D3 = abs(C3*delta - wolves[i])

        # Step 11: Calculate new positions
        X1 = alpha - A1*D1
        X2 = beta - A2*D2
        X3 = delta - A3*D3

        # Step 12: Update position using average
        pos = (X1 + X2 + X3) / 3

        # Step 13: Convert position into binary values
        S = 1 / (1 + np.exp(-np.clip(pos, -500, 500)))
        wolves[i] = (np.random.rand(features) < S).astype(int)

        if np.sum(wolves[i]) == 0:
            wolves[i, np.random.randint(features)] = 1

# Step 14: Display output only for multiples of 5
    if (t + 1) % 5 == 0:
        print("Iteration:", t + 1,
              "Best Fitness:", round(alpha_score, 4))

# Step 15: Display best solution

selected = np.where(alpha == 1)[0]

print("\nBest Fitness:", round(alpha_score, 4))
print("Selected Features:", len(selected))

print("\nSelected Feature Names:")
for i in selected:
    print(data.feature_names[i])

# Step 16: Stop
print("\nGWO Feature Selection Completed!")
