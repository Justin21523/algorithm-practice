"""
矩陣乘法（Matrix Multiplication）

本模組展示矩陣乘法的各種實作：
1. 標準演算法（Naive Algorithm）：O(n³)
2. 分治法版本（Divide and Conquer）：O(n³)
3. Strassen 演算法：O(n^2.807)
4. 混合策略（Hybrid）

學習重點：
1. 理解標準矩陣乘法的複雜度
2. 理解 Strassen 如何用 7 次乘法取代 8 次
3. 分析不同方法的實際效能
"""

import random
import time
import math
from typing import List, Tuple

# 類型別名
Matrix = List[List[float]]


# ============================================================
# 矩陣工具函數
# ============================================================

def create_matrix(n: int, random_fill: bool = False,
                  min_val: int = 0, max_val: int = 10) -> Matrix:
    """建立 n × n 矩陣"""
    if random_fill:
        return [[random.randint(min_val, max_val) for _ in range(n)]
                for _ in range(n)]
    else:
        return [[0] * n for _ in range(n)]


def print_matrix(M: Matrix, name: str = "Matrix") -> None:
    """印出矩陣"""
    print(f"{name}:")
    for row in M:
        print("  [" + ", ".join(f"{x:6.1f}" for x in row) + "]")


def matrices_equal(A: Matrix, B: Matrix, tolerance: float = 1e-9) -> bool:
    """檢查兩矩陣是否相等（考慮浮點誤差）"""
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return False
    for i in range(len(A)):
        for j in range(len(A[0])):
            if abs(A[i][j] - B[i][j]) > tolerance:
                return False
    return True


def matrix_add(A: Matrix, B: Matrix) -> Matrix:
    """矩陣加法：C = A + B"""
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]


def matrix_subtract(A: Matrix, B: Matrix) -> Matrix:
    """矩陣減法：C = A - B"""
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]


# ============================================================
# 標準矩陣乘法（Naive Algorithm）
# ============================================================

def matrix_multiply_naive(A: Matrix, B: Matrix) -> Matrix:
    """
    標準矩陣乘法

    時間複雜度：O(n³)
    空間複雜度：O(n²)

    C[i][j] = Σ A[i][k] × B[k][j]  for k = 0 to n-1
    """
    n = len(A)
    C = [[0] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]

    return C


# ============================================================
# 分治法矩陣乘法（仍是 O(n³)）
# ============================================================

def split_matrix(M: Matrix) -> Tuple[Matrix, Matrix, Matrix, Matrix]:
    """將矩陣分割成四個子矩陣"""
    n = len(M)
    mid = n // 2

    M11 = [[M[i][j] for j in range(mid)] for i in range(mid)]
    M12 = [[M[i][j] for j in range(mid, n)] for i in range(mid)]
    M21 = [[M[i][j] for j in range(mid)] for i in range(mid, n)]
    M22 = [[M[i][j] for j in range(mid, n)] for i in range(mid, n)]

    return M11, M12, M21, M22


def combine_matrix(M11: Matrix, M12: Matrix,
                   M21: Matrix, M22: Matrix) -> Matrix:
    """將四個子矩陣合併成一個矩陣"""
    n = len(M11) * 2
    mid = n // 2
    M = [[0] * n for _ in range(n)]

    for i in range(mid):
        for j in range(mid):
            M[i][j] = M11[i][j]
            M[i][j + mid] = M12[i][j]
            M[i + mid][j] = M21[i][j]
            M[i + mid][j + mid] = M22[i][j]

    return M


def matrix_multiply_divide_conquer(A: Matrix, B: Matrix) -> Matrix:
    """
    分治法矩陣乘法

    遞迴式：T(n) = 8T(n/2) + Θ(n²)
    時間複雜度：O(n³)（與標準方法相同！）

    分割：
    A = [A11 A12]    B = [B11 B12]
        [A21 A22]        [B21 B22]

    C11 = A11×B11 + A12×B21
    C12 = A11×B12 + A12×B22
    C21 = A21×B11 + A22×B21
    C22 = A21×B12 + A22×B22
    """
    n = len(A)

    # 基本情況
    if n == 1:
        return [[A[0][0] * B[0][0]]]

    # 分割矩陣
    A11, A12, A21, A22 = split_matrix(A)
    B11, B12, B21, B22 = split_matrix(B)

    # 8 次遞迴乘法
    C11 = matrix_add(
        matrix_multiply_divide_conquer(A11, B11),
        matrix_multiply_divide_conquer(A12, B21)
    )
    C12 = matrix_add(
        matrix_multiply_divide_conquer(A11, B12),
        matrix_multiply_divide_conquer(A12, B22)
    )
    C21 = matrix_add(
        matrix_multiply_divide_conquer(A21, B11),
        matrix_multiply_divide_conquer(A22, B21)
    )
    C22 = matrix_add(
        matrix_multiply_divide_conquer(A21, B12),
        matrix_multiply_divide_conquer(A22, B22)
    )

    # 合併結果
    return combine_matrix(C11, C12, C21, C22)


