import math
import random
from itertools import product
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from PIL import Image

HERE = Path(__file__).parent
FIG = HERE / "figures"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({"savefig.facecolor": "white", "figure.facecolor": "white", "font.size": 11})

UA = {"_": .138, "о": .086, "н": .068, "а": .064, "и": .055, "в": .046, "т": .045, "і": .044, "р": .043,
      "е": .042, "с": .037, "к": .033, "м": .029, "у": .027, "д": .027, "л": .027, "п": .025, "з": .020,
      "я": .019, "ь": .016, "б": .013, "г": .013, "ч": .011, "х": .011, "ї": .010, "ц": .010, "й": .009,
      "ю": .008, "ж": .007, "ш": .005, "є": .005, "щ": .004, "ф": .003}
SF = {"_": "000", "о": "0010", "н": "0011", "а": "0100", "и": "0101", "в": "0110", "т": "0111", "і": "1000",
      "р": "10010", "е": "10011", "с": "10100", "к": "10101", "м": "10110", "у": "10111", "д": "11000",
      "л": "11001", "п": "11010", "з": "11011", "я": "111000", "ь": "111001", "б": "111010", "г": "1110110",
      "ч": "1110111", "х": "1111000", "ї": "1111001", "ц": "1111010", "й": "1111011", "ю": "1111100",
      "ж": "1111101", "ш": "11111100", "є": "11111101", "щ": "11111110", "ф": "11111111"}


def part1():
    name = "лунгул_денис"
    info = sum(-math.log2(UA[c]) for c in name)
    print("сума ймовірностей таблиці", round(sum(UA.values()), 3))
    print("H алфавіту", round(-sum(p * math.log2(p) for p in UA.values()), 3), "Хартлі log2 33", round(math.log2(33), 3))
    print("J(лунгул денис) =", round(info, 2), "біт; рівноймовірно", round(12 * math.log2(33), 2))
    for c in "лунгдеис_":
        print(" ", c, UA[c], round(-math.log2(UA[c]), 2), SF[c])
    print("Шеннон-Фано біт:", sum(len(SF[c]) for c in name), "рівномірний 6-біт:", 6 * len(name),
          "UTF-8:", 8 * len(name.replace("_", " ").encode()))
    print("L Шеннона-Фано", round(sum(UA[c] * len(SF[c]) for c in UA), 3))
    heap = [(p, i, {c: ""}) for i, (c, p) in enumerate(UA.items())]
    import heapq
    heapq.heapify(heap)
    k = len(heap)
    while len(heap) > 1:
        p1, _, a = heapq.heappop(heap)
        p2, _, b = heapq.heappop(heap)
        merged = {c: "0" + w for c, w in a.items()} | {c: "1" + w for c, w in b.items()}
        heapq.heappush(heap, (p1 + p2, k, merged))
        k += 1
    huff = heap[0][2]
    print("L Хаффмена", round(sum(UA[c] * len(huff[c]) for c in UA), 3), "біт ПІБ Хаффменом", sum(len(huff[c]) for c in name))


