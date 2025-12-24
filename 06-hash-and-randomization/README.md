# 雜湊與隨機化（Hash and Randomization）

本章介紹雜湊技術與隨機化演算法，這些技術在實務中有廣泛應用。

## 學習目標

- 理解雜湊函數（hash function）的設計原則
- 掌握碰撞處理（collision resolution）的各種方法
- 學會通用雜湊（universal hashing）的概念
- 認識隨機化演算法的分析方法

## 單元列表

| 單元 | 主題 | 說明 |
|------|------|------|
| [01-hash-functions-and-collision](./01-hash-functions-and-collision/) | 雜湊函數與碰撞 | 除法、乘法、開放定址、鏈結法 |
| [02-universal-hashing](./02-universal-hashing/) | 通用雜湊 | 隨機化雜湊函數族 |
| [03-bloom-filter](./03-bloom-filter/) | 布隆過濾器 | 機率性資料結構 |
| [04-randomized-algorithms](./04-randomized-algorithms/) | 隨機化演算法 | Las Vegas、Monte Carlo |
| [05-skip-list-algorithm](./05-skip-list-algorithm/) | 跳躍串列演算法 | 隨機化搜尋結構 |

## 雜湊表操作複雜度

| 操作 | 平均 | 最差 |
|------|------|------|
| 搜尋（Search） | O(1) | O(n) |
| 插入（Insert） | O(1) | O(n) |
| 刪除（Delete） | O(1) | O(n) |

## 碰撞處理方法

### 鏈結法（Chaining）
- 每個槽位維護一個鏈結串列
- 簡單實作，效能依賴負載因子

### 開放定址法（Open Addressing）
- 線性探測（Linear Probing）
- 二次探測（Quadratic Probing）
- 雙重雜湊（Double Hashing）

## 隨機化演算法分類

| 類型 | 正確性 | 執行時間 | 範例 |
|------|--------|----------|------|
| Las Vegas | 保證正確 | 隨機 | Randomized QuickSort |
| Monte Carlo | 機率正確 | 固定 | Miller-Rabin |

## 對應 CLRS 章節

- Chapter 11: Hash Tables
- Chapter 5: Probabilistic Analysis and Randomized Algorithms

## 相依資料結構

- 雜湊表（Hash Table）：參考 tw-gradcs-data-structures `/06-hash-table`
- 跳躍串列（Skip List）：參考 tw-gradcs-data-structures `/07-skip-list`
