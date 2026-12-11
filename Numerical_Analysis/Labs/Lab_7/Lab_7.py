import math

EPS = 0.5e-6


def f1(x):
    return (2 * x + math.sqrt(x)) * math.sqrt(x ** 2 - 1) / (x * (3 * x ** 2 - 0.8))


def f2(x):
    return math.sqrt(4.1 * x + 6.3) / ((0.2 * x + 2) * x)


def trapezoid(f, a, b, n):
    h = (b - a) / n
    s = (f(a) + f(b)) / 2
    for i in range(1, n):
        s += f(a + i * h)
    return s * h


def integrate(f, a, b, n0):
    n = 2 * n0
    previous = trapezoid(f, a, b, n)
    print(f"{'n':<10}{'h':<14}{'I(n)':<18}похибка за Рунге |I(n) - I(n/2)| / 3")
    print(f"{n:<10}{(b - a) / n:<14.8f}{previous:<18.10f}")
    while True:
        n *= 2
        current = trapezoid(f, a, b, n)
        runge = abs(current - previous) / 3
        print(f"{n:<10}{(b - a) / n:<14.8f}{current:<18.10f}{runge:.2e}")
        if runge < EPS:
            return current, n
        previous = current


if __name__ == "__main__":
    while True:
        print()
        print("0 — вихід")
        print("1 — інтеграл №1: (2x + sqrt(x)) * sqrt(x^2 - 1) / (x * (3x^2 - 0.8)) на [1; 2]")
        print("2 — інтеграл №2: sqrt(4.1x + 6.3) / ((0.2x + 2) * x) на [0.5; 1.5]")
        choice = input("Режим: ")
        if choice == "1":
            f, a, b = f1, 1, 2
        elif choice == "2":
            f, a, b = f2, 0.5, 1.5
        elif choice == "0":
            break
        else:
            continue
        n0 = int(input("Початкове n0 (крок h = (b - a) / 2n0): "))
        print("формула трапецій, відрізок [", a, ";", b, "], точність", EPS)
        value, n = integrate(f, a, b, n0)
        print(f"інтеграл ≈ {value:.7f}, n = {n}, h = {(b - a) / n}")
