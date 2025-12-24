"""
LIS、LCS 與 Edit Distance

本模組展示經典序列 DP 問題：
1. LIS（最長遞增子序列）
2. LCS（最長共同子序列）
3. Edit Distance（編輯距離）
4. 相關變體問題

學習重點：
1. 掌握序列 DP 的狀態設計
2. 理解 LIS 的 O(n log n) 優化
3. 學會從 DP 表格回溯找具體解
"""

from typing import List, Tuple
import bisect


# ============================================================
# 最長遞增子序列（LIS）
# ============================================================

def lis_dp(nums: List[int]) -> int:
    """
    LIS - O(n²) DP 解法

    狀態：dp[i] = 以 nums[i] 結尾的 LIS 長度
    轉移：dp[i] = max(dp[j] + 1) for all j < i where nums[j] < nums[i]
    """
    if not nums:
        return 0

    n = len(nums)
    dp = [1] * n  # 至少包含自己

    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)


def lis_binary_search(nums: List[int]) -> int:
    """
    LIS - O(n log n) 二分搜尋解法

    思路：維護一個 tails 陣列
    tails[i] = 長度為 i+1 的 LIS 的最小末端值

    關鍵觀察：
    - tails 永遠保持嚴格遞增
    - 對於每個新元素，找到它應該「替換」或「追加」的位置
    """
    if not nums:
        return 0

    tails = []

    for num in nums:
        # 找到第一個 >= num 的位置
        pos = bisect.bisect_left(tails, num)

        if pos == len(tails):
            # num 比所有元素都大，追加
            tails.append(num)
        else:
            # 替換，保持更小的末端值
            tails[pos] = num

    return len(tails)


def lis_with_sequence(nums: List[int]) -> Tuple[int, List[int]]:
    """
    LIS - 回傳具體的 LIS（不一定唯一）

    使用 DP 並記錄前驅
    """
    if not nums:
        return 0, []

    n = len(nums)
    dp = [1] * n
    prev = [-1] * n  # 記錄前驅索引

    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                prev[i] = j

    # 找最大值的位置
    max_len = max(dp)
    max_idx = dp.index(max_len)

    # 回溯找出 LIS
    lis = []
    idx = max_idx
    while idx != -1:
        lis.append(nums[idx])
        idx = prev[idx]

    return max_len, lis[::-1]


def count_lis(nums: List[int]) -> int:
    """
    計算 LIS 的個數
    """
    if not nums:
        return 0

    n = len(nums)
    dp = [1] * n      # LIS 長度
    count = [1] * n   # LIS 個數

    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i]:
                if dp[j] + 1 > dp[i]:
                    dp[i] = dp[j] + 1
                    count[i] = count[j]
                elif dp[j] + 1 == dp[i]:
                    count[i] += count[j]

    max_len = max(dp)
    return sum(count[i] for i in range(n) if dp[i] == max_len)


# ============================================================
# 最長共同子序列（LCS）
# ============================================================

