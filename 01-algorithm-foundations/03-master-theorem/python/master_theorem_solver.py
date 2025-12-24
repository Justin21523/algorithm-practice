"""
主定理求解器（Master Theorem Solver）

本模組提供自動判斷主定理適用情況並計算複雜度的工具。

主定理形式：T(n) = a·T(n/b) + f(n)

學習重點：
1. 計算臨界指數 log_b(a)
2. 比較 f(n) 與 n^(log_b(a)) 的大小關係
3. 正確套用三種情況
"""

import math
from typing import Tuple, Optional
from dataclasses import dataclass
from enum import Enum


class MasterTheoremCase(Enum):
    """主定理的三種情況"""
    CASE_1 = "Case 1: 葉主導（Leaf-Heavy）"
    CASE_2 = "Case 2: 均衡（Balanced）"
    CASE_3 = "Case 3: 根主導（Root-Heavy）"
    NOT_APPLICABLE = "主定理不適用"


@dataclass
class RecurrenceParams:
    """遞迴式參數 T(n) = a·T(n/b) + n^c × log^k(n)"""
    a: float           # 子問題數量（number of subproblems）
    b: float           # 縮小因子（shrinking factor）
    c: float           # f(n) 中 n 的指數（exponent of n in f(n)）
    k: float = 0       # f(n) 中 log n 的指數（exponent of log n in f(n)）

    def __post_init__(self):
        """驗證參數合法性"""
        if self.a < 1:
            raise ValueError("a 必須 >= 1")
        if self.b <= 1:
            raise ValueError("b 必須 > 1")


@dataclass
class MasterTheoremResult:
    """主定理求解結果"""
    case: MasterTheoremCase
    critical_exponent: float  # log_b(a)
    complexity: str          # 時間複雜度表示
    explanation: str         # 解釋


def solve_master_theorem(params: RecurrenceParams) -> MasterTheoremResult:
    """
    使用主定理求解遞迴式

    輸入：RecurrenceParams（a, b, c, k）
    - T(n) = a·T(n/b) + Θ(n^c × log^k(n))

    回傳：MasterTheoremResult（判定結果與複雜度）
    """
    a, b, c, k = params.a, params.b, params.c, params.k

    # 計算臨界指數（critical exponent）
    critical_exp = math.log(a) / math.log(b)  # log_b(a)

    # 比較 c 與 log_b(a)
    # 使用容差處理浮點數比較
    epsilon = 1e-9

    explanation_parts = []
    explanation_parts.append(f"遞迴式：T(n) = {a}T(n/{b}) + Θ(n^{c}" +
                            (f" × log^{k}(n))" if k != 0 else ")"))
    explanation_parts.append(f"臨界指數 log_{b}({a}) = {critical_exp:.4f}")
    explanation_parts.append(f"f(n) = n^{c}" + (f" × log^{k}(n)" if k != 0 else ""))

    # Case 1: f(n) = O(n^(log_b(a) - ε))，即 c < log_b(a)
    if c < critical_exp - epsilon:
        # 檢查是否為多項式差距
        gap = critical_exp - c
        explanation_parts.append(f"c = {c} < log_b(a) = {critical_exp:.4f}")
        explanation_parts.append(f"差距 ε = {gap:.4f} > 0（多項式差距）")
        explanation_parts.append("→ Case 1：葉節點工作量主導")

        complexity = f"Θ(n^{critical_exp:.4f})"
        if abs(critical_exp - round(critical_exp)) < epsilon:
            complexity = f"Θ(n^{int(round(critical_exp))})"

        return MasterTheoremResult(
            case=MasterTheoremCase.CASE_1,
            critical_exponent=critical_exp,
            complexity=complexity,
            explanation="\n".join(explanation_parts)
        )

    # Case 3: f(n) = Ω(n^(log_b(a) + ε))，即 c > log_b(a)
    elif c > critical_exp + epsilon:
        gap = c - critical_exp
        explanation_parts.append(f"c = {c} > log_b(a) = {critical_exp:.4f}")
        explanation_parts.append(f"差距 ε = {gap:.4f} > 0（多項式差距）")
        explanation_parts.append("→ Case 3：根節點工作量主導")
        explanation_parts.append("（假設正則條件成立）")

        if k == 0:
            complexity = f"Θ(n^{c})"
            if abs(c - round(c)) < epsilon:
                complexity = f"Θ(n^{int(round(c))})"
        else:
            complexity = f"Θ(n^{c} × log^{k}(n))"

        return MasterTheoremResult(
            case=MasterTheoremCase.CASE_3,
            critical_exponent=critical_exp,
            complexity=complexity,
            explanation="\n".join(explanation_parts)
        )

    # Case 2: f(n) = Θ(n^(log_b(a)) × log^k(n))
    else:
        explanation_parts.append(f"c = {c} ≈ log_b(a) = {critical_exp:.4f}")
        explanation_parts.append(f"f(n) 中 log 的指數 k = {k}")
        explanation_parts.append("→ Case 2：每層工作量均衡")

        new_k = k + 1
        if abs(critical_exp - round(critical_exp)) < epsilon:
            base = f"n^{int(round(critical_exp))}"
        else:
            base = f"n^{critical_exp:.4f}"

        if new_k == 1:
            complexity = f"Θ({base} × log n)"
        else:
            complexity = f"Θ({base} × log^{new_k}(n))"

        return MasterTheoremResult(
            case=MasterTheoremCase.CASE_2,
            critical_exponent=critical_exp,
            complexity=complexity,
            explanation="\n".join(explanation_parts)
        )


