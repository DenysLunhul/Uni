import matplotlib.pyplot as plt

X = [-0.9, 0.0, 0.5, -0.8, 0.7]
Y = [0.895, 1.035, 1.131, 0.908, 1.172]


def lagrange(x):
    result = 0
    for i in range(len(X)):
        term = Y[i]
        for j in range(len(X)):
            if j != i:
                term *= (x - X[j]) / (X[i] - X[j])
        result += term
    return result


if __name__ == "__main__":
    print("вузли нерівновіддалені — поліном Лагранжа степеня не вище", len(X) - 1)
    print(f"{'x':<8}{'y':<10}L(x)")
    for x, y in zip(X, Y):
        print(f"{x:<8}{y:<10}{lagrange(x):.6f}")
    while True:
        print()
        print("0 — вихід")
        print("1 — значення полінома в точці x")
        print("2 — графік вузлів і полінома")
        choice = input("Режим: ")
        if choice == "1":
            x = float(input("x: "))
            if x < min(X) or x > max(X):
                print("x поза відрізком [", min(X), ";", max(X), "] — це екстраполяція")
            print("L(", x, ") =", round(lagrange(x), 6))
        elif choice == "2":
            step = (max(X) - min(X)) / 199
            xs = [min(X) + k * step for k in range(200)]
            plt.plot(xs, [lagrange(x) for x in xs], label="поліном Лагранжа L4(x)")
            plt.scatter(X, Y, color="red", label="вузли інтерполяції")
            plt.xlabel("x")
            plt.ylabel("y")
            plt.legend()
            plt.grid()
            plt.show()
        elif choice == "0":
            break