def lcs(A: str, B: str) -> int:
    """
    LCS - 基本 DP 解法

    狀態：dp[i][j] = A 前 i 個字元與 B 前 j 個字元的 LCS 長度
    轉移：
        if A[i-1] == B[j-1]: dp[i][j] = dp[i-1][j-1] + 1
        else: dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    時間複雜度：O(m × n)
    空間複雜度：O(m × n)
    """
    m, n = len(A), len(B)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if A[i - 1] == B[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[m][n]


def lcs_optimized(A: str, B: str) -> int:
    """
    LCS - 空間優化版本

    空間複雜度：O(min(m, n))
    """
    m, n = len(A), len(B)

    # 確保 B 是較短的字串
    if m < n:
        A, B, m, n = B, A, n, m

    dp = [0] * (n + 1)

    for i in range(1, m + 1):
        prev = 0  # dp[i-1][j-1]
        for j in range(1, n + 1):
            temp = dp[j]
            if A[i - 1] == B[j - 1]:
                dp[j] = prev + 1
            else:
                dp[j] = max(dp[j], dp[j - 1])
            prev = temp

    return dp[n]


def lcs_string(A: str, B: str) -> str:
    """
    LCS - 回傳具體的 LCS 字串
    """
    m, n = len(A), len(B)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if A[i - 1] == B[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # 回溯
    result = []
    i, j = m, n
    while i > 0 and j > 0:
        if A[i - 1] == B[j - 1]:
            result.append(A[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    return ''.join(reversed(result))


# ============================================================
# 編輯距離（Edit Distance）
# ============================================================

def edit_distance(A: str, B: str) -> int:
    """
    編輯距離（Levenshtein Distance）

    狀態：dp[i][j] = A 前 i 個字元變成 B 前 j 個字元的最少操作數
    轉移：
        if A[i-1] == B[j-1]: dp[i][j] = dp[i-1][j-1]
        else: dp[i][j] = 1 + min(
            dp[i-1][j],      // 刪除
            dp[i][j-1],      // 插入
            dp[i-1][j-1]     // 替換
        )

    時間複雜度：O(m × n)
    """
    m, n = len(A), len(B)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # 初始化
    for i in range(m + 1):
        dp[i][0] = i  # 刪除 i 次
    for j in range(n + 1):
        dp[0][j] = j  # 插入 j 次

    # 填表
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if A[i - 1] == B[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],      # 刪除 A[i-1]
                    dp[i][j - 1],      # 插入 B[j-1]
                    dp[i - 1][j - 1]   # 替換
                )

    return dp[m][n]


def edit_distance_with_ops(A: str, B: str) -> Tuple[int, List[str]]:
    """
    編輯距離 - 回傳具體操作序列
    """
    m, n = len(A), len(B)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if A[i - 1] == B[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])

    # 回溯找操作
    operations = []
    i, j = m, n
    while i > 0 or j > 0:
        if i > 0 and j > 0 and A[i - 1] == B[j - 1]:
            i -= 1
            j -= 1
        elif i > 0 and j > 0 and dp[i][j] == dp[i - 1][j - 1] + 1:
            operations.append(f"Replace A[{i-1}]='{A[i-1]}' with '{B[j-1]}'")
            i -= 1
            j -= 1
        elif i > 0 and dp[i][j] == dp[i - 1][j] + 1:
            operations.append(f"Delete A[{i-1}]='{A[i-1]}'")
            i -= 1
        else:
            operations.append(f"Insert '{B[j-1]}'")
            j -= 1

    return dp[m][n], operations[::-1]


# ============================================================
# 相關變體
# ============================================================

def longest_common_substring(A: str, B: str) -> int:
    """
    最長公共子字串（連續）

    與 LCS 不同：字元必須連續
    轉移：dp[i][j] = dp[i-1][j-1] + 1 if match, else 0
    """
    m, n = len(A), len(B)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    max_len = 0

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if A[i - 1] == B[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
                max_len = max(max_len, dp[i][j])
            # else: dp[i][j] = 0（預設值）

    return max_len


def longest_palindromic_subsequence(s: str) -> int:
    """
    最長回文子序列

    轉化：s 與 reverse(s) 的 LCS
    """
    return lcs(s, s[::-1])


def distinct_subsequences(S: str, T: str) -> int:
    """
    不同的子序列：T 在 S 中作為子序列出現的次數

    狀態：dp[i][j] = S 前 i 個字元中，T 前 j 個字元的出現次數
    轉移：
        if S[i-1] == T[j-1]:
            dp[i][j] = dp[i-1][j-1] + dp[i-1][j]
        else:
            dp[i][j] = dp[i-1][j]
    """
    m, n = len(S), len(T)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # 空字串 T 在任何 S 中出現 1 次
    for i in range(m + 1):
        dp[i][0] = 1

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if S[i - 1] == T[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j]
            else:
                dp[i][j] = dp[i - 1][j]

    return dp[m][n]


# ============================================================
# 展示函數
# ============================================================

def demo_lis():
    """展示 LIS"""
    print("=" * 70)
    print("最長遞增子序列（LIS）")
    print("=" * 70)

    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    print(f"\n數列：{nums}")

    # DP 解法
    length = lis_dp(nums)
    print(f"\nDP 解法 O(n²)：長度 = {length}")

    # 二分搜尋解法
    length = lis_binary_search(nums)
    print(f"二分搜尋 O(n log n)：長度 = {length}")

    # 具體序列
    length, lis_seq = lis_with_sequence(nums)
    print(f"具體 LIS：{lis_seq}")

    # 展示 DP 過程
    print("\nDP 表格：")
    n = len(nums)
    dp = [1] * n
    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    for i, (num, d) in enumerate(zip(nums, dp)):
        print(f"  i={i}, nums[{i}]={num:3}, dp[{i}]={d}")

    # 二分搜尋過程
    print("\n二分搜尋過程：")
    tails = []
    for num in nums:
        pos = bisect.bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
            print(f"  num={num:3}: append → tails={tails}")
        else:
            old = tails[pos]
            tails[pos] = num
            print(f"  num={num:3}: replace tails[{pos}]={old} → tails={tails}")


def demo_lcs():
    """展示 LCS"""
    print("\n" + "=" * 70)
    print("最長共同子序列（LCS）")
    print("=" * 70)

    A = "ABCDGH"
    B = "AEDFHR"

    print(f"\nA = \"{A}\"")
    print(f"B = \"{B}\"")

    length = lcs(A, B)
    print(f"\nLCS 長度：{length}")

    lcs_str = lcs_string(A, B)
    print(f"LCS 字串：\"{lcs_str}\"")

    # 展示 DP 表格
    print("\nDP 表格：")
    m, n = len(A), len(B)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if A[i - 1] == B[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    print("      ", end="")
    for c in " " + B:
        print(f"{c:3}", end="")
    print()
    for i in range(m + 1):
        char = " " if i == 0 else A[i - 1]
        print(f"  {char}: ", end="")
        for j in range(n + 1):
            print(f"{dp[i][j]:3}", end="")
        print()


def demo_edit_distance():
    """展示編輯距離"""
    print("\n" + "=" * 70)
    print("編輯距離（Edit Distance）")
    print("=" * 70)

    test_cases = [
        ("horse", "ros"),
        ("intention", "execution"),
        ("abc", "abc"),
        ("", "abc"),
    ]

    for A, B in test_cases:
        print(f"\nA = \"{A}\"")
        print(f"B = \"{B}\"")

        dist = edit_distance(A, B)
        print(f"編輯距離：{dist}")

        if A and B:
            dist, ops = edit_distance_with_ops(A, B)
            print(f"操作序列：")
            for op in ops:
                print(f"  - {op}")

    # 展示 DP 表格
    print("\n詳細範例：horse → ros")
    A, B = "horse", "ros"
    m, n = len(A), len(B)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if A[i - 1] == B[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])

    print("\nDP 表格：")
    print("      ", end="")
    for c in " " + B:
        print(f"{c:3}", end="")
    print()
    for i in range(m + 1):
        char = " " if i == 0 else A[i - 1]
        print(f"  {char}: ", end="")
        for j in range(n + 1):
            print(f"{dp[i][j]:3}", end="")
        print()


def demo_variations():
    """展示變體問題"""
    print("\n" + "=" * 70)
    print("相關變體問題")
    print("=" * 70)

    # 最長公共子字串
    print("\n1. 最長公共子字串（連續）：")
    A, B = "abcdef", "zbcdf"
    print(f"   A = \"{A}\", B = \"{B}\"")
    length = longest_common_substring(A, B)
    print(f"   最長公共子字串長度：{length}（\"bcd\"）")

    # 最長回文子序列
    print("\n2. 最長回文子序列：")
    s = "bbbab"
    print(f"   s = \"{s}\"")
    length = longest_palindromic_subsequence(s)
    print(f"   最長回文子序列長度：{length}（\"bbbb\"）")

    # 不同的子序列
    print("\n3. 不同的子序列：")
    S, T = "rabbbit", "rabbit"
    print(f"   S = \"{S}\", T = \"{T}\"")
    count = distinct_subsequences(S, T)
    print(f"   T 在 S 中出現次數：{count}")


def demo_relationship():
    """展示 LCS 與 Edit Distance 的關係"""
    print("\n" + "=" * 70)
    print("LCS 與 Edit Distance 的關係")
    print("=" * 70)

    A, B = "ABCD", "AEBD"
    m, n = len(A), len(B)

    lcs_len = lcs(A, B)
    edit_dist = edit_distance(A, B)

    print(f"\nA = \"{A}\" (長度 {m})")
    print(f"B = \"{B}\" (長度 {n})")
    print(f"\nLCS 長度 = {lcs_len}")
    print(f"Edit Distance = {edit_dist}")
    print(f"\n關係驗證：")
    print(f"  m + n - 2 × LCS = {m} + {n} - 2 × {lcs_len} = {m + n - 2 * lcs_len}")
    print(f"  應該等於 Edit Distance = {edit_dist}")
    print(f"  （只考慮插入和刪除操作）")


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    # LIS
    demo_lis()

    # LCS
    demo_lcs()

    # Edit Distance
    demo_edit_distance()

    # 變體
    demo_variations()

    # 關係
    demo_relationship()
