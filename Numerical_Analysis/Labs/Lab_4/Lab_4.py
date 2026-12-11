import numpy as np


MAX_ITERATIONS = 100000


def read_matrix(path):
    rows = []
    with open(path) as f:
        for line in f:
            row = [float(num) for num in line.split()]
            if row:
                rows.append(row)
    return np.array(rows)


def check_symmetry(a):
    n = len(a)
    for i in range(n):
        for j in range(i + 1, n):
            if a[i][j] != a[j][i]:
                return False
    return True


def scalar_products_method(a, y0, eps):
    y = y0
    old_value = 0
    for k in range(1, MAX_ITERATIONS + 1):
        new_y = a @ y
        value = (new_y @ new_y) / (new_y @ y)
        y = new_y
        if abs(value - old_value) < eps:
            return value, y / (y @ y) ** 0.5, k
        old_value = value
    raise ValueError(f"Не збіглося за {MAX_ITERATIONS} ітерацій")


def jacobi_rotations(a, eps):
    n = len(a)
    a = a.copy()
    vectors = np.eye(n)
    for k in range(1, MAX_ITERATIONS + 1):
        i, j = 0, 1
        for row in range(n):
            for col in range(n):
                if row != col and abs(a[row][col]) > abs(a[i][j]):
                    i, j = row, col
        if abs(a[i][j]) < eps:
            return np.diag(a), vectors, k
        p = 2 * a[i][j]
        q = a[i][i] - a[j][j]
        d = (p * p + q * q) ** 0.5
        if q == 0:
            c = s = 0.5 ** 0.5
        else:
            r = abs(q) / (2 * d)
            c = (0.5 + r) ** 0.5
            s = (0.5 - r) ** 0.5
            if p * q < 0:
                s = -s
        t = np.eye(n)
        t[i][i] = c
        t[j][j] = c
        t[j][i] = s
        t[i][j] = -s
        a = t.T @ a @ t
        vectors = vectors @ t
    raise ValueError(f"Не збіглося за {MAX_ITERATIONS} ітерацій")


def solve(input_path, eps):
    a = read_matrix(input_path)
    y0 = np.ones(len(a))
    print(input_path)
    if not check_symmetry(a):
        print("Матриця несиметрична: методи не застосовні")
        return

    value, vector, iterations = scalar_products_method(a, y0, eps)
    print("SP: ітерацій =", iterations, ", власне число =", round(value, 6))
    print("власний вектор:", np.round(vector, 4))

    values, vectors, iterations = jacobi_rotations(a, eps)
    order = np.argsort(-values)
    values = values[order]
    vectors = vectors[:, order]
    print("Якобі: ітерацій =", iterations)
    print("власні числа:", np.round(values, 6))
    print("власні вектори (стовпці):")
    print(np.round(vectors, 4))


if __name__ == "__main__":
    while True:
        print()
        print("0 — вихід")
        print("1 — матриці з samples/")
        choice = input("Режим: ")
        if choice == "1":
            eps = float(input("Точність eps: "))
            solve("samples/matrix_1.txt", eps)
            solve("samples/matrix_2.txt", eps)
        elif choice == "0":
            break
