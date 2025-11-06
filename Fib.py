# ---------------------- ITERATIVE METHOD ----------------------
def fib_iterative(n):
    steps = 0
    series = []

    if n == 0:
        steps += 1
        series.append(0)
        return 0, series, steps
    elif n == 1:
        steps += 1
        series = [0, 1]
        return 1, series, steps

    a, b = 0, 1
    series = [0, 1]
    for i in range(2, n + 1):
        steps += 1
        a, b = b, a + b
        series.append(b)

    return b, series, steps


# ---------------------- RECURSIVE METHOD ----------------------
steps = 0  # global step counter

def fib_recursive(n):
    global steps
    steps += 1  # count each recursive call
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib_recursive(n - 1) + fib_recursive(n - 2)


# ---------------------- MAIN PROGRAM ----------------------
n = int(input("Enter n: "))

# ---- Iterative approach ----
iter_result, iter_series, iter_steps = fib_iterative(n)
print("\n--- Iterative Approach ---")
print(f"Fibonacci series up to {n}: {iter_series}")
print(f"Fibonacci({n}) = {iter_result}")
print(f"Step count (iterative) = {iter_steps}")

# ---- Recursive approach ----
series = []
for i in range(n + 1):
    steps = 0
    fib_recursive(i)
    series.append(fib_recursive(i))

steps = 0  # reset step counter for nth Fibonacci
rec_result = fib_recursive(n)

print("\n--- Recursive Approach ---")
print(f"Fibonacci series up to {n}: {series}")
print(f"Fibonacci({n}) = {rec_result}")
print(f"Step count (recursive) = {steps}")