def analyze_recurrence(a: float, b: float, f_n_description: str) -> MasterTheoremResult:
    """
    分析遞迴式（更友善的介面）

    參數：
        a: 子問題數量
        b: 縮小因子
        f_n_description: f(n) 的描述，如 "n", "n^2", "n log n", "1", "log n"

    範例：
        analyze_recurrence(2, 2, "n")      # T(n) = 2T(n/2) + n
        analyze_recurrence(4, 2, "n^2")    # T(n) = 4T(n/2) + n²
        analyze_recurrence(2, 2, "n log n") # T(n) = 2T(n/2) + n log n
    """
    f_n = f_n_description.lower().strip()

    # 解析 f(n) 的形式
    c, k = parse_polynomial(f_n)

    params = RecurrenceParams(a=a, b=b, c=c, k=k)
    return solve_master_theorem(params)


def parse_polynomial(f_n: str) -> Tuple[float, float]:
    """
    解析多項式表示，回傳 (c, k) 其中 f(n) = n^c × log^k(n)

    支援格式：
    - "1" → (0, 0)
    - "n" → (1, 0)
    - "n^2" → (2, 0)
    - "log n" → (0, 1)
    - "n log n" → (1, 1)
    - "n^2 log n" → (2, 1)
    - "n^2 log^2 n" → (2, 2)
    - "sqrt(n)" 或 "n^0.5" → (0.5, 0)
    """
    f_n = f_n.strip().lower()

    if f_n == "1":
        return (0, 0)

    c = 0  # n 的指數
    k = 0  # log n 的指數

    # 檢查 sqrt(n)
    if "sqrt" in f_n:
        c = 0.5
        f_n = f_n.replace("sqrt(n)", "").replace("sqrt n", "")

    # 檢查 n^x
    elif "n^" in f_n:
        import re
        match = re.search(r'n\^([\d.]+)', f_n)
        if match:
            c = float(match.group(1))
            f_n = re.sub(r'n\^[\d.]+', '', f_n)

    elif "n" in f_n:
        c = 1
        f_n = f_n.replace("n", "", 1)

    # 檢查 log^k n
    if "log^" in f_n:
        import re
        match = re.search(r'log\^(\d+)', f_n)
        if match:
            k = float(match.group(1))

    elif "log" in f_n:
        k = 1

    return (c, k)


# ============================================================
# 展示與驗證
# ============================================================

def demo_master_theorem():
    """展示主定理的使用"""
    print("=" * 70)
    print("主定理求解器展示（Master Theorem Solver Demo）")
    print("=" * 70)

    test_cases = [
        # (a, b, f(n), 演算法名稱)
        (2, 2, "n", "Merge Sort"),
        (1, 2, "1", "Binary Search"),
        (9, 3, "n", "某分治演算法"),
        (3, 4, "n log n", "某進階分治"),
        (4, 2, "n^2", "某矩陣演算法"),
        (7, 2, "n^2", "Strassen 矩陣乘法"),
        (8, 2, "n^2", "普通矩陣乘法遞迴"),
        (2, 4, "sqrt(n)", "某特殊分治"),
        (4, 2, "n", "某遍歷演算法"),
        (2, 2, "1", "遍歷完整二元樹"),
    ]

    for a, b, f_n, name in test_cases:
        print(f"\n{'─' * 60}")
        print(f"【{name}】")
        print(f"T(n) = {a}T(n/{b}) + {f_n}")
        print("─" * 60)

        result = analyze_recurrence(a, b, f_n)

        print(result.explanation)
        print(f"\n結論：{result.complexity}")
        print(f"判定：{result.case.value}")


