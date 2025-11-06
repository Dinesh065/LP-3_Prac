# 0-1 Knapsack Problem using Dynamic Programming

def knapsack(P, W, capacity):
    n = len(P)
    M = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    # Build DP table using the formula
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if W[i - 1] <= w:
                M[i][w] = max(M[i - 1][w], P[i - 1] + M[i - 1][w - W[i - 1]])
            else:
                M[i][w] = M[i - 1][w]

    # Backtrack to find which items were taken
    res = M[n][capacity]
    w = capacity
    items_taken = []

    for i in range(n, 0, -1):
        if res <= 0:
            break
        if res == M[i - 1][w]:
            continue
        else:
            items_taken.append(i)
            res -= P[i - 1]
            w -= W[i - 1]

    items_taken.reverse()
    return M, items_taken


# Main program
n = int(input("Enter number of items: "))
P = []
W = []

for i in range(n):
    print("Enter profit of item", i + 1, ": ", end="")
    P.append(int(input()))
    print("Enter weight of item", i + 1, ": ", end="")
    W.append(int(input()))

capacity = int(input("Enter capacity of knapsack: "))

M, items_taken = knapsack(P, W, capacity)

# Display DP Table
print("\nDP Table (M[i][w]):")
print("     ", end="")
for w in range(capacity + 1):
    print("%4d" % w, end="")
print("\n" + "-" * (5 + 5 * (capacity + 1)))

for i in range(len(M)):
    print("%3d |" % i, end="")
    for w in range(capacity + 1):
        print("%4d" % M[i][w], end="")
    print()

# Display items and result
print("\nItem | Profit | Weight | Taken")
print("--------------------------------")
for i in range(n):
    taken = "Yes" if (i + 1) in items_taken else "No"
    print("%4d | %6d | %7d | %s" % (i + 1, P[i], W[i], taken))

print("\nMaximum Profit =", M[n][capacity])