# ============================================================
# Strassen 演算法
# ============================================================

def strassen(A: Matrix, B: Matrix) -> Matrix:
    """
    Strassen 矩陣乘法

    核心思想：用 7 次乘法取代 8 次乘法
    代價：更多的加法運算

    遞迴式：T(n) = 7T(n/2) + Θ(n²)
    時間複雜度：O(n^log₂7) ≈ O(n^2.807)

    七個輔助矩陣：
    M1 = (A11 + A22) × (B11 + B22)
    M2 = (A21 + A22) × B11
    M3 = A11 × (B12 - B22)
    M4 = A22 × (B21 - B11)
    M5 = (A11 + A12) × B22
    M6 = (A21 - A11) × (B11 + B12)
    M7 = (A12 - A22) × (B21 + B22)

    結果：
    C11 = M1 + M4 - M5 + M7
    C12 = M3 + M5
    C21 = M2 + M4
    C22 = M1 - M2 + M3 + M6
    """
    n = len(A)

    # 基本情況
    if n == 1:
        return [[A[0][0] * B[0][0]]]

    # 分割矩陣
    A11, A12, A21, A22 = split_matrix(A)
    B11, B12, B21, B22 = split_matrix(B)

    # 計算七個輔助矩陣（只需 7 次遞迴乘法！）
    M1 = strassen(matrix_add(A11, A22), matrix_add(B11, B22))
    M2 = strassen(matrix_add(A21, A22), B11)
    M3 = strassen(A11, matrix_subtract(B12, B22))
    M4 = strassen(A22, matrix_subtract(B21, B11))
    M5 = strassen(matrix_add(A11, A12), B22)
    M6 = strassen(matrix_subtract(A21, A11), matrix_add(B11, B12))
    M7 = strassen(matrix_subtract(A12, A22), matrix_add(B21, B22))

    # 計算結果子矩陣
    # C11 = M1 + M4 - M5 + M7
    C11 = matrix_add(matrix_subtract(matrix_add(M1, M4), M5), M7)
    # C12 = M3 + M5
    C12 = matrix_add(M3, M5)
    # C21 = M2 + M4
    C21 = matrix_add(M2, M4)
    # C22 = M1 - M2 + M3 + M6
    C22 = matrix_add(matrix_add(matrix_subtract(M1, M2), M3), M6)

    # 合併結果
    return combine_matrix(C11, C12, C21, C22)


# ============================================================
# 混合策略 Strassen（實務版本）
# ============================================================

def strassen_hybrid(A: Matrix, B: Matrix, crossover: int = 64) -> Matrix:
    """
    混合策略 Strassen

    小矩陣使用標準演算法，大矩陣使用 Strassen
    crossover：切換點，小於此值用標準演算法
    """
    n = len(A)

    # 小矩陣用標準演算法
    if n <= crossover:
        return matrix_multiply_naive(A, B)

    # 處理非 2 的冪次
    # 先 padding 到 2 的冪次
    if n & (n - 1) != 0:  # 不是 2 的冪次
        new_n = 1 << (n - 1).bit_length()  # 下一個 2 的冪次
        A_padded = [[0] * new_n for _ in range(new_n)]
        B_padded = [[0] * new_n for _ in range(new_n)]
        for i in range(n):
            for j in range(n):
                A_padded[i][j] = A[i][j]
                B_padded[i][j] = B[i][j]
        C_padded = strassen_hybrid(A_padded, B_padded, crossover)
        return [[C_padded[i][j] for j in range(n)] for i in range(n)]

    # 分割矩陣
    A11, A12, A21, A22 = split_matrix(A)
    B11, B12, B21, B22 = split_matrix(B)

    # 7 次遞迴乘法
    M1 = strassen_hybrid(matrix_add(A11, A22), matrix_add(B11, B22), crossover)
    M2 = strassen_hybrid(matrix_add(A21, A22), B11, crossover)
    M3 = strassen_hybrid(A11, matrix_subtract(B12, B22), crossover)
    M4 = strassen_hybrid(A22, matrix_subtract(B21, B11), crossover)
    M5 = strassen_hybrid(matrix_add(A11, A12), B22, crossover)
    M6 = strassen_hybrid(matrix_subtract(A21, A11), matrix_add(B11, B12), crossover)
    M7 = strassen_hybrid(matrix_subtract(A12, A22), matrix_add(B21, B22), crossover)

    C11 = matrix_add(matrix_subtract(matrix_add(M1, M4), M5), M7)
    C12 = matrix_add(M3, M5)
    C21 = matrix_add(M2, M4)
    C22 = matrix_add(matrix_add(matrix_subtract(M1, M2), M3), M6)

    return combine_matrix(C11, C12, C21, C22)


