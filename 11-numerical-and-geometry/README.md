# 數值與幾何演算法（Numerical and Geometry Algorithms）

本章介紹數論演算法與計算幾何的基礎技術。

## 學習目標

- 掌握 GCD 與模運算的基本演算法
- 學會質數相關的各種演算法
- 理解快速冪運算的原理
- 認識計算幾何的基本問題與解法

## 單元列表

| 單元 | 主題 | 時間複雜度 |
|------|------|-----------|
| [01-gcd-modular-arithmetic](./01-gcd-modular-arithmetic/) | GCD 與模運算 | O(log min(a,b)) |
| [02-prime-algorithms](./02-prime-algorithms/) | 質數演算法 | O(n log log n) 篩法 |
| [03-fast-exponentiation](./03-fast-exponentiation/) | 快速冪運算 | O(log n) |
| [04-computational-geometry-basics](./04-computational-geometry-basics/) | 計算幾何基礎 | 各異 |
| [05-linear-programming-intro](./05-linear-programming-intro/) | 線性規劃入門 [進階] | 多項式時間 |

## 數論演算法

### 歐幾里得演算法（Euclidean Algorithm）

```
gcd(a, b) = gcd(b, a mod b)
gcd(a, 0) = a
```

### 擴展歐幾里得演算法（Extended GCD）
找到整數 x, y 使得 `ax + by = gcd(a, b)`

### 模逆元（Modular Inverse）
若 `gcd(a, m) = 1`，則存在 x 使得 `ax ≡ 1 (mod m)`

## 質數演算法比較

| 演算法 | 用途 | 時間複雜度 |
|--------|------|-----------|
| 試除法 | 質數判定 | O(√n) |
| 埃氏篩法 | 找所有質數 | O(n log log n) |
| 線性篩法 | 找所有質數 | O(n) |
| Miller-Rabin | 機率質數判定 | O(k log³ n) |
| Pollard's Rho | 質因數分解 | O(n^(1/4)) |

## 計算幾何基礎

| 問題 | 演算法 | 時間複雜度 |
|------|--------|-----------|
| 凸包 | Graham Scan | O(n log n) |
| 凸包 | Jarvis March | O(nh) |
| 最近點對 | 分治法 | O(n log n) |
| 線段交點 | 掃描線 | O((n+k) log n) |
| 多邊形面積 | 向量叉積 | O(n) |

## 重要公式

### 向量叉積（Cross Product）
```
(P2 - P1) × (P3 - P1) = (x2-x1)(y3-y1) - (y2-y1)(x3-x1)
```
- 正值：P3 在向量 P1→P2 的左側
- 負值：P3 在向量 P1→P2 的右側
- 零：三點共線

## 對應 CLRS 章節

- Chapter 31: Number-Theoretic Algorithms
- Chapter 33: Computational Geometry
- Chapter 29: Linear Programming
