"""
攤還分析展示（Amortized Analysis Demo）

本模組展示三種攤還分析方法的實際應用：
1. 聚合分析（Aggregate Analysis）
2. 會計法（Accounting Method）
3. 勢能法（Potential Method）

學習重點：
1. 理解「攤還成本」與「實際成本」的差異
2. 觀察昂貴操作如何被便宜操作「補貼」
3. 驗證理論分析與實際執行的一致性
"""

from typing import List, Tuple
import time


# ============================================================
# 動態陣列（Dynamic Array）
# ============================================================

class DynamicArray:
    """
    動態陣列實作（Dynamic Array Implementation）

    當陣列滿時，容量加倍（doubling strategy）

    攤還分析：
    - 單次插入最壞情況：O(n)（需要擴容）
    - 攤還成本：O(1)
    """

    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity

        # 統計資訊
        self.total_cost = 0      # 總操作成本
        self.resize_count = 0    # 擴容次數
        self.copy_count = 0      # 總複製次數

    def push(self, value) -> int:
        """
        插入元素（Push Element）

        回傳：此次操作的實際成本
        """
        cost = 1  # 基本插入成本

        # 需要擴容
        if self._size == self._capacity:
            self._resize()
            cost += self._size  # 複製所有元素的成本

        self._data[self._size] = value
        self._size += 1
        self.total_cost += cost

        return cost

    def _resize(self):
        """容量加倍（Double Capacity）"""
        self.resize_count += 1
        self.copy_count += self._size

        new_capacity = self._capacity * 2
        new_data = [None] * new_capacity

        # 複製舊資料
        for i in range(self._size):
            new_data[i] = self._data[i]

        self._data = new_data
        self._capacity = new_capacity

    def get_potential(self) -> int:
        """
        計算當前勢能（Calculate Current Potential）

        勢能函數：Φ = 2 × size - capacity

        性質：
        - 初始 Φ = 0
        - 擴容後 Φ ≈ 2（低勢能，有空間）
        - 即將擴容時 Φ = size（高勢能，需要釋放）
        """
        return 2 * self._size - self._capacity

    @property
    def size(self):
        return self._size

    @property
    def capacity(self):
        return self._capacity


def demo_dynamic_array():
    """展示動態陣列的攤還分析"""
    print("=" * 70)
    print("動態陣列攤還分析（Dynamic Array Amortized Analysis）")
    print("=" * 70)

    arr = DynamicArray()
    n = 32

    print(f"\n插入 {n} 個元素的詳細過程：")
    print("-" * 70)
    print(f"{'操作':^6} {'Size':^6} {'Cap':^6} {'實際成本':^10} {'勢能Φ':^8} {'攤還成本':^10}")
    print("-" * 70)

    for i in range(1, n + 1):
        old_potential = arr.get_potential()
        actual_cost = arr.push(i)
        new_potential = arr.get_potential()

        # 攤還成本 = 實際成本 + ΔΦ
        amortized_cost = actual_cost + (new_potential - old_potential)

        # 標記擴容操作
        marker = " *擴容" if actual_cost > 1 else ""

        print(f"push({i:2d}) {arr.size:^6} {arr.capacity:^6} "
              f"{actual_cost:^10} {new_potential:^8} {amortized_cost:^10}{marker}")

    print("-" * 70)
    print(f"\n統計結果：")
    print(f"  總操作數：{n}")
    print(f"  總實際成本：{arr.total_cost}")
    print(f"  平均實際成本：{arr.total_cost / n:.2f}")
    print(f"  擴容次數：{arr.resize_count}")
    print(f"  總複製次數：{arr.copy_count}")
    print(f"\n理論分析：")
    print(f"  總成本上界：3n = {3 * n}")
    print(f"  攤還成本：O(1)，約等於 3")


# ============================================================
# MULTIPOP 棧（MULTIPOP Stack）
# ============================================================

