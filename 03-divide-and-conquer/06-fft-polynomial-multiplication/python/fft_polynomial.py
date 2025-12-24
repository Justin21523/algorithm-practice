"""
FFT 多項式乘法（FFT Polynomial Multiplication）

本模組展示 FFT 的原理與實作：
1. 多項式乘法的暴力法
2. FFT（快速傅立葉變換）
3. IFFT（逆快速傅立葉變換）
4. FFT 多項式乘法
5. 應用：大整數乘法

學習重點：
1. 理解係數表示與點值表示的轉換
2. 理解單位根的性質
3. 掌握分治策略如何達到 O(n log n)
"""

import cmath
import math
import time
from typing import List, Tuple


# ============================================================
# 基本多項式運算
# ============================================================

def multiply_polynomials_naive(A: List[float], B: List[float]) -> List[float]:
    """
    暴力法多項式乘法

    A(x) × B(x) = C(x)

    時間複雜度：O(n²)
    """
    if not A or not B:
        return []

    n = len(A) + len(B) - 1
    C = [0.0] * n

    for i in range(len(A)):
        for j in range(len(B)):
            C[i + j] += A[i] * B[j]

    return C


def evaluate_polynomial(coeffs: List[float], x: complex) -> complex:
    """
    使用 Horner's method 計算多項式在 x 處的值

    P(x) = a₀ + a₁x + a₂x² + ... + aₙ₋₁xⁿ⁻¹
    """
    result = 0
    for coeff in reversed(coeffs):
        result = result * x + coeff
    return result


# ============================================================
# 單位根
# ============================================================

def get_nth_root_of_unity(n: int, k: int = 1) -> complex:
    """
    計算第 k 個 n 次單位根

    ωₙᵏ = e^(2πik/n) = cos(2πk/n) + i·sin(2πk/n)
    """
    angle = 2 * math.pi * k / n
    return complex(math.cos(angle), math.sin(angle))


def visualize_roots_of_unity(n: int) -> None:
    """視覺化 n 次單位根（文字版）"""
    print(f"\n{n} 次單位根 (n-th roots of unity):")
    print("-" * 50)

    for k in range(n):
        omega = get_nth_root_of_unity(n, k)
        print(f"  ω_{n}^{k} = {omega.real:7.4f} + {omega.imag:7.4f}i")

    print(f"\n性質驗證：")
    omega = get_nth_root_of_unity(n)
    omega_n = omega ** n
    print(f"  ω_{n}^{n} = {omega_n.real:.4f} + {omega_n.imag:.4f}i ≈ 1")


# ============================================================
# FFT 遞迴版本
# ============================================================

