# Fractional Knapsack using Greedy Method (Simple & Correct Output)

def fractional_knapsack(values, weights, capacity):
    n = len(values)
    ratio = []
    items = list(range(1, n + 1))  # Keep track of original item numbers

    # Step 1: Calculate value/weight ratio
    for i in range(n):
        ratio.append(values[i] / weights[i])

    # Step 2: Sort all items by ratio (descending)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if ratio[i] < ratio[j]:
                # Swap everything
                ratio[i], ratio[j] = ratio[j], ratio[i]
                values[i], values[j] = values[j], values[i]
                weights[i], weights[j] = weights[j], weights[i]
                items[i], items[j] = items[j], items[i]

    # Step 3: Select items
    total_value = 0
    remaining = capacity

    print("\nItem | Value | Weight | Taken")
    print("-------------------------------")

    for i in range(n):
        if remaining == 0:
            break

        if weights[i] <= remaining:
            print(f"{items[i]:<5}| {values[i]:<6}| {weights[i]:<7}| 100%")
            total_value += values[i]
            remaining -= weights[i]
        else:
            fraction = remaining / weights[i]
            print(f"{items[i]:<5}| {values[i]:<6}| {weights[i]:<7}| {fraction * 100:.1f}%")
            total_value += values[i] * fraction
            remaining = 0

    print(f"\nMaximum value in Knapsack = {total_value:.1f}")


# ---------- Main Program ----------
n = int(input("Enter number of items: "))

values = []
weights = []

for i in range(n):
    v = int(input(f"Enter value of item {i+1}: "))
    w = int(input(f"Enter weight of item {i+1}: "))
    values.append(v)
    weights.append(w)

capacity = int(input("Enter capacity of knapsack: "))

# Function call
fractional_knapsack(values, weights, capacity)