def verify_with_simulation():
    """用實際執行驗證主定理的預測"""
    print("\n" + "=" * 70)
    print("實驗驗證（Experimental Verification）")
    print("=" * 70)

    import time

    # 驗證 Case 2: T(n) = 2T(n/2) + n → O(n log n)
    print("\n【驗證 T(n) = 2T(n/2) + n → O(n log n)】")
    print("-" * 50)

    def merge_sort_work(arr):
        """回傳 Merge Sort 的總工作量"""
        if len(arr) <= 1:
            return 0

        mid = len(arr) // 2
        work = len(arr)  # 合併的工作量 = n

        left_work = merge_sort_work(arr[:mid])
        right_work = merge_sort_work(arr[mid:])

        return work + left_work + right_work

    for n in [100, 1000, 10000]:
        arr = list(range(n))
        total_work = merge_sort_work(arr)
        theoretical = n * int(math.log2(n))
        ratio = total_work / theoretical

        print(f"n = {n:5d}: 實際工作量 = {total_work:8d}, "
              f"n·log n = {theoretical:8d}, 比值 = {ratio:.3f}")

    # 驗證 Case 1: T(n) = 9T(n/3) + n → O(n²)
    print("\n【驗證 T(n) = 9T(n/3) + n → O(n²)】")
    print("-" * 50)

    def case1_work(n):
        """模擬 T(n) = 9T(n/3) + n"""
        if n <= 1:
            return 1

        work = n  # 每層的工作量

        # 9 個大小為 n/3 的子問題
        sub_work = 9 * case1_work(n // 3)

        return work + sub_work

    for n in [27, 81, 243]:  # 3 的冪次
        total_work = case1_work(n)
        theoretical = n * n  # O(n²)

        print(f"n = {n:4d}: 實際工作量 = {total_work:8d}, "
              f"n² = {theoretical:8d}, 比值 = {total_work/theoretical:.3f}")

    # 驗證 Case 3: T(n) = T(n/2) + n → O(n)
    print("\n【驗證 T(n) = T(n/2) + n → O(n)】")
    print("-" * 50)

    def case3_work(n):
        """模擬 T(n) = T(n/2) + n"""
        if n <= 1:
            return 1

        work = n
        sub_work = case3_work(n // 2)

        return work + sub_work

    for n in [1000, 10000, 100000]:
        total_work = case3_work(n)
        theoretical = 2 * n  # O(n)，約等於 2n

        print(f"n = {n:6d}: 實際工作量 = {total_work:8d}, "
              f"~2n = {theoretical:8d}, 比值 = {total_work/theoretical:.3f}")


def interactive_solver():
    """互動式主定理求解器"""
    print("\n" + "=" * 70)
    print("互動式主定理求解器（Interactive Master Theorem Solver）")
    print("=" * 70)
    print("\n輸入遞迴式 T(n) = a·T(n/b) + f(n) 的參數")
    print("輸入 'q' 結束\n")

    while True:
        try:
            a_input = input("a（子問題數量）: ").strip()
            if a_input.lower() == 'q':
                break

            b_input = input("b（縮小因子）: ").strip()
            if b_input.lower() == 'q':
                break

            f_n = input("f(n)（如 'n', 'n^2', 'n log n', '1'）: ").strip()
            if f_n.lower() == 'q':
                break

            a = float(a_input)
            b = float(b_input)

            result = analyze_recurrence(a, b, f_n)

            print("\n" + "─" * 50)
            print(result.explanation)
            print(f"\n結論：{result.complexity}")
            print(f"判定：{result.case.value}")
            print("─" * 50 + "\n")

        except ValueError as e:
            print(f"輸入錯誤：{e}\n")
        except Exception as e:
            print(f"分析錯誤：{e}\n")


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    # 展示範例
    demo_master_theorem()

    # 實驗驗證
    verify_with_simulation()

    # 如果想使用互動模式，取消下面這行的註解
    # interactive_solver()
