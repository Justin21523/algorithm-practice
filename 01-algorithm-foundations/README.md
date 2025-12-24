# 演算法基礎（Algorithm Foundations）

本章介紹演算法分析的基礎理論，是學習所有進階演算法的必備知識。

## 學習目標

- 理解漸進符號（asymptotic notation）的定義與使用
- 掌握遞迴關係式（recurrence relations）的求解方法
- 熟練運用主定理（Master Theorem）分析分治演算法
- 了解攤銷分析（amortized analysis）的核心概念

## 單元列表

| 單元 | 主題 | 說明 |
|------|------|------|
| [01-asymptotic-notation](./01-asymptotic-notation/) | 漸進符號 | Big-O、Big-Ω、Big-Θ 的定義與應用 |
| [02-recurrence-relations](./02-recurrence-relations/) | 遞迴關係式 | 迭代法、遞迴樹、代入法 |
| [03-master-theorem](./03-master-theorem/) | 主定理 | 分治演算法的複雜度分析 |
| [04-amortized-analysis](./04-amortized-analysis/) | 攤銷分析 | 聚合法、記帳法、位能法 |

## 對應 CLRS 章節

- Chapter 3: Growth of Functions
- Chapter 4: Divide-and-Conquer (Recurrences)
- Chapter 16: Amortized Analysis

## 重要觀念

### 漸進符號（Asymptotic Notation）

| 符號 | 意義 | 直觀理解 |
|------|------|----------|
| O(g(n)) | 漸進上界 | 「最多」成長這麼快 |
| Ω(g(n)) | 漸進下界 | 「至少」成長這麼快 |
| Θ(g(n)) | 緊密界限 | 「恰好」以這個速度成長 |
| o(g(n)) | 非緊上界 | 嚴格小於 |
| ω(g(n)) | 非緊下界 | 嚴格大於 |

### 常見複雜度排序

```
O(1) < O(log n) < O(√n) < O(n) < O(n log n) < O(n²) < O(n³) < O(2ⁿ) < O(n!)
```