# ============================================================
# 運算次數追蹤
# ============================================================

class OperationCounter:
    """追蹤乘法和加法次數"""
    def __init__(self):
        self.multiplications = 0
        self.additions = 0

    def reset(self):
        self.multiplications = 0
        self.additions = 0

    def multiply(self, a, b):
        self.multiplications += 1
        return a * b

    def add(self, a, b):
        self.additions += 1
        return a + b


def naive_with_count(A: Matrix, B: Matrix, counter: OperationCounter) -> Matrix:
    """帶計數的標準乘法"""
    n = len(A)
    C = [[0] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] = counter.add(C[i][j],
                                      counter.multiply(A[i][k], B[k][j]))

    return C


# ============================================================
# 展示函數
# ============================================================

def demo_basic_multiplication():
    """展示基本矩陣乘法"""
    print("=" * 70)
    print("矩陣乘法基本展示")
    print("=" * 70)

    A = [[1, 2],
         [3, 4]]

    B = [[5, 6],
         [7, 8]]

    print("\n矩陣 A:")
    for row in A:
        print(f"  {row}")

    print("\n矩陣 B:")
    for row in B:
        print(f"  {row}")

    print("\n計算 C = A × B：")
    print("  C[0][0] = 1×5 + 2×7 = 5 + 14 = 19")
    print("  C[0][1] = 1×6 + 2×8 = 6 + 16 = 22")
    print("  C[1][0] = 3×5 + 4×7 = 15 + 28 = 43")
    print("  C[1][1] = 3×6 + 4×8 = 18 + 32 = 50")

    C = matrix_multiply_naive(A, B)
    print("\n結果矩陣 C:")
    for row in C:
        print(f"  {row}")


def demo_strassen_steps():
    """展示 Strassen 演算法步驟"""
    print("\n" + "=" * 70)
    print("Strassen 演算法步驟展示")
    print("=" * 70)

    A = [[1, 2],
         [3, 4]]

    B = [[5, 6],
         [7, 8]]

    print("\n輸入矩陣：")
    print(f"A = {A[0]}")
    print(f"    {A[1]}")
    print(f"B = {B[0]}")
    print(f"    {B[1]}")

    # 分割（2×2 矩陣，每個子矩陣是 1×1）
    A11, A12, A21, A22 = A[0][0], A[0][1], A[1][0], A[1][1]
    B11, B12, B21, B22 = B[0][0], B[0][1], B[1][0], B[1][1]

    print(f"\n分割後：")
    print(f"A11={A11}, A12={A12}, A21={A21}, A22={A22}")
    print(f"B11={B11}, B12={B12}, B21={B21}, B22={B22}")

    # 計算七個輔助值
    print("\n計算七個輔助矩陣（這裡是純量）：")

    M1 = (A11 + A22) * (B11 + B22)
    print(f"M1 = (A11+A22) × (B11+B22) = ({A11}+{A22}) × ({B11}+{B22}) = {A11+A22} × {B11+B22} = {M1}")

    M2 = (A21 + A22) * B11
    print(f"M2 = (A21+A22) × B11 = ({A21}+{A22}) × {B11} = {A21+A22} × {B11} = {M2}")

    M3 = A11 * (B12 - B22)
    print(f"M3 = A11 × (B12-B22) = {A11} × ({B12}-{B22}) = {A11} × {B12-B22} = {M3}")

    M4 = A22 * (B21 - B11)
    print(f"M4 = A22 × (B21-B11) = {A22} × ({B21}-{B11}) = {A22} × {B21-B11} = {M4}")

    M5 = (A11 + A12) * B22
    print(f"M5 = (A11+A12) × B22 = ({A11}+{A12}) × {B22} = {A11+A12} × {B22} = {M5}")

    M6 = (A21 - A11) * (B11 + B12)
    print(f"M6 = (A21-A11) × (B11+B12) = ({A21}-{A11}) × ({B11}+{B12}) = {A21-A11} × {B11+B12} = {M6}")

    M7 = (A12 - A22) * (B21 + B22)
    print(f"M7 = (A12-A22) × (B21+B22) = ({A12}-{A22}) × ({B21}+{B22}) = {A12-A22} × {B21+B22} = {M7}")

    print("\n計算結果矩陣：")

    C11 = M1 + M4 - M5 + M7
    print(f"C11 = M1 + M4 - M5 + M7 = {M1} + {M4} - {M5} + {M7} = {C11}")

    C12 = M3 + M5
    print(f"C12 = M3 + M5 = {M3} + {M5} = {C12}")

    C21 = M2 + M4
    print(f"C21 = M2 + M4 = {M2} + {M4} = {C21}")

    C22 = M1 - M2 + M3 + M6
    print(f"C22 = M1 - M2 + M3 + M6 = {M1} - {M2} + {M3} + {M6} = {C22}")

    print(f"\n結果：C = [{C11}, {C12}]")
    print(f"          [{C21}, {C22}]")

    print("\n乘法次數：7（而非標準的 8 次）")


