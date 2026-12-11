import time
import numpy as np

EPS = 1e-12


def read_matrix(path):
    matrix = []
    with open(path) as f:
        for line in f:
            row = []
            for num in line.split():
                row.append(float(num))
            if row:
                matrix.append(row)
    return np.array(matrix)


def forward_pass(a, b):
    n = len(a)
    swaps = 0
    for k in range(n):
        max_col_el_index = k
        for i in range(k + 1, n):
            if abs(a[i][k]) > abs(a[max_col_el_index][k]):
                max_col_el_index = i
        if max_col_el_index != k:
            a[[k, max_col_el_index]] = a[[max_col_el_index, k]]
            b[[k, max_col_el_index]] = b[[max_col_el_index, k]]
            swaps += 1

        if abs(a[k][k]) < EPS:
            raise ValueError("No Solution")

        for i in range(k + 1, n):
            coef = a[i][k] / a[k][k]
            a[i] -= a[k] * coef
            b[i] -= b[k] * coef

    return (a, b, swaps)


def back_substitution(a, b):
    n = len(a)
    x = np.zeros(n)
    for k in range(n - 1, -1, -1):
        s = sum([a[k][i] * x[i] for i in range(k + 1, n)])
        x[k] = (b[k] - s) / a[k][k]
    return x


def backward_pass(a, b):
    x = np.zeros_like(b)
    for j in range(len(a)):
        x[:, j] = back_substitution(a, b[:, j])
    return x


def gauss(a, b):
    a = np.array(a)
    b = np.array(b)
    a, b, _ = forward_pass(a, b)
    return backward_pass(a, b)


def inverse(a):
    n = len(a)
    identity = np.eye(n)
    return gauss(a, identity)


def determinant(a):
    u, _, swaps = forward_pass(np.array(a), np.zeros_like(a))
    det = (-1) ** swaps
    for k in range(len(u)):
        det *= float(u[k][k])
    if abs(det) == float("inf"):
        return "більший, ніж допускає Python"
    return f"{det:.6g}"


def matrix_norm(matrix):
    return np.abs(matrix).sum(axis=1).max()


def residual_norm(a, a_inverse):
    return matrix_norm(np.eye(len(a)) - a @ a_inverse)


def condition_number(a, a_inverse):
    return matrix_norm(a) * matrix_norm(a_inverse)


def solve(input_path, output_path):
    a = read_matrix(input_path)
    try:
        start = time.time()
        a_inverse = inverse(a)
        seconds = time.time() - start
        norm = residual_norm(a, a_inverse)
        cond = condition_number(a, a_inverse)
        det = determinant(a)
        np.savetxt(output_path, np.round(a_inverse, 6), fmt="%10.6f")
        print(f"{input_path}: n = {len(a)}, час = {seconds:.3f} с")
        print(f"норма E - A*A^-1 = {norm:.3e}, cond = {cond:.2f}, det = {det}")
        if len(a) <= 10:
            print(open(output_path).read())
        else:
            print(f"результат — у {output_path}")
    except ValueError:
        with open(output_path, "w") as f:
            f.write("No Solution\n")
        print(f"{input_path}: No Solution")


def generate_random_matrix(path, n):
    matrix = np.random.randint(-50, 51, size=(n, n))
    np.savetxt(path, matrix, fmt="%d")


if __name__ == "__main__":
    while True:
        print()
        print("0 — вихід")
        print("1 — матриці з файлів samples/")
        print("2 — випадкова матриця n×n")
        choice = input("Режим: ")
        if choice == "1":
            solve("samples/matrix_1.txt", "results/samples/matrix_1.txt")
            solve("samples/matrix_2.txt", "results/samples/matrix_2.txt")
            solve("samples/matrix_3.txt", "results/samples/matrix_3.txt")
            solve("samples/matrix_4.txt", "results/samples/matrix_4.txt")
        elif choice == "2":
            n = int(input("Розмір n: "))
            generate_random_matrix("randomized/matrix_1.txt", n)
            solve("randomized/matrix_1.txt", "results/randomized/matrix_1.txt")
        elif choice == "0":
            break
