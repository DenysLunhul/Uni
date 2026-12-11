import numpy as np

H = 1e-5


def f(x):
    return x ** 3 + 6 * x - 5


def derivative(x):
    return (f(x + H) - f(x)) / H


def second_derivative(x):
    return (f(x + H) - 2 * f(x) + f(x - H)) / H ** 2


def combined_method(a, b, eps):
    if f(a) * second_derivative(a) > 0:
        a, b = b, a
    iterations = 0
    print(f"{'крок':<6}{'хорда':<14}{'дотична':<14}ширина")
    while abs(b - a) > eps:
        a = a - f(a) * (b - a) / (f(b) - f(a))
        b = b - f(b) / derivative(b)
        iterations += 1
        print(f"{iterations:<6}{a:<14.10f}{b:<14.10f}{abs(b - a):.2e}")
    return (a + b) / 2, iterations




def system(x):
    x1, x2, x3, x4 = x
    return np.array([
        x1 + 2 * x2 + x3 + 4 * x4 - 20.7,
        x1 ** 2 + 2 * x1 * x2 + x4 ** 3 - 15.88,
        x1 ** 3 + x3 ** 2 + x4 - 21.218,
        3 * x2 + x3 * x4 - 7.9,
    ])


def jacobian(x):
    n = len(x)
    j = np.zeros((n, n))
    for k in range(n):
        shifted = x.copy()
        shifted[k] += H
        j[:, k] = (system(shifted) - system(x)) / H
    return j


def gauss(a, b):
    a = a.copy()
    b = b.copy()
    n = len(b)
    for k in range(n):
        m = k
        for i in range(k + 1, n):
            if abs(a[i][k]) > abs(a[m][k]):
                m = i
        a[[k, m]] = a[[m, k]]
        b[[k, m]] = b[[m, k]]
        for i in range(k + 1, n):
            coef = a[i][k] / a[k][k]
            a[i] -= a[k] * coef
            b[i] -= b[k] * coef
    x = np.zeros(n)
    for k in range(n - 1, -1, -1):
        x[k] = (b[k] - a[k][k + 1:] @ x[k + 1:]) / a[k][k]
    return x


def newton_system(x, eps):
    iterations = 0
    print(f"{'крок':<6}{'x1':<14}{'x2':<14}{'x3':<14}{'x4':<14}max|Δx|")
    while True:
        dx = gauss(jacobian(x), -system(x))
        x = x + dx
        iterations += 1
        print(f"{iterations:<6}{x[0]:<14.6f}{x[1]:<14.6f}{x[2]:<14.6f}{x[3]:<14.6f}{max(abs(dx)):.2e}")
        if max(abs(dx)) < eps:
            return x, iterations


if __name__ == "__main__":
    while True:
        print()
        print("0 — вихід")
        print("1 — комбінований метод: x^3 + 6x - 5 = 0")
        print("2 — метод Ньютона: система з лекції 6, початкові наближення (1, 1, 1, 1) і (-1, 7, -4, 3)")
        choice = input("Режим: ")
        if choice == "1":
            a = float(input("Початок відрізка a: "))
            b = float(input("Кінець відрізка b: "))
            eps = float(input("Точність eps: "))
            if f(a) * f(b) > 0:
                print("f(a) і f(b) одного знака: корінь на цьому відрізку не відокремлено")
                continue
            print("рівняння: x^3 + 6x - 5 = 0, відрізок [", a, ";", b, "], eps =", eps)
            solution, iterations = combined_method(a, b, eps)
            print("розв'язок:", solution, ", ітерацій:", iterations, ", f(розв'язок) =", f(solution))
        elif choice == "2":
            eps = float(input("Точність eps: "))
            for x0 in (np.array([1.0, 1.0, 1.0, 1.0]), np.array([-1.0, 7.0, -4.0, 3.0])):
                print()
                print("початкове наближення:", x0, ", eps =", eps)
                solution, iterations = newton_system(x0, eps)
                print("розв'язок:", np.round(solution, 6), ", ітерацій:", iterations)
                print("нев'язка F(розв'язок):", system(solution))
        elif choice == "0":
            break
