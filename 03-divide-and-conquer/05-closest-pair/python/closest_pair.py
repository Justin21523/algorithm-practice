"""
最近點對問題（Closest Pair Problem）

本模組展示最近點對問題的各種解法：
1. 暴力法（Brute Force）：O(n²)
2. 分治法（Divide and Conquer）：O(n log n)
3. 視覺化展示演算法過程

學習重點：
1. 理解分治法如何應用於幾何問題
2. 理解 strip 處理的關鍵觀察
3. 分析時間複雜度
"""

import math
import random
import time
from typing import List, Tuple, Optional
from dataclasses import dataclass


# ============================================================
# 點的表示
# ============================================================

@dataclass
class Point:
    """二維平面上的點"""
    x: float
    y: float

    def __repr__(self):
        return f"({self.x:.1f}, {self.y:.1f})"


def distance(p1: Point, p2: Point) -> float:
    """計算兩點之間的歐氏距離（Euclidean distance）"""
    return math.sqrt((p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2)


def generate_random_points(n: int, max_coord: float = 100.0) -> List[Point]:
    """生成隨機點"""
    return [Point(random.uniform(0, max_coord),
                  random.uniform(0, max_coord)) for _ in range(n)]


# ============================================================
# 暴力法（Brute Force）
# ============================================================

def closest_pair_brute_force(points: List[Point]) -> Tuple[Point, Point, float]:
    """
    暴力法找最近點對

    時間複雜度：O(n²)
    空間複雜度：O(1)

    檢查所有 C(n,2) = n(n-1)/2 對點
    """
    n = len(points)
    if n < 2:
        return None, None, float('inf')

    min_dist = float('inf')
    closest_p1, closest_p2 = None, None

    for i in range(n):
        for j in range(i + 1, n):
            d = distance(points[i], points[j])
            if d < min_dist:
                min_dist = d
                closest_p1, closest_p2 = points[i], points[j]

    return closest_p1, closest_p2, min_dist


# ============================================================
# 分治法（Divide and Conquer）
# ============================================================

def closest_pair_strip(strip: List[Point], d: float) -> Tuple[Optional[Point], Optional[Point], float]:
    """
    在 strip 中找最近點對

    關鍵觀察：strip 中每個點只需檢查 y 方向上後面最多 7 個點
    因為在 2d × d 的矩形中最多只有 8 個點

    時間複雜度：O(n)（不是 O(n²)！）
    """
    min_dist = d
    closest_p1, closest_p2 = None, None
    n = len(strip)

    # strip 已按 y 座標排序
    for i in range(n):
        # 只檢查 y 座標差距小於 d 的點
        j = i + 1
        while j < n and (strip[j].y - strip[i].y) < min_dist:
            dist = distance(strip[i], strip[j])
            if dist < min_dist:
                min_dist = dist
                closest_p1, closest_p2 = strip[i], strip[j]
            j += 1

    return closest_p1, closest_p2, min_dist


def closest_pair_recursive(Px: List[Point], Py: List[Point]) -> Tuple[Point, Point, float]:
    """
    分治法找最近點對（遞迴部分）

    Px: 按 x 座標排序的點
    Py: 按 y 座標排序的點

    時間複雜度：O(n log n)
    """
    n = len(Px)

    # 基本情況：點數 <= 3，用暴力法
    if n <= 3:
        return closest_pair_brute_force(Px)

    # 分割點（中線的 x 座標）
    mid = n // 2
    mid_x = Px[mid].x

    # 分割 Px
    Px_left = Px[:mid]
    Px_right = Px[mid:]

    # 分割 Py（保持 y 排序）
    Py_left = []
    Py_right = []
    for p in Py:
        if p.x < mid_x or (p.x == mid_x and any(p.x == q.x and p.y == q.y for q in Px_left)):
            Py_left.append(p)
        else:
            Py_right.append(p)

    # 修正：更簡單的分割方式
    mid_point_set = set((p.x, p.y) for p in Px_left)
    Py_left = [p for p in Py if (p.x, p.y) in mid_point_set]
    Py_right = [p for p in Py if (p.x, p.y) not in mid_point_set]

    # 遞迴處理左右兩半
    p1_l, p2_l, d_left = closest_pair_recursive(Px_left, Py_left)
    p1_r, p2_r, d_right = closest_pair_recursive(Px_right, Py_right)

    # 取較小的距離
    if d_left < d_right:
        d = d_left
        closest_p1, closest_p2 = p1_l, p2_l
    else:
        d = d_right
        closest_p1, closest_p2 = p1_r, p2_r

    # 建立 strip：中線 ±d 範圍內的點（按 y 排序）
    strip = [p for p in Py if abs(p.x - mid_x) < d]

    # 在 strip 中找最近點對
    p1_s, p2_s, d_strip = closest_pair_strip(strip, d)

    if d_strip < d:
        return p1_s, p2_s, d_strip
    else:
        return closest_p1, closest_p2, d


def closest_pair_divide_conquer(points: List[Point]) -> Tuple[Point, Point, float]:
    """
    分治法找最近點對（主函數）

    時間複雜度：O(n log n)
    - 排序：O(n log n)
    - 分治：T(n) = 2T(n/2) + O(n) = O(n log n)

    空間複雜度：O(n)
    """
    if len(points) < 2:
        return None, None, float('inf')

    # 預處理：排序
    Px = sorted(points, key=lambda p: (p.x, p.y))  # 按 x 排序
    Py = sorted(points, key=lambda p: (p.y, p.x))  # 按 y 排序

    return closest_pair_recursive(Px, Py)


# ============================================================
# 帶計數的版本（用於分析）
# ============================================================

class ComparisonCounter:
    def __init__(self):
        self.count = 0

    def reset(self):
        self.count = 0

    def distance(self, p1: Point, p2: Point) -> float:
        self.count += 1
        return math.sqrt((p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2)


# ============================================================
# 視覺化展示
# ============================================================

def visualize_closest_pair_process(points: List[Point]) -> None:
    """視覺化展示分治過程（文字版）"""
    print("\n" + "=" * 60)
    print("最近點對分治過程視覺化")
    print("=" * 60)

    n = len(points)
    print(f"\n輸入：{n} 個點")

    # 按 x 排序
    Px = sorted(points, key=lambda p: p.x)

    # 顯示點
    print("\n按 x 座標排序後的點：")
    for i, p in enumerate(Px):
        print(f"  {i}: {p}")

    # 找中線
    mid = n // 2
    mid_x = Px[mid].x
    print(f"\n中線 x = {mid_x:.1f}")
    print(f"左半：{Px[:mid]}")
    print(f"右半：{Px[mid:]}")

    # 執行演算法
    p1, p2, d = closest_pair_divide_conquer(points)

    print(f"\n最近點對：{p1} 和 {p2}")
    print(f"距離：{d:.4f}")


def demo_strip_observation():
    """展示 strip 的關鍵觀察"""
    print("\n" + "=" * 60)
    print("Strip 關鍵觀察展示")
    print("=" * 60)

    explanation = """
為何 strip 中每個點只需檢查後面最多 7 個點？

考慮中線附近寬度為 2d 的 strip：

    d       d
   ←--→   ←--→
  ┌───┬───┐
  │ 1 │ 2 │  ← 最多 2 個點
  ├───┼───┤
  │ 3 │ 4 │  ← 最多 2 個點
  ├───┼───┤
  │ 5 │ p │  ← p 是當前檢查的點
  ├───┼───┤
  │ 7 │ 8 │  ← 最多 2 個點
  └───┴───┘

每個格子大小是 (d/2) × (d/2)
格子對角線長度 = d/√2 < d

如果同一側有兩個點在同一格子內：
- 它們的距離 < d（格子對角線 < d）
- 這與「同側最近距離是 d」矛盾！

所以每個格子最多 1 個點
在 p 上方 d 範圍內最多 8 個格子
扣除 p 自己，最多檢查 7 個點

因此 strip 處理的時間複雜度是 O(n)，不是 O(n²)！
"""
    print(explanation)


# ============================================================
# 展示函數
# ============================================================

def demo_basic():
    """基本展示"""
    print("=" * 70)
    print("最近點對問題基本展示")
    print("=" * 70)

    points = [
        Point(2, 3),
        Point(12, 30),
        Point(40, 50),
        Point(5, 1),
        Point(12, 10),
        Point(3, 4),
    ]

    print("\n輸入點：")
    for p in points:
        print(f"  {p}")

    # 暴力法
    p1, p2, d = closest_pair_brute_force(points)
    print(f"\n暴力法結果：")
    print(f"  最近點對：{p1} 和 {p2}")
    print(f"  距離：{d:.4f}")

    # 分治法
    p1, p2, d = closest_pair_divide_conquer(points)
    print(f"\n分治法結果：")
    print(f"  最近點對：{p1} 和 {p2}")
    print(f"  距離：{d:.4f}")


def demo_correctness():
    """驗證正確性"""
    print("\n" + "=" * 70)
    print("演算法正確性驗證")
    print("=" * 70)

    print("\n隨機測試（10 次）：")

    all_correct = True
    for test in range(10):
        n = random.randint(10, 100)
        points = generate_random_points(n)

        p1_bf, p2_bf, d_bf = closest_pair_brute_force(points)
        p1_dc, p2_dc, d_dc = closest_pair_divide_conquer(points)

        # 比較距離（考慮浮點誤差）
        if abs(d_bf - d_dc) > 1e-9:
            print(f"  測試 {test + 1}: 失敗！暴力法={d_bf:.4f}, 分治法={d_dc:.4f}")
            all_correct = False
        else:
            print(f"  測試 {test + 1}: 通過 (n={n}, d={d_dc:.4f})")

    if all_correct:
        print("\n所有測試通過！")


def demo_performance():
    """效能比較"""
    print("\n" + "=" * 70)
    print("效能比較：暴力法 vs 分治法")
    print("=" * 70)

    print("\n" + "-" * 60)
    print(f"{'n':^8} {'暴力法 (ms)':^15} {'分治法 (ms)':^15} {'加速比':^10}")
    print("-" * 60)

    for n in [100, 200, 500, 1000, 2000]:
        points = generate_random_points(n)

        # 暴力法
        start = time.perf_counter()
        closest_pair_brute_force(points)
        time_bf = time.perf_counter() - start

        # 分治法
        start = time.perf_counter()
        closest_pair_divide_conquer(points)
        time_dc = time.perf_counter() - start

        speedup = time_bf / time_dc if time_dc > 0 else float('inf')

        print(f"{n:^8} {time_bf*1000:^15.2f} {time_dc*1000:^15.2f} {speedup:^10.1f}x")

    print("-" * 60)
    print("觀察：分治法的優勢隨 n 增大而更明顯")


def demo_complexity_analysis():
    """複雜度分析"""
    print("\n" + "=" * 70)
    print("時間複雜度分析")
    print("=" * 70)

    print("\n【暴力法】")
    print("  比較次數 = C(n,2) = n(n-1)/2 = O(n²)")

    print("\n【分治法】")
    print("  遞迴式：T(n) = 2T(n/2) + O(n)")
    print("  使用主定理：a=2, b=2, f(n)=n")
    print("  log₂(2) = 1, f(n) = Θ(n¹)")
    print("  Case 2: T(n) = Θ(n log n)")

    print("\n實際測量 vs 理論預測：")
    print("-" * 60)
    print(f"{'n':^8} {'n²':^12} {'n log n':^12} {'實際(分治)':^12}")
    print("-" * 60)

    for n in [100, 500, 1000, 2000, 5000]:
        import math
        n_squared = n * n
        n_log_n = n * math.log2(n)

        points = generate_random_points(n)
        start = time.perf_counter()
        closest_pair_divide_conquer(points)
        actual_time = (time.perf_counter() - start) * 1000  # ms

        print(f"{n:^8} {n_squared:^12} {n_log_n:^12.0f} {actual_time:^12.2f} ms")

    print("-" * 60)


def demo_special_cases():
    """特殊情況"""
    print("\n" + "=" * 70)
    print("特殊情況處理")
    print("=" * 70)

    # 所有點在一條線上
    print("\n1. 所有點在一條水平線上：")
    points_line = [Point(i, 5) for i in range(10)]
    p1, p2, d = closest_pair_divide_conquer(points_line)
    print(f"   點：{points_line}")
    print(f"   最近點對：{p1} 和 {p2}，距離 = {d:.1f}")

    # 所有點在一個點上（重複點）
    print("\n2. 重複點：")
    points_same = [Point(5, 5) for _ in range(5)]
    p1, p2, d = closest_pair_divide_conquer(points_same)
    print(f"   所有點在 (5, 5)")
    print(f"   最近距離 = {d:.4f}")

    # 兩個點
    print("\n3. 只有兩個點：")
    points_two = [Point(0, 0), Point(3, 4)]
    p1, p2, d = closest_pair_divide_conquer(points_two)
    print(f"   點：{points_two}")
    print(f"   距離 = {d:.4f}（應該是 5.0）")


def demo_1d_comparison():
    """與一維問題比較"""
    print("\n" + "=" * 70)
    print("一維最近點對（作為對照）")
    print("=" * 70)

    print("\n一維問題更簡單：")
    print("  1. 排序所有點：O(n log n)")
    print("  2. 檢查相鄰點的距離：O(n)")
    print("  總複雜度：O(n log n)")

    # 一維示範
    points_1d = [7, 3, 12, 5, 8, 1, 15, 6]
    sorted_points = sorted(points_1d)

    min_dist = float('inf')
    closest = None

    for i in range(len(sorted_points) - 1):
        d = sorted_points[i + 1] - sorted_points[i]
        if d < min_dist:
            min_dist = d
            closest = (sorted_points[i], sorted_points[i + 1])

    print(f"\n一維點：{points_1d}")
    print(f"排序後：{sorted_points}")
    print(f"最近點對：{closest}，距離 = {min_dist}")


def demo_algorithm_trace():
    """追蹤演算法執行過程"""
    print("\n" + "=" * 70)
    print("分治演算法追蹤")
    print("=" * 70)

    # 使用簡單的 8 個點
    points = [
        Point(2, 7), Point(4, 13), Point(5, 7), Point(10, 5),
        Point(13, 9), Point(15, 5), Point(17, 7), Point(19, 10)
    ]

    print("\n輸入點：")
    Px = sorted(points, key=lambda p: p.x)
    for i, p in enumerate(Px):
        print(f"  P{i}: {p}")

    print("\n" + "-" * 40)
    print("步驟 1：按 x 座標排序（已完成）")

    print("\n步驟 2：找中線")
    mid = len(Px) // 2
    mid_x = Px[mid].x
    print(f"  中線 x = {mid_x}")

    print(f"\n步驟 3：分割")
    print(f"  左半：{Px[:mid]}")
    print(f"  右半：{Px[mid:]}")

    print("\n步驟 4：遞迴求解（省略細節）")

    # 計算結果
    p1, p2, d = closest_pair_divide_conquer(points)

    print(f"\n最終結果：")
    print(f"  最近點對：{p1} 和 {p2}")
    print(f"  距離：{d:.4f}")


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    # 基本展示
    demo_basic()

    # Strip 觀察
    demo_strip_observation()

    # 正確性驗證
    demo_correctness()

    # 效能比較
    demo_performance()

    # 複雜度分析
    demo_complexity_analysis()

    # 特殊情況
    demo_special_cases()

    # 一維比較
    demo_1d_comparison()

    # 演算法追蹤
    demo_algorithm_trace()