class MultipopStack:
    """
    支援 MULTIPOP 的棧（Stack with MULTIPOP）

    操作：
    - push(x)：推入元素，成本 1
    - pop()：彈出元素，成本 1
    - multipop(k)：彈出 min(k, size) 個元素

    攤還分析：
    - MULTIPOP 最壞 O(n)
    - 攤還成本 O(1)（每個元素最多 push 一次、pop 一次）
    """

    def __init__(self):
        self._stack = []
        self.total_cost = 0
        self.push_count = 0
        self.pop_count = 0

    def push(self, value) -> int:
        """推入元素，回傳成本"""
        self._stack.append(value)
        self.total_cost += 1
        self.push_count += 1
        return 1

    def pop(self) -> Tuple[any, int]:
        """彈出元素，回傳 (值, 成本)"""
        if not self._stack:
            return None, 0

        value = self._stack.pop()
        self.total_cost += 1
        self.pop_count += 1
        return value, 1

    def multipop(self, k: int) -> Tuple[List, int]:
        """
        彈出 k 個元素（Multipop k Elements）

        回傳：(彈出的元素列表, 實際成本)

        會計法分析：
        - 每次 push 預付 2 元（1 給自己，1 給未來的 pop）
        - multipop 的成本由之前的 push 支付
        """
        actual_pops = min(k, len(self._stack))
        cost = actual_pops

        popped = []
        for _ in range(actual_pops):
            popped.append(self._stack.pop())

        self.total_cost += cost
        self.pop_count += actual_pops

        return popped, cost

    @property
    def size(self):
        return len(self._stack)


def demo_multipop_stack():
    """展示 MULTIPOP 棧的攤還分析"""
    print("\n" + "=" * 70)
    print("MULTIPOP 棧攤還分析（MULTIPOP Stack Amortized Analysis）")
    print("=" * 70)

    stack = MultipopStack()

    # 模擬操作序列
    operations = [
        ("push", 10),  # push 10 個
        ("multipop", 3),
        ("push", 5),
        ("multipop", 8),
        ("push", 7),
        ("pop", 1),
        ("multipop", 100),  # 嘗試 pop 超過 size
    ]

    print("\n操作序列：")
    print("-" * 50)

    for op, count in operations:
        if op == "push":
            for i in range(count):
                stack.push(i)
            print(f"PUSH × {count}: size = {stack.size}, 總成本 = {stack.total_cost}")

        elif op == "pop":
            for _ in range(count):
                stack.pop()
            print(f"POP × {count}: size = {stack.size}, 總成本 = {stack.total_cost}")

        elif op == "multipop":
            _, cost = stack.multipop(count)
            print(f"MULTIPOP({count}): 實際彈出 {cost} 個, "
                  f"size = {stack.size}, 總成本 = {stack.total_cost}")

    print("-" * 50)
    print(f"\n統計結果：")
    print(f"  總 PUSH 次數：{stack.push_count}")
    print(f"  總 POP 次數：{stack.pop_count}")
    print(f"  總成本：{stack.total_cost}")
    print(f"  總操作數：{stack.push_count + stack.pop_count}")
    print(f"\n觀察：總 POP ≤ 總 PUSH，所以總成本 ≤ 2 × PUSH")


# ============================================================
# 二進位計數器（Binary Counter）
# ============================================================

class BinaryCounter:
    """
    二進位計數器（Binary Counter）

    INCREMENT 操作：將計數器加 1

    攤還分析：
    - 單次 INCREMENT 最壞 O(k)（翻轉所有 k 位）
    - 攤還成本 O(1)
    """

    def __init__(self, bits: int = 8):
        self._bits = [0] * bits
        self._num_bits = bits

        # 統計資訊
        self.total_flips = 0
        self.increment_count = 0

    def increment(self) -> int:
        """
        計數器加 1（Increment Counter）

        回傳：此次翻轉的位元數（實際成本）

        勢能法分析：
        - 勢能 Φ = 計數器中 1 的個數
        - 設連續的 1 有 t 個
        - 實際成本 = t + 1（翻 t 個 1→0，翻 1 個 0→1）
        - ΔΦ = 1 - t
        - 攤還成本 = (t + 1) + (1 - t) = 2
        """
        flips = 0
        i = 0

        # 從最低位開始，遇到 1 就翻成 0 並進位
        while i < self._num_bits and self._bits[i] == 1:
            self._bits[i] = 0
            flips += 1
            i += 1

        # 翻轉第一個 0 為 1
        if i < self._num_bits:
            self._bits[i] = 1
            flips += 1

        self.total_flips += flips
        self.increment_count += 1

        return flips

    def get_value(self) -> int:
        """取得當前計數值"""
        value = 0
        for i, bit in enumerate(self._bits):
            value += bit * (2 ** i)
        return value

    def get_ones_count(self) -> int:
        """取得 1 的個數（勢能）"""
        return sum(self._bits)

    def __str__(self):
        """顯示二進位表示（高位在左）"""
        return ''.join(str(b) for b in reversed(self._bits))


