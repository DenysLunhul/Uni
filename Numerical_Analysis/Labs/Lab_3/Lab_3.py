import os
import numpy as np


MAX_SEARCH_SIZE = 7
COEFFICIENTS = range(-2, 3)

def read_system(path):
    rows = []
    with open(path) as f:
        for line in f:
            row = [float(num) for num in line.split()]
            if row:
                rows.append(row)
    data = np.array(rows)
    return data[:, :-1], data[:, -1]


def has_diagonal_dominance(a):
    d = np.abs(np.diag(a))
    s = np.abs(a).sum(axis=1) - d
    return bool(np.all(d > s))


def row_dominates(row, i):
    return abs(row[i]) > np.abs(row).sum() - abs(row[i])


def dominant_combinations(a, i):
    n = len(a)
    combinations = [[]]
    for _ in range(n):
        combinations = [c + [k] for c in combinations for k in COEFFICIENTS]
    combinations = [np.array(c) for c in combinations]
    dominant = [c for c in combinations if row_dominates(c @ a, i)]
    return sorted(dominant, key=lambda c: (np.abs(c).sum(), -c[i]))


def prepare(a, b):
    if has_diagonal_dominance(a):
        return a, b
    if len(a) > MAX_SEARCH_SIZE:
        raise ValueError(f"n > {MAX_SEARCH_SIZE}: перетворення не шукаємо")
    rows = []
    for i in range(len(a)):
        candidates = dominant_combinations(a, i)
        if not candidates:
            raise ValueError(f"Не вдалося отримати діагональну перевагу в рядку {i + 1}")
        rows.append(candidates[0])
    m = np.array(rows)
    return m @ a, m @ b




def split_L_D_R(A):
    n = len(A)
    L_R = np.array([[A[i][j] if i != j else 0 for j in range(n)] for i in range(n)])
    D_inv = np.array([[1 / A[i][j] if i == j else 0 for i in range(n)] for j in range(n)])
    return L_R, D_inv


def jacobi(a, b, eps):
    L_R, D_inv = split_L_D_R(a)
    C = -D_inv @ L_R
    d = D_inv @ b
    q = np.abs(C).sum(axis=1).max()
    x = d.copy()
    k = 0
    while True:
        x_new = C @ x + d
        k += 1
        if np.abs(x_new - x).max() <= (1 - q) / q * eps:
            return x_new, k
        x = x_new


def solve(input_path, output_path, eps):
    a, b = read_system(input_path)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    try:
        prepared_a, prepared_b = prepare(a, b)
        x, iterations = jacobi(prepared_a, prepared_b, eps)
        np.savetxt(output_path, x, fmt="%12.8f")
        print(f"{input_path}: eps = {eps}, ітерацій = {iterations}")
        print(open(output_path).read())
    except ValueError as error:
        with open(output_path, "w") as f:
            f.write("No Solution\n")
        print(f"{input_path}: {error}")


if __name__ == "__main__":
    while True:
        print()
        print("0 — вихід")
        print("1 — системи з samples/")
        choice = input("Режим: ")
        if choice == "1":
            eps = float(input("Точність eps: "))
            solve("samples/system_1.txt", "results/samples/system_1.txt", eps)
            solve("samples/system_2.txt", "results/samples/system_2.txt", eps)
        elif choice == "0":
            break