def fft_recursive(A: List[complex], inverse: bool = False) -> List[complex]:
    """
    快速傅立葉變換（遞迴版本）

    將係數表示轉換為點值表示
    inverse=True 時執行逆變換

    時間複雜度：O(n log n)

    核心思想：
    A(x) = A_even(x²) + x·A_odd(x²)
    """
    n = len(A)

    # 基本情況
    if n == 1:
        return A

    # 計算單位根
    angle = 2 * math.pi / n
    if inverse:
        angle = -angle
    omega = complex(math.cos(angle), math.sin(angle))

    # 分離奇偶項
    A_even = [A[i] for i in range(0, n, 2)]
    A_odd = [A[i] for i in range(1, n, 2)]

    # 遞迴計算
    y_even = fft_recursive(A_even, inverse)
    y_odd = fft_recursive(A_odd, inverse)

    # 合併結果（蝴蝶運算）
    y = [0] * n
    w = 1  # ω⁰ = 1

    for k in range(n // 2):
        # 利用對稱性：一次計算兩個值
        y[k] = y_even[k] + w * y_odd[k]
        y[k + n // 2] = y_even[k] - w * y_odd[k]
        w *= omega

    return y


def ifft_recursive(y: List[complex]) -> List[complex]:
    """
    逆快速傅立葉變換

    將點值表示轉回係數表示
    """
    n = len(y)
    result = fft_recursive(y, inverse=True)
    return [x / n for x in result]


# ============================================================
# FFT 迭代版本（更高效）
# ============================================================

def bit_reverse(x: int, bits: int) -> int:
    """位元反轉"""
    result = 0
    for i in range(bits):
        if x & (1 << i):
            result |= 1 << (bits - 1 - i)
    return result


def fft_iterative(A: List[complex], inverse: bool = False) -> List[complex]:
    """
    快速傅立葉變換（迭代版本）

    使用位元反轉和蝴蝶運算
    避免遞迴開銷，更適合實際應用
    """
    n = len(A)
    bits = n.bit_length() - 1

    # 複製輸入
    A = A.copy()

    # 位元反轉重排
    for i in range(n):
        j = bit_reverse(i, bits)
        if i < j:
            A[i], A[j] = A[j], A[i]

    # 蝴蝶運算
    length = 2
    while length <= n:
        angle = 2 * math.pi / length
        if inverse:
            angle = -angle
        wlen = complex(math.cos(angle), math.sin(angle))

        for i in range(0, n, length):
            w = complex(1, 0)
            for j in range(length // 2):
                u = A[i + j]
                v = A[i + j + length // 2] * w
                A[i + j] = u + v
                A[i + j + length // 2] = u - v
                w *= wlen

        length *= 2

    if inverse:
        A = [x / n for x in A]

    return A


# ============================================================
# FFT 多項式乘法
# ============================================================

def next_power_of_2(n: int) -> int:
    """找到大於等於 n 的最小 2 的冪次"""
    if n <= 1:
        return 1
    return 1 << (n - 1).bit_length()


def multiply_polynomials_fft(A: List[float], B: List[float]) -> List[float]:
    """
    使用 FFT 的多項式乘法

    步驟：
    1. Padding 到 2 的冪次
    2. FFT 轉換 A 和 B
    3. 逐點相乘
    4. IFFT 轉回係數

    時間複雜度：O(n log n)
    """
    if not A or not B:
        return []

    # 結果多項式的度數
    result_size = len(A) + len(B) - 1

    # Padding 到 2 的冪次
    n = next_power_of_2(result_size)

    # 轉換為複數並 padding
    A_padded = [complex(x) for x in A] + [complex(0)] * (n - len(A))
    B_padded = [complex(x) for x in B] + [complex(0)] * (n - len(B))

    # FFT
    A_fft = fft_iterative(A_padded)
    B_fft = fft_iterative(B_padded)

    # 逐點相乘
    C_fft = [A_fft[i] * B_fft[i] for i in range(n)]

    # IFFT
    C = fft_iterative(C_fft, inverse=True)

    # 取實部並四捨五入
    result = [round(c.real) for c in C[:result_size]]

    return result


# ============================================================
# 應用：大整數乘法
# ============================================================

def multiply_large_integers_fft(a: int, b: int) -> int:
    """
    使用 FFT 進行大整數乘法

    將整數視為多項式（以 10 為基底）
    每個位數是一個係數
    """
    if a == 0 or b == 0:
        return 0

    sign = 1
    if a < 0:
        a, sign = -a, -sign
    if b < 0:
        b, sign = -b, -sign

    # 將整數轉為係數陣列（低位在前）
    A = [int(d) for d in str(a)[::-1]]
    B = [int(d) for d in str(b)[::-1]]

    # FFT 乘法
    C = multiply_polynomials_fft(A, B)

    # 處理進位
    carry = 0
    for i in range(len(C)):
        C[i] += carry
        carry = C[i] // 10
        C[i] %= 10

    while carry:
        C.append(carry % 10)
        carry //= 10

    # 移除前導零
    while len(C) > 1 and C[-1] == 0:
        C.pop()

    # 轉回整數
    result = int(''.join(map(str, C[::-1])))

    return sign * result


# ============================================================
# 展示函數
# ============================================================

def demo_polynomial_basics():
    """展示多項式基本概念"""
    print("=" * 70)
    print("多項式乘法基本展示")
    print("=" * 70)

    # 例子：(1 + 2x)(3 + 4x) = 3 + 10x + 8x²
    A = [1, 2]  # 1 + 2x
    B = [3, 4]  # 3 + 4x

    print(f"\nA(x) = 1 + 2x，係數表示：{A}")
    print(f"B(x) = 3 + 4x，係數表示：{B}")

    C = multiply_polynomials_naive(A, B)
    print(f"\nC(x) = A(x) × B(x)")
    print(f"暴力法結果：{C}")
    print(f"意義：{int(C[0])} + {int(C[1])}x + {int(C[2])}x²")

    # 驗證
    print("\n驗證（代入 x=2）：")
    A_val = evaluate_polynomial(A, 2)
    B_val = evaluate_polynomial(B, 2)
    C_val = evaluate_polynomial(C, 2)
    print(f"  A(2) = 1 + 2×2 = {A_val.real:.0f}")
    print(f"  B(2) = 3 + 4×2 = {B_val.real:.0f}")
    print(f"  A(2) × B(2) = {A_val.real:.0f} × {B_val.real:.0f} = {(A_val*B_val).real:.0f}")
    print(f"  C(2) = 3 + 10×2 + 8×4 = {C_val.real:.0f} ✓")


def demo_roots_of_unity():
    """展示單位根"""
    print("\n" + "=" * 70)
    print("n 次單位根展示")
    print("=" * 70)

    for n in [2, 4, 8]:
        visualize_roots_of_unity(n)

    print("\n關鍵性質：")
    print("  1. 折半引理：ω_{2n}^{2k} = ω_n^k")
    print("     例：ω_8² = ω_4")

    omega_8_2 = get_nth_root_of_unity(8, 2)
    omega_4_1 = get_nth_root_of_unity(4, 1)
    print(f"     ω_8² = {omega_8_2.real:.4f} + {omega_8_2.imag:.4f}i")
    print(f"     ω_4  = {omega_4_1.real:.4f} + {omega_4_1.imag:.4f}i ✓")

    print("\n  2. 消去引理：ω_{2n}^{n+k} = -ω_{2n}^k")
    omega_8_5 = get_nth_root_of_unity(8, 5)
    neg_omega_8_1 = -get_nth_root_of_unity(8, 1)
    print(f"     ω_8^5 = {omega_8_5.real:.4f} + {omega_8_5.imag:.4f}i")
    print(f"    -ω_8^1 = {neg_omega_8_1.real:.4f} + {neg_omega_8_1.imag:.4f}i ✓")


def demo_fft_steps():
    """展示 FFT 步驟"""
    print("\n" + "=" * 70)
    print("FFT 步驟展示")
    print("=" * 70)

    A = [1, 2, 3, 4]
    print(f"\n輸入多項式：A(x) = 1 + 2x + 3x² + 4x³")
    print(f"係數：{A}")

    print("\n步驟 1：分離奇偶項")
    A_even = [A[0], A[2]]
    A_odd = [A[1], A[3]]
    print(f"  A_even = [a₀, a₂] = {A_even}")
    print(f"  A_odd  = [a₁, a₃] = {A_odd}")

    print("\n步驟 2：遞迴計算 FFT")
    print("  （對 A_even 和 A_odd 分別進行 FFT）")

    print("\n步驟 3：蝴蝶運算合併")
    print("  y[k] = y_even[k] + ω⁴ᵏ × y_odd[k]")
    print("  y[k + n/2] = y_even[k] - ω⁴ᵏ × y_odd[k]")

    # 執行 FFT
    A_complex = [complex(x) for x in A]
    y = fft_recursive(A_complex)

    print("\nFFT 結果（點值表示）：")
    for i, val in enumerate(y):
        print(f"  y[{i}] = A(ω₄^{i}) = {val.real:.4f} + {val.imag:.4f}i")

    # 驗證
    print("\n驗證（直接代入計算）：")
    for i in range(4):
        omega = get_nth_root_of_unity(4, i)
        val = evaluate_polynomial(A, omega)
        print(f"  A(ω₄^{i}) = {val.real:.4f} + {val.imag:.4f}i")


def demo_fft_polynomial_multiply():
    """展示 FFT 多項式乘法"""
    print("\n" + "=" * 70)
    print("FFT 多項式乘法展示")
    print("=" * 70)

    A = [1, 2, 3]  # 1 + 2x + 3x²
    B = [4, 5]     # 4 + 5x

    print(f"\nA(x) = 1 + 2x + 3x²")
    print(f"B(x) = 4 + 5x")

    print("\n步驟 1：係數表示")
    print(f"  A = {A}")
    print(f"  B = {B}")

    print("\n步驟 2：FFT 轉換")
    n = 4  # 最小的 2 的冪次 >= len(A) + len(B) - 1
    A_padded = A + [0]
    B_padded = B + [0, 0]
    print(f"  Padding 後：A = {A_padded}, B = {B_padded}")

    A_fft = fft_iterative([complex(x) for x in A_padded])
    B_fft = fft_iterative([complex(x) for x in B_padded])
    print(f"  FFT(A) = {[f'{x.real:.2f}+{x.imag:.2f}i' for x in A_fft]}")
    print(f"  FFT(B) = {[f'{x.real:.2f}+{x.imag:.2f}i' for x in B_fft]}")

    print("\n步驟 3：逐點相乘")
    C_fft = [A_fft[i] * B_fft[i] for i in range(n)]
    print(f"  C_fft = {[f'{x.real:.2f}+{x.imag:.2f}i' for x in C_fft]}")

    print("\n步驟 4：IFFT 轉回")
    C = multiply_polynomials_fft(A, B)
    print(f"  C = {C}")
    print(f"  C(x) = {C[0]} + {C[1]}x + {C[2]}x² + {C[3]}x³")

    # 驗證
    C_naive = multiply_polynomials_naive(A, B)
    print(f"\n驗證（暴力法）：{[int(x) for x in C_naive]} ✓")


def demo_correctness():
    """驗證正確性"""
    print("\n" + "=" * 70)
    print("FFT 多項式乘法正確性驗證")
    print("=" * 70)

    import random

    print("\n隨機測試（10 次）：")
    all_correct = True

    for test in range(10):
        n1 = random.randint(5, 20)
        n2 = random.randint(5, 20)

        A = [random.randint(-10, 10) for _ in range(n1)]
        B = [random.randint(-10, 10) for _ in range(n2)]

        C_naive = multiply_polynomials_naive(A, B)
        C_fft = multiply_polynomials_fft(A, B)

        # 比較（考慮浮點誤差）
        correct = all(abs(C_naive[i] - C_fft[i]) < 1e-6
                      for i in range(len(C_naive)))

        if correct:
            print(f"  測試 {test + 1}: 通過 (deg(A)={n1-1}, deg(B)={n2-1})")
        else:
            print(f"  測試 {test + 1}: 失敗！")
            all_correct = False

    if all_correct:
        print("\n所有測試通過！")


def demo_performance():
    """效能比較"""
    print("\n" + "=" * 70)
    print("效能比較：暴力法 vs FFT")
    print("=" * 70)

    print("\n" + "-" * 60)
    print(f"{'n':^8} {'暴力法 (ms)':^15} {'FFT (ms)':^15} {'加速比':^10}")
    print("-" * 60)

    for n in [64, 128, 256, 512, 1024, 2048]:
        import random
        A = [random.random() for _ in range(n)]
        B = [random.random() for _ in range(n)]

        # 暴力法
        start = time.perf_counter()
        multiply_polynomials_naive(A, B)
        time_naive = time.perf_counter() - start

        # FFT
        start = time.perf_counter()
        multiply_polynomials_fft(A, B)
        time_fft = time.perf_counter() - start

        speedup = time_naive / time_fft if time_fft > 0 else float('inf')

        print(f"{n:^8} {time_naive*1000:^15.2f} {time_fft*1000:^15.2f} {speedup:^10.1f}x")

    print("-" * 60)
    print("觀察：FFT 的優勢隨 n 增大而更明顯（O(n²) vs O(n log n)）")


def demo_big_integer_multiply():
    """展示大整數乘法"""
    print("\n" + "=" * 70)
    print("應用：FFT 大整數乘法")
    print("=" * 70)

    test_cases = [
        (123, 456),
        (9999, 9999),
        (12345, 67890),
        (123456789, 987654321),
    ]

    print("\n" + "-" * 50)
    print(f"{'a':^15} {'b':^15} {'FFT 結果':^20}")
    print("-" * 50)

    for a, b in test_cases:
        result = multiply_large_integers_fft(a, b)
        expected = a * b
        status = "✓" if result == expected else "✗"

        print(f"{a:^15} {b:^15} {result:^20} {status}")

    print("-" * 50)


def demo_complexity_analysis():
    """複雜度分析"""
    print("\n" + "=" * 70)
    print("FFT 複雜度分析")
    print("=" * 70)

    analysis = """
【暴力法】
  - 兩層迴圈
  - 時間複雜度：O(n²)

【FFT 方法】
  1. 係數 → 點值（FFT）：O(n log n)
  2. 逐點相乘：O(n)
  3. 點值 → 係數（IFFT）：O(n log n)

  總時間複雜度：O(n log n)

【FFT 遞迴式】
  T(n) = 2T(n/2) + O(n)

  使用主定理：
  - a = 2, b = 2, f(n) = n
  - log₂(2) = 1
  - f(n) = Θ(n¹)
  - Case 2: T(n) = Θ(n log n)

【為何有效？】
  關鍵：選擇 n 次單位根作為求值點

  1. 單位根有特殊的對稱性
  2. 折半引理讓問題規模減半
  3. 消去引理讓合併只需 O(n)

  這就是分治法的精髓：
  「聰明地分割，讓合併變簡單」
"""
    print(analysis)


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    # 多項式基礎
    demo_polynomial_basics()

    # 單位根展示
    demo_roots_of_unity()

    # FFT 步驟
    demo_fft_steps()

    # FFT 多項式乘法
    demo_fft_polynomial_multiply()

    # 正確性驗證
    demo_correctness()

    # 效能比較
    demo_performance()

    # 大整數乘法
    demo_big_integer_multiply()

    # 複雜度分析
    demo_complexity_analysis()
