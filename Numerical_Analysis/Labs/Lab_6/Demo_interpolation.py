import math

import matplotlib.pyplot as plt


def f(x):
    return math.exp(x / 3)


def lagrange(x, X, Y):
    result = 0
    for i in range(len(X)):
        term = Y[i]
        for j in range(len(X)):
            if j != i:
                term *= (x - X[j]) / (X[i] - X[j])
        result += term
    return result


POINTS_X = [-10 + i * 20 / 19 for i in range(20)]
POINTS_Y = [f(x) for x in POINTS_X]

while True:
    print()
    print("0 — вихід")
    print("1 — порівняти в точці x")
    print("2 — графік")
    choice = input("Режим: ")
    if choice == "0":
        break
    count = int(input("Скільки з 20 точок брати у вузли (від 2 до 20): "))
    indices = [round(i * 19 / (count - 1)) for i in range(count)]
    X = [POINTS_X[k] for k in indices]
    Y = [POINTS_Y[k] for k in indices]
    print("вузли x:", [round(x, 2) for x in X], "— поліном степеня не вище", count - 1)
    if choice == "1":
        x = float(input("x: "))
        value = lagrange(x, X, Y)
        if x < min(X) or x > max(X):
            print("x поза вузлами — екстраполяція")
        else:
            print("x між вузлами — інтерполяція")
        print("справжня f(x) =", round(f(x), 6))
        print("поліном L(x)  =", round(value, 6))
        print("різниця       =", abs(f(x) - value))
    elif choice == "2":
        xs = [-10 + k * 0.1 for k in range(201)]
        plt.plot(xs, [f(x) for x in xs], color="blue", linewidth=4)
        plt.plot(xs, [lagrange(x, X, Y) for x in xs], "--", color="orange")
        plt.scatter(POINTS_X, POINTS_Y, color="gray", zorder=3)
        plt.scatter(X, Y, color="red", zorder=4)
        plt.grid()
        plt.show()