def demo_binary_counter():
    """展示二進位計數器的攤還分析"""
    print("\n" + "=" * 70)
    print("二進位計數器攤還分析（Binary Counter Amortized Analysis）")
    print("=" * 70)

    counter = BinaryCounter(bits=8)
    n = 16

    print(f"\n從 0 數到 {n} 的詳細過程：")
    print("-" * 70)
    print(f"{'計數':^6} {'二進位':^12} {'翻轉數':^8} {'勢能(1的個數)':^14} {'攤還成本':^10}")
    print("-" * 70)

    for i in range(n):
        old_potential = counter.get_ones_count()
        flips = counter.increment()
        new_potential = counter.get_ones_count()

        # 攤還成本 = 實際成本 + ΔΦ
        amortized = flips + (new_potential - old_potential)

        print(f"{counter.get_value():^6} {str(counter):^12} {flips:^8} "
              f"{new_potential:^14} {amortized:^10}")

    print("-" * 70)
    print(f"\n統計結果：")
    print(f"  INCREMENT 次數：{counter.increment_count}")
    print(f"  總翻轉次數：{counter.total_flips}")
    print(f"  平均每次翻轉：{counter.total_flips / counter.increment_count:.2f}")
    print(f"\n理論分析：")
    print(f"  總翻轉上界：2n = {2 * n}")
    print(f"  攤還成本：O(1)，約等於 2")

    # 更大規模的驗證
    print("\n大規模驗證：")
    print("-" * 50)

    for n in [100, 1000, 10000, 100000]:
        counter = BinaryCounter(bits=32)
        for _ in range(n):
            counter.increment()

        avg_flips = counter.total_flips / n
        print(f"n = {n:6d}: 總翻轉 = {counter.total_flips:8d}, "
              f"平均 = {avg_flips:.4f}, < 2 ✓")


# ============================================================
# 攤還分析 vs 最壞情況分析
# ============================================================

def demo_comparison():
    """比較攤還分析與最壞情況分析"""
    print("\n" + "=" * 70)
    print("攤還分析 vs 最壞情況分析（Amortized vs Worst-Case）")
    print("=" * 70)

    print("\n動態陣列插入 1024 個元素：")
    print("-" * 50)

    arr = DynamicArray()
    costs = []

    for i in range(1024):
        cost = arr.push(i)
        costs.append(cost)

    max_cost = max(costs)
    avg_cost = sum(costs) / len(costs)

    print(f"  最壞單次成本：{max_cost}")
    print(f"  平均實際成本：{avg_cost:.4f}")
    print(f"  總成本：{arr.total_cost}")
    print(f"\n如果用最壞情況分析：")
    print(f"  每次操作假設 O(n)，n 次 = O(n²)")
    print(f"  1024 次 × 1024 = {1024 * 1024} （過度悲觀）")
    print(f"\n使用攤還分析：")
    print(f"  每次操作 O(1)，n 次 = O(n)")
    print(f"  實際總成本 = {arr.total_cost} ≈ 3 × 1024 = {3 * 1024}")

    # 視覺化成本分布
    print("\n成本分布（前 64 次插入）：")
    print("-" * 66)

    for i in range(0, 64, 16):
        row = costs[i:i+16]
        bars = ['█' if c > 1 else '▁' for c in row]
        print(f"  {i:3d}-{i+15:3d}: " + ' '.join(f"{c:2d}" for c in row))
        print(f"         " + ' '.join(f"{b:>2}" for b in bars))

    print("-" * 66)
    print("  █ = 擴容操作（成本 > 1），▁ = 普通插入（成本 = 1）")


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    # 動態陣列展示
    demo_dynamic_array()

    # MULTIPOP 棧展示
    demo_multipop_stack()

    # 二進位計數器展示
    demo_binary_counter()

    # 攤還 vs 最壞情況比較
    demo_comparison()