def system_figure():
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    ax.set_xlim(-0.4, 10.4)
    ax.set_ylim(0, 10.4)
    ax.axis("off")
    left = [("Джерело повідомлень", "розд. 1"), ("Кодер джерела (стиснення)", "розд. 4, 5"),
            ("Шифратор", "розд. 6, 7"), ("Завадостійкий кодер", "розд. 4"), ("Модулятор", "розд. 2, 3")]
    right = [("Приймач повідомлень", ""), ("Декодер джерела", ""), ("Дешифратор", ""),
             ("Завадостійкий декодер", ""), ("Демодулятор", "")]
    ys = [9.4, 7.6, 5.8, 4.0, 2.2]
    for (t, s), y in zip(left, ys):
        ax.add_patch(FancyBboxPatch((0.2, y - 0.5), 4.0, 1.0, boxstyle="round,pad=0.05", fc="#eef3fb", ec="black"))
        ax.text(2.2, y + 0.08, t, ha="center", va="center", fontsize=10)
        ax.text(2.2, y - 0.3, s, ha="center", va="center", fontsize=8, color="#555555")
    for (t, s), y in zip(right, ys):
        ax.add_patch(FancyBboxPatch((5.8, y - 0.5), 4.0, 1.0, boxstyle="round,pad=0.05", fc="#eef3fb", ec="black"))
        ax.text(7.8, y, t, ha="center", va="center", fontsize=10)
    for y1, y2 in zip(ys[:-1], ys[1:]):
        ax.annotate("", (2.2, y2 + 0.55), (2.2, y1 - 0.55), arrowprops=dict(arrowstyle="->"))
        ax.annotate("", (7.8, y1 - 0.55), (7.8, y2 + 0.55), arrowprops=dict(arrowstyle="->"))
    ax.add_patch(FancyBboxPatch((2.2, 0.2), 5.6, 0.9, boxstyle="round,pad=0.05", fc="#fdecea", ec="black"))
    ax.text(5.0, 0.65, "Канал зв'язку  +  завади", ha="center", va="center", fontsize=10)
    ax.annotate("", (2.6, 1.15), (2.2, 1.65), arrowprops=dict(arrowstyle="->"))
    ax.annotate("", (7.8, 1.65), (7.4, 1.15), arrowprops=dict(arrowstyle="->"))
    fig.savefig(FIG / "system.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def dtft(x, fs, f):
    n = np.arange(len(x))
    return np.abs(np.exp(-2j * np.pi * np.outer(f, n) / fs) @ x) / len(x)


def spectrum_figure():
    f = np.linspace(-45, 45, 3000)
    fig, axes = plt.subplots(3, 1, figsize=(7.2, 5.6))
    t = np.linspace(0, 1, 2000)
    s = np.cos(2 * np.pi * 3 * t) + 0.6 * np.cos(2 * np.pi * 7 * t)
    axes[0].plot(t, s, color="black", lw=1)
    n = np.arange(0, 1, 1 / 20)
    axes[0].stem(n, np.cos(2 * np.pi * 3 * n) + 0.6 * np.cos(2 * np.pi * 7 * n), basefmt=" ")
    axes[0].set_title("а) сигнал 3 Гц + 7 Гц і його відліки з fD = 20 Гц", fontsize=10)
    axes[0].set_xlabel("t, с")
    for ax, fs, title in [(axes[1], 20, "б) спектр дискретного сигналу, fD = 20 Гц ≥ 2·7 Гц: копії не перекриваються"),
                          (axes[2], 12, "в) fD = 12 Гц < 2·7 Гц: копія 7 Гц лягає на 5 Гц (накладання спектрів)")]:
        k = np.arange(0, 4 * fs)
        x = np.cos(2 * np.pi * 3 * k / fs) + 0.6 * np.cos(2 * np.pi * 7 * k / fs)
        ax.plot(f, dtft(x, fs, f), color="tab:blue", lw=1)
        for m in range(-2, 3):
            ax.axvline(m * fs, color="gray", lw=0.6, ls="--")
        ax.set_xlim(-45, 45)
        ax.set_title(title, fontsize=10)
        ax.set_xlabel("f, Гц")
    fig.tight_layout()
    fig.savefig(FIG / "spectrum.png", dpi=200)
    plt.close(fig)


def mexh(t):
    return (1 - t ** 2) * np.exp(-t ** 2 / 2)


def wavelet_figure():
    fs = 2000
    t = np.arange(0, 3, 1 / fs)
    s = np.where(t < 1, np.sin(2 * np.pi * 5 * t), 0) + np.where((t >= 1) & (t < 2), np.sin(2 * np.pi * 25 * t), 0) \
        + np.where(t >= 2, np.sin(2 * np.pi * 5 * t) + np.sin(2 * np.pi * 50 * t), 0)
    scales = np.geomspace(0.0035, 0.08, 90)
    rows = []
    for a in scales:
        tk = np.arange(-5 * a, 5 * a, 1 / fs)
        rows.append(np.abs(np.convolve(s, mexh(tk / a), mode="same")) / np.sqrt(a) / fs)
    fig, axes = plt.subplots(2, 1, figsize=(7.2, 4.8), sharex=True)
    axes[0].plot(t, s, color="black", lw=0.6)
    axes[0].set_title("а) нестаціонарний сигнал: 5 Гц → 25 Гц → 5 Гц + 50 Гц", fontsize=10)
    axes[1].pcolormesh(t, 0.25 / scales, np.array(rows), shading="auto", cmap="viridis")
    axes[1].set_yscale("log")
    axes[1].minorticks_off()
    axes[1].set_yticks([5, 10, 25, 50], ["5", "10", "25", "50"])
    axes[1].set_ylabel("≈ 0,25 / a, Гц")
    axes[1].set_xlabel("зсув b, с")
    axes[1].set_title("б) модуль вейвлет-перетворення з «мексиканським капелюхом»", fontsize=10)
    fig.tight_layout()
    fig.savefig(FIG / "wavelet.png", dpi=200)
    plt.close(fig)


def zone_plate_figure():
    y, x = np.mgrid[-256:256, -256:256] + 0.5
    img = Image.fromarray(np.round(127.5 + 127.5 * np.cos(np.pi * (x ** 2 + y ** 2) / 512)).astype(np.uint8))
    panels = [("оригінал 512×512", img)]
    for name, m in [("найближчий сусід ÷4", Image.NEAREST), ("білінійний ÷4", Image.BILINEAR), ("бікубічний ÷4", Image.BICUBIC)]:
        panels.append((name, img.resize((128, 128), m)))
    fig, axes = plt.subplots(1, 4, figsize=(7.2, 2.2))
    for ax, (title, im) in zip(axes, panels):
        ax.imshow(im, cmap="gray", vmin=0, vmax=255, interpolation="nearest" if im.size[0] < 512 else "antialiased")
        ax.set_title(title, fontsize=8)
        ax.axis("off")
    fig.tight_layout()
    fig.savefig(FIG / "zone_plate.png", dpi=320)
    plt.close(fig)


def formats_figure():
    names = ["BMP", "PNG", "TIFF", "JPEG 95", "JPEG 50", "JPEG 10"]
    h = [7.7257, 7.7257, 7.7257, 7.7288, 7.6269, 6.6000]
    bpp = [8.004, 4.512, 8.000, 2.911, 0.953, 0.268]
    x = np.arange(len(names))
    fig, ax = plt.subplots(figsize=(7.2, 2.8))
    ax.bar(x - 0.2, h, 0.4, label="ентропія гістограми, біт/піксель", color="#4c72b0")
    ax.bar(x + 0.2, bpp, 0.4, label="фактично в файлі, біт/піксель", color="#dd8452")
    ax.set_xticks(x, names)
    ax.legend(fontsize=9, loc="upper right")
    ax.set_ylim(0, 10)
    fig.tight_layout()
    fig.savefig(FIG / "formats.png", dpi=200)
    plt.close(fig)


LAB3 = {"x1": (.15, "110"), "x2": (.10, "000"), "x3": (.12, "010"), "x4": (.07, "1011"), "x5": (.13, "100"),
        "x6": (.12, "011"), "x7": (.03, "10100"), "x8": (.03, "10101"), "x9": (.15, "111"), "x10": (.10, "001")}


def huffman_tree_figure():
    leaves = sorted(LAB3.items(), key=lambda kv: kv[1][1])
    x_of = {code: i for i, (_, (_, code)) in enumerate(leaves)}
    fig, ax = plt.subplots(figsize=(7.2, 3.3))
    ax.axis("off")

    def draw(prefix):
        inside = [(n, p, c) for n, (p, c) in LAB3.items() if c.startswith(prefix)]
        if len(inside) == 1:
            n, p, c = inside[0]
            x = x_of[c]
            ax.text(x, -len(c), f"{n}\n{p:.2f}\n{c}", ha="center", va="top", fontsize=8,
                    bbox=dict(boxstyle="round", fc="#eef3fb", ec="black"))
            return x
        xs = [draw(prefix + b) for b in "01"]
        x, y = sum(xs) / 2, -len(prefix)
        for b, xc in zip("01", xs):
            child = [c for _, (_, c) in LAB3.items() if c.startswith(prefix + b)]
            yc = -len(child[0]) if len(child) == 1 else y - 1
            ax.plot([x, xc], [y, yc], color="gray", lw=1, zorder=0)
            ax.text((x + xc) / 2, (y + yc) / 2, b, color="tab:red", fontsize=8, ha="center", va="bottom")
        ax.text(x, y, f"{sum(p for _, p, _ in inside):.2f}", ha="center", va="center", fontsize=8,
                bbox=dict(boxstyle="circle", fc="white", ec="black"))
        return x

    draw("")
    ax.set_xlim(-0.7, len(leaves) - 0.3)
    ax.set_ylim(-6.3, 0.5)
    fig.savefig(FIG / "huffman_tree.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def gf_mul(a, b, poly=0b1011, m=3):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> m:
            a ^= poly
    return r


def part4_gf():
    print("GF(8), x^3+x+1, множення:")
    for a in range(8):
        print(" ", a, [gf_mul(a, b) for b in range(8)])
    print("5*7 =", gf_mul(5, 7), " 5+3 =", 5 ^ 3)
    alpha = [1]
    for _ in range(6):
        alpha.append(gf_mul(alpha[-1], 2))
    print("степені альфа:", alpha)
    a, b = [2, 9, 8], [7, 6]
    r = [0] * 4
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] ^= gf_mul(x, y, 0b10011, 4)
    print("GF(16), x^4+x+1: (2x^2+9x+8)(7x+6) =", r, " 2*7 =", gf_mul(2, 7, 0b10011, 4), " 9*6 =", gf_mul(9, 6, 0b10011, 4))
    return alpha


def poly_mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] ^= gf_mul(a, b)
    return r