def demo_correctness_verification():
    """驗證各演算法的正確性"""
    print("\n" + "=" * 70)
    print("演算法正確性驗證")
    print("=" * 70)

    for n in [2, 4, 8, 16]:
        A = create_matrix(n, random_fill=True)
        B = create_matrix(n, random_fill=True)

        C_naive = matrix_multiply_naive(A, B)
        C_dc = matrix_multiply_divide_conquer(A, B)
        C_strassen = strassen(A, B)

        dc_correct = matrices_equal(C_naive, C_dc)
        strassen_correct = matrices_equal(C_naive, C_strassen)

        print(f"n = {n:2}: 分治法 {'✓' if dc_correct else '✗'}, "
              f"Strassen {'✓' if strassen_correct else '✗'}")


def demo_operation_count():
    """比較運算次數"""
    print("\n" + "=" * 70)
    print("運算次數分析")
    print("=" * 70)

    print("\n理論分析：")
    print("  標準演算法：n³ 次乘法，n³-n² 次加法")
    print("  Strassen：用 7 次子問題乘法取代 8 次")

    print("\n運算次數比較（標準演算法）：")
    print("-" * 50)
    print(f"{'n':^6} {'乘法次數':^12} {'加法次數':^12} {'總計':^12}")
    print("-" * 50)

    counter = OperationCounter()

    for n in [2, 4, 8, 16]:
        A = create_matrix(n, random_fill=True)
        B = create_matrix(n, random_fill=True)

        counter.reset()
        naive_with_count(A, B, counter)

        theoretical_mult = n ** 3
        theoretical_add = n ** 3 - n ** 2

        print(f"{n:^6} {counter.multiplications:^12} "
              f"{counter.additions:^12} "
              f"{counter.multiplications + counter.additions:^12}")
        print(f"{'':^6} (理論: {theoretical_mult:^6}) "
              f"(理論: {theoretical_add:^6})")

    print("-" * 50)


def demo_complexity_comparison():
    """複雜度比較"""
    print("\n" + "=" * 70)
    print("漸進複雜度比較")
    print("=" * 70)

    print("\n理論複雜度：")
    print("  標準演算法：O(n³)")
    print("  分治法（8 次乘法）：O(n³)")
    print("  Strassen（7 次乘法）：O(n^2.807)")

    print("\nn³ vs n^2.807 的比較：")
    print("-" * 50)
    print(f"{'n':^8} {'n³':^15} {'n^2.807':^15} {'比值':^10}")
    print("-" * 50)

    log2_7 = math.log2(7)  # ≈ 2.807

    for n in [16, 32, 64, 128, 256, 512, 1024]:
        cubic = n ** 3
        strassen = n ** log2_7
        ratio = cubic / strassen

        print(f"{n:^8} {cubic:^15.0f} {strassen:^15.0f} {ratio:^10.2f}")

    print("-" * 50)
    print(f"說明：n^2.807 ≈ n^{log2_7:.4f} = n^(log₂7)")


