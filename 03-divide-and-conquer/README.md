# 分治法（Divide and Conquer）

分治法是一種重要的演算法設計策略，將問題分解為較小的子問題，遞迴求解後合併結果。

## 學習目標

- 掌握分治法的三個步驟：分割（Divide）、征服（Conquer）、合併（Combine）
- 學會分析分治演算法的時間複雜度
- 理解經典分治演算法的設計思路
- 認識進階應用如 FFT

## 單元列表

| 單元 | 主題 | 時間複雜度 |
|------|------|-----------|
| [01-binary-search](./01-binary-search/) | 二分搜尋 | O(log n) |
| [02-merge-sort-and-recurrences](./02-merge-sort-and-recurrences/) | 合併排序與遞迴分析 | O(n log n) |
| [03-quick-sort-analysis](./03-quick-sort-analysis/) | 快速排序分析 | O(n log n) avg |
| [04-matrix-multiplication](./04-matrix-multiplication/) | 矩陣乘法 | O(n^2.81) Strassen |
| [05-closest-pair](./05-closest-pair/) | 最近點對 | O(n log n) |
| [06-fft-polynomial-multiplication](./06-fft-polynomial-multiplication/) | FFT 多項式乘法 [進階] | O(n log n) |

## 分治法核心框架

```
function divide_and_conquer(problem):
    // 基底情況（Base Case）
    if problem is small enough:
        return solve_directly(problem)

    // 分割（Divide）
    subproblems = split(problem)

    // 征服（Conquer）
    solutions = []
    for each subproblem in subproblems:
        solutions.append(divide_and_conquer(subproblem))

    // 合併（Combine）
    return merge(solutions)
```

## 遞迴關係式範例

| 演算法 | 遞迴式 | 解 |
|--------|--------|-----|
| Binary Search | T(n) = T(n/2) + O(1) | O(log n) |
| Merge Sort | T(n) = 2T(n/2) + O(n) | O(n log n) |
| Strassen | T(n) = 7T(n/2) + O(n²) | O(n^2.81) |
| Karatsuba | T(n) = 3T(n/2) + O(n) | O(n^1.58) |

## 對應 CLRS 章節

- Chapter 2: Getting Started (Merge Sort)
- Chapter 4: Divide-and-Conquer
- Chapter 30: Polynomials and the FFT