def poly_mod(num, den):
    num = num[:]
    for i in range(len(num) - len(den) + 1):
        c = num[i]
        if c:
            for j, d in enumerate(den):
                num[i + j] ^= gf_mul(d, c)
    return num[-(len(den) - 1):]


def part4_rs(alpha):
    g = [1]
    for i in range(1, 5):
        g = poly_mul(g, [1, alpha[i]])
    print("g(x) RS(7,3), старші степені першими:", g)
    msg = [0, 4, 6]
    parity = poly_mod(msg + [0] * 4, g)
    code = msg + parity
    print("код [0 4 6] ->", code)
    book = []
    for m in product(range(8), repeat=3):
        book.append(list(m) + poly_mod(list(m) + [0] * 4, g))
    dmin = min(sum(a != b for a, b in zip(book[0], c)) for c in book[1:])
    print("кодових слів", len(book), "d_min", dmin)
    bad = code[:]
    bad[1] ^= 5
    bad[5] ^= 3
    best = min(book, key=lambda c: sum(a != b for a, b in zip(c, bad)))
    print("з двома помилками", bad, "-> найближче", best, "відстань", sum(a != b for a, b in zip(best, bad)))


def part3_cdma():
    h = np.array([[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]])
    a, b = 1, -1
    s = a * h[1] + b * h[2]
    print("CDMA: сума", s, "кореляція з W1", s @ h[1] / 4, "з W2", s @ h[2] / 4, "з W3", s @ h[3] / 4)
    print("GPS: виграш обробки C/A", 1.023e6 / 50, "дБ", round(10 * math.log10(1.023e6 / 50), 1),
          "світло за 1 нс, м", 0.2998)