def demo_performance_comparison():
    """實際效能比較"""
    print("\n" + "=" * 70)
    print("實際效能比較")
    print("=" * 70)

    print("\n注意：Python 執行較慢，主要觀察相對趨勢")
    print("-" * 70)

    algorithms = [
        ("標準演算法", matrix_multiply_naive),
        ("分治法", matrix_multiply_divide_conquer),
        ("Strassen", strassen),
    ]

    # 先用小矩陣測試
    sizes = [4, 8, 16, 32]

    header = f"{'n':^6}"
    for name, _ in algorithms:
        header += f" {name:^15}"
    print(header)
    print("-" * 70)

    for n in sizes:
        A = create_matrix(n, random_fill=True)
        B = create_matrix(n, random_fill=True)

        row = f"{n:^6}"

        for name, algo in algorithms:
            start = time.perf_counter()
            result = algo(A, B)
            elapsed = time.perf_counter() - start
            row += f" {elapsed*1000:^15.3f}"

        print(row)

    print("-" * 70)
    print("單位：毫秒 (ms)")

    print("\n較大矩陣測試（標準 vs 混合 Strassen）：")
    print("-" * 50)

    for n in [64, 128]:
        A = create_matrix(n, random_fill=True)
        B = create_matrix(n, random_fill=True)

        start = time.perf_counter()
        C1 = matrix_multiply_naive(A, B)
        time_naive = time.perf_counter() - start

        start = time.perf_counter()
        C2 = strassen_hybrid(A, B, crossover=32)
        time_hybrid = time.perf_counter() - start

        print(f"n = {n}: 標準 = {time_naive*1000:.1f} ms, "
              f"混合Strassen = {time_hybrid*1000:.1f} ms, "
              f"比值 = {time_naive/time_hybrid:.2f}")


def demo_crossover_analysis():
    """分析最佳切換點"""
    print("\n" + "=" * 70)
    print("Crossover Point 分析")
    print("=" * 70)

    print("\n不同切換點的效能（n=128）：")
    print("-" * 50)

    n = 128
    A = create_matrix(n, random_fill=True)
    B = create_matrix(n, random_fill=True)

    # 測試不同的切換點
    crossovers = [8, 16, 32, 64, 128]

    for cross in crossovers:
        start = time.perf_counter()
        C = strassen_hybrid(A, B, crossover=cross)
        elapsed = time.perf_counter() - start

        print(f"crossover = {cross:3}: {elapsed*1000:.2f} ms")

    print("-" * 50)
    print("結論：切換點需要根據實際環境調整")
    print("      Python 中因為解譯開銷大，切換點通常較高")


def demo_why_strassen_matters():
    """解釋 Strassen 的重要性"""
    print("\n" + "=" * 70)
    print("為何 Strassen 演算法重要？")
    print("=" * 70)

    explanation = """
【歷史意義】
- 1969 年 Volker Strassen 發表
- 首次證明矩陣乘法可以快於 O(n³)
- 打破了「顯然」的複雜度下界

【核心創新】
- 觀察到可以用「額外加法」換取「減少乘法」
- 7 次乘法 + 18 次加法 < 8 次乘法 + 4 次加法
- 因為乘法的遞迴成本更高

【啟發後續研究】
- 1978: Pan - O(n^2.795)
- 1981: Strassen - O(n^2.48)
- 1987: Coppersmith-Winograd - O(n^2.376)
- 2020: 目前最佳 - O(n^2.3728...)

【理論問題】
- 矩陣乘法的真正複雜度是什麼？
- 下界：Ω(n²)（至少要讀/寫所有元素）
- 猜想：可能是 O(n² × polylog(n))

【實務應用】
- 超大矩陣（如深度學習中）
- 通常使用混合策略
- 現代實作考慮 cache、並行等因素
"""
    print(explanation)


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    # 基本矩陣乘法
    demo_basic_multiplication()

    # Strassen 步驟展示
    demo_strassen_steps()

    # 正確性驗證
    demo_correctness_verification()

    # 運算次數分析
    demo_operation_count()

    # 複雜度比較
    demo_complexity_comparison()

    # 效能比較
    demo_performance_comparison()

    # Crossover 分析
    demo_crossover_analysis()

    # Strassen 的重要性
    demo_why_strassen_matters()
