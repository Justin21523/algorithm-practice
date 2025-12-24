# 複雜度與 NP 完備（Complexity and NP-Completeness）

本章介紹計算複雜度理論，包括 P、NP、NP-Complete 等重要概念。

## 學習目標

- 理解時間與空間複雜度的定義
- 掌握 P、NP、NP-Hard、NP-Complete 的關係
- 學會歸約（reduction）技術證明 NP-Completeness
- 認識近似演算法與回溯法的應用

## 單元列表

| 單元 | 主題 | 說明 |
|------|------|------|
| [01-time-space-complexity](./01-time-space-complexity/) | 時間與空間複雜度 | 複雜度類別定義 |
| [02-p-np-np-hard-np-complete](./02-p-np-np-hard-np-complete/) | P/NP/NP-Hard/NP-Complete | 複雜度類別關係 |
| [03-reduction-techniques](./03-reduction-techniques/) | 歸約技術 | 多項式時間歸約 |
| [04-classic-np-complete-problems](./04-classic-np-complete-problems/) | 經典 NP 完備問題 | SAT、TSP、Vertex Cover |
| [05-approximation-algorithms](./05-approximation-algorithms/) | 近似演算法 | 近似比與保證 |
| [06-backtracking-and-branch-bound](./06-backtracking-and-branch-bound/) | 回溯與分支界限 | 精確求解 NP 問題 |

## 複雜度類別關係

```
        P ⊆ NP ⊆ NP-Hard
              ∩
          NP-Complete
```

| 類別 | 定義 |
|------|------|
| P | 可在多項式時間內「解決」 |
| NP | 可在多項式時間內「驗證」 |
| NP-Hard | 至少和 NP 中最難的問題一樣難 |
| NP-Complete | 同時是 NP 和 NP-Hard |

## 經典 NP-Complete 問題

| 問題 | 說明 |
|------|------|
| SAT | 布林可滿足性問題（第一個被證明的 NPC） |
| 3-SAT | 每個子句恰有 3 個文字 |
| Vertex Cover | 最小頂點覆蓋 |
| Independent Set | 最大獨立集 |
| Clique | 最大團 |
| Hamiltonian Path/Cycle | 漢米爾頓路徑/迴路 |
| TSP | 旅行推銷員問題 |
| Subset Sum | 子集合和 |
| 0/1 Knapsack | 0/1 背包（決策版本） |
| Graph Coloring | 圖著色 |

## 歸約鏈

```
SAT → 3-SAT → Vertex Cover → Independent Set → Clique
                   ↓
              Hamiltonian Cycle → TSP
```

## 處理 NP-Hard 問題的策略

| 策略 | 說明 | 適用情況 |
|------|------|----------|
| 暴力法 | 枚舉所有可能 | 小規模輸入 |
| 回溯法 | 剪枝優化的暴力法 | 中小規模 |
| 分支界限 | 加入界限估計 | 最佳化問題 |
| 近似演算法 | 保證近似比 | 可接受非最佳解 |
| 啟發式 | 經驗法則 | 實務應用 |
| 參數化演算法 | 固定參數可處理 | 特定結構輸入 |

## 近似演算法範例

| 問題 | 演算法 | 近似比 |
|------|--------|--------|
| Vertex Cover | 貪婪取邊 | 2-近似 |
| TSP (metric) | MST-based | 2-近似 |
| TSP (metric) | Christofides | 1.5-近似 |
| Set Cover | 貪婪法 | O(log n)-近似 |
| MAX-SAT | 隨機化 | 0.5-近似 |

## 對應 CLRS 章節

- Chapter 34: NP-Completeness
- Chapter 35: Approximation Algorithms