def part5():
    print("Wi-Fi 20 МГц, 25 дБ:", round(20e6 * math.log2(1 + 10 ** 2.5) / 1e6, 1), "Мбіт/с")
    print("1 Мбіт/с при 10 дБ: W >=", round(1e6 / math.log2(11) / 1e3, 1), "кГц; при 0 дБ:", 1e6 / 1 / 1e3, "кГц")
    print("Вояджер: (25.4/0.7)^2 =", round((25.4 / 0.7) ** 2), " 115200/160 =", 115200 / 160)
    print("CD", 44100 * 16 * 2 / 1000, "кбіт/с; /128 =", round(44100 * 16 * 2 / 128000, 1))
    raw = 1920 * 1080 * 24 * 25
    print("відео 1080p25 сирий", raw / 1e9, "Гбіт/с; /5 Мбіт/с =", round(raw / 5e6))


def part6():
    n, a, ka, kb = 47, 5, 18, 11
    ya, yb = pow(a, ka, n), pow(a, kb, n)
    print("DH: YA", ya, "YB", yb, "K", pow(yb, ka, n), pow(ya, kb, n))
    p, q, e = 11, 23, 3
    nn, phi = p * q, (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    m = 18
    c = pow(m, e, nn)
    print("RSA: n", nn, "phi", phi, "e", e, "d", d, "M", m, "C", c, "M'", pow(c, d, nn))
    h = 42
    sig = pow(h, d, nn)
    print("підпис відбитка 42:", sig, "перевірка", pow(sig, e, nn))


def bb84(n, eve, rng):
    alice_bits = [rng.randint(0, 1) for _ in range(n)]
    alice_bases = [rng.choice("+x") for _ in range(n)]
    bob_bases = [rng.choice("+x") for _ in range(n)]
    bob_bits = []
    for bit, ab, bb in zip(alice_bits, alice_bases, bob_bases):
        base, val = ab, bit
        if eve:
            eb = rng.choice("+x")
            if eb != base:
                val = rng.randint(0, 1)
            base = eb
        bob_bits.append(val if bb == base else rng.randint(0, 1))
    return alice_bits, alice_bases, bob_bases, bob_bits


def part7():
    rng = random.Random(18)
    ab, aba, bba, bb = bb84(12, False, rng)
    print("BB84, 12 фотонів без перехоплення:")
    print("  біти Аліси ", "".join(map(str, ab)))
    print("  базиси Аліси", "".join(aba))
    print("  базиси Боба ", "".join(bba))
    print("  біти Боба   ", "".join(map(str, bb)))
    keep = [i for i in range(12) if aba[i] == bba[i]]
    print("  збіг базисів", [i + 1 for i in keep], "ключ", "".join(str(ab[i]) for i in keep))
    for eve in (False, True):
        a, x, y, b = bb84(20000, eve, random.Random(18))
        kept = [i for i in range(20000) if x[i] == y[i]]
        err = sum(a[i] != b[i] for i in kept) / len(kept)
        print("  20000 фотонів, Єва" if eve else "  20000 фотонів, без Єви", "лишилось", len(kept), "помилок", round(100 * err, 1), "%")


if __name__ == "__main__":
    part1()
    system_figure()
    spectrum_figure()
    wavelet_figure()
    zone_plate_figure()
    formats_figure()
    huffman_tree_figure()
    alpha = part4_gf()
    part4_rs(alpha)
    part3_cdma()
    part5()
    part6()
    part7()
