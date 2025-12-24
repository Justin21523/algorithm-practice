# 字串演算法（String Algorithms）

本章介紹字串處理的各種演算法，包括模式匹配、字串搜尋等重要技術。

## 學習目標

- 掌握字串模式匹配（pattern matching）的各種演算法
- 理解 KMP 演算法的失敗函數（failure function）
- 學會 Rabin-Karp 演算法的滾動雜湊（rolling hash）技術
- 認識進階字串結構如 Suffix Array 和 Suffix Tree

## 單元列表

| 單元 | 主題 | 時間複雜度 |
|------|------|-----------|
| [01-pattern-matching-naive-kmp](./01-pattern-matching-naive-kmp/) | 暴力法與 KMP | O(n+m) KMP |
| [02-rabin-karp](./02-rabin-karp/) | Rabin-Karp 演算法 | O(n+m) 平均 |
| [03-z-algorithm](./03-z-algorithm/) | Z 演算法 | O(n) |
| [04-trie-applications](./04-trie-applications/) | Trie 應用 | O(m) 查詢 |
| [05-suffix-array-and-suffix-tree](./05-suffix-array-and-suffix-tree/) | 後綴陣列與後綴樹 [進階] | O(n) 建構 |
| [06-aho-corasick](./06-aho-corasick/) | Aho-Corasick 演算法 [進階] | O(n + m + z) |

## 字串匹配演算法比較

| 演算法 | 預處理 | 匹配 | 特點 |
|--------|--------|------|------|
| Naive | O(1) | O(nm) | 簡單直觀 |
| KMP | O(m) | O(n) | 失敗函數避免回溯 |
| Rabin-Karp | O(m) | O(n) avg | 滾動雜湊，支援多模式 |
| Z Algorithm | O(n) | O(n) | Z 陣列的巧妙應用 |
| Boyer-Moore | O(m + σ) | O(n/m) best | 實務中最快 |

## 進階字串結構

| 結構 | 建構時間 | 空間 | 典型應用 |
|------|----------|------|----------|
| Trie | O(Σ\|s\|) | O(Σ\|s\|·σ) | 字典、自動補全 |
| Suffix Array | O(n log n) | O(n) | LCP、子字串查詢 |
| Suffix Tree | O(n) | O(n) | 所有子字串問題 |
| Suffix Automaton | O(n) | O(n) | 子字串計數 |

## 常見字串問題

| 問題 | 建議演算法 |
|------|------------|
| 單一模式匹配 | KMP、Z Algorithm |
| 多模式匹配 | Aho-Corasick |
| 最長共同子字串 | Suffix Array + LCP |
| 最長回文子字串 | Manacher's |
| 字串雜湊 | Rabin-Karp |

## 對應 CLRS 章節

- Chapter 32: String Matching

## 相依資料結構

- Trie（字典樹）：參考 tw-gradcs-data-structures `/13-trie`
