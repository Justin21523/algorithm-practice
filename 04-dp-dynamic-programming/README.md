# 動態規劃（Dynamic Programming）

動態規劃是解決最佳化問題的重要技術，透過儲存子問題的解來避免重複計算。

## 學習目標

- 理解動態規劃的兩大核心特性
- 掌握自頂向下（Top-down）與自底向上（Bottom-up）兩種實作方式
- 學會經典 DP 問題的解法
- 能夠設計 DP 狀態轉移方程式

## 單元列表

| 單元 | 主題 | 經典問題 |
|------|------|----------|
| [01-basic-dp-concepts](./01-basic-dp-concepts/) | DP 基本概念 | Fibonacci、爬樓梯 |
| [02-knapsack-problems](./02-knapsack-problems/) | 背包問題 | 0/1 背包、無限背包 |
| [03-lis-lcs-edit-distance](./03-lis-lcs-edit-distance/) | 序列 DP | LIS、LCS、編輯距離 |
| [04-matrix-chain-multiplication](./04-matrix-chain-multiplication/) | 矩陣鏈乘法 | 區間 DP |
| [05-optimal-bst](./05-optimal-bst/) | 最佳二元搜尋樹 | 區間 DP |
| [06-interval-scheduling-dp](./06-interval-scheduling-dp/) | 區間排程 DP | 加權區間排程 |
| [07-dp-on-trees-and-graphs](./07-dp-on-trees-and-graphs/) | 樹與圖上的 DP [進階] | 樹形 DP |

## 動態規劃核心條件

### 1. 最優子結構（Optimal Substructure）
問題的最佳解包含子問題的最佳解。

### 2. 重疊子問題（Overlapping Subproblems）
不同的子問題會重複出現，可透過記憶化避免重複計算。

## 實作方式比較

| 方式 | 說明 | 優點 | 缺點 |
|------|------|------|------|
| Top-down (Memoization) | 遞迴 + 記憶化 | 只計算需要的子問題 | 遞迴開銷 |
| Bottom-up (Tabulation) | 迭代填表 | 無遞迴開銷 | 可能計算不需要的子問題 |

## 常見 DP 狀態設計

| 問題類型 | 狀態定義 | 範例 |
|----------|----------|------|
| 線性 DP | dp[i] = 前 i 個元素的最佳解 | LIS |
| 二維 DP | dp[i][j] = 考慮範圍 [i,j] 的最佳解 | LCS、編輯距離 |
| 背包 DP | dp[i][w] = 前 i 物品、容量 w 的最大價值 | 0/1 背包 |
| 區間 DP | dp[i][j] = 區間 [i,j] 的最佳解 | 矩陣鏈乘法 |

## 對應 CLRS 章節

- Chapter 14: Dynamic Programming

## 相依資料結構

- 二維陣列（2D Array）
- 雜湊表（Hash Table）：用於 Top-down 記憶化
