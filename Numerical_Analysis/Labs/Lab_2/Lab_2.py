import os
import numpy as np


def check_symmetry(a):
    n = len(a)
    for i in range(n):
        for j in range(i + 1, n):
            if a[i][j] != a[j][i]:
                return False
    return True


def build_p(a):
    n = len(a)
    e = np.eye(n)
    p = []

    for k in range(n):
        pk = e[k].copy()
        for i in range(k):
            lam = -((a @ e[k]) @ p[i]) / ((a @ p[i]) @ p[i])
            pk = pk + lam * p[i]
        if abs((a @ pk) @ pk) < 1e-12:
            raise ValueError("One of the leading principal minors is zero")
        p.append(pk)

    return p


def read_system(path):
    rows = []
    with open(path) as f:
        for line in f:
            row = [float(num) for num in line.split()]
            if row:
                rows.append(row)
    data = np.array(rows)
    return data[:, :-1], data[:, -1]


def orthogonalization(a, b):
    # if not check_symmetry(a):
    #     raise ValueError("Matrix is not symmetric")

    p = build_p(a)
    n = len(a)
    ap = np.array([a @ pl for pl in p]).T

    alpha = np.zeros(n)
    for i in range(n):
        alpha[i] = (b[i] - ap[i, :i] @ alpha[:i]) / ap[i, i]

    return np.array(p).T @ alpha


def inverse(a):
    columns = [orthogonalization(a, e) for e in np.eye(len(a))]
    return np.array(columns).T


def determinant(a):
    det = float(np.prod([(a @ pk) @ pk for pk in build_p(a)]))
    if abs(det) == float("inf"):
        return "більший, ніж допускає Python"
    return f"{det:.6g}"


def matrix_norm(matrix):
    return np.abs(matrix).sum(axis=1).max()


def condition_number(a):
    return matrix_norm(a) * matrix_norm(inverse(a))


def solve(input_path, output_path):
    a, b = read_system(input_path)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    try:
        x = orthogonalization(a, b)
        np.savetxt(output_path, x, fmt="%12.8f")
        print(f"{input_path}: cond = {condition_number(a):.2f}, det = {determinant(a)}")
        print(open(output_path).read())
    except ValueError as error:
        with open(output_path, "w") as f:
            f.write("No Solution\n")
        print(f"{input_path}: {error}")


def generate_random_system(path, n):
    a = np.random.randint(-50, 51, size=(n, n))
    a = np.triu(a) + np.triu(a, 1).T
    b = np.random.randint(-50, 51, size=(n, 1))
    np.savetxt(path, np.hstack([a, b]), fmt="%d")


if __name__ == "__main__":
    while True:
        print()
        print("0 — вихід")
        print("1 — системи з файлів samples/")
        print("2 — випадкова система n×n")
        choice = input("Режим: ")
        if choice == "1":
            solve("samples/system_1.txt", "results/samples/system_1.txt")
            solve("samples/system_2.txt", "results/samples/system_2.txt")
            solve("samples/system_3.txt", "results/samples/system_3.txt")
            solve("samples/system_4.txt", "results/samples/system_4.txt")
        elif choice == "2":
            n = int(input("Розмір n: "))
            generate_random_system("randomized/system_1.txt", n)
            solve("randomized/system_1.txt", "results/randomized/system_1.txt")
        elif choice == "0":
            break
