# tw-gradcs-algorithms

台灣資工研究所「演算法」考科學習資源庫

## 目標

- 以 CLRS《Introduction to Algorithms》為主要藍本
- 涵蓋台灣頂大資工所演算法考試範圍
- 延伸實務常用與進階主題（圖論、字串、數值演算法等）
- 提供多語言實作範例與詳細中英對照註解

## 參考書籍

1. **CLRS** - Introduction to Algorithms (4th Edition)
2. **Algorithm Design** - Kleinberg & Tardos
3. **Algorithms** - Sedgewick & Wayne
4. **演算法筆記** - 建國中學資訊培訓教材

## 與 tw-gradcs-data-structures 的關係

本 repo 專注於「**演算法設計與分析**」，所需資料結構的實作細節請參考姊妹 repo：

- [tw-gradcs-data-structures](../tw-gradcs-data-structures)
- 例如：Heap、Union-Find、Segment Tree、Trie 等資料結構的實作

## 章節架構

| 編號 | 章節名稱 | 說明 |
|------|----------|------|
| 01 | [演算法基礎](./01-algorithm-foundations/) | 漸進符號、遞迴、主定理、攤銷分析 |
| 02 | [排序與順序統計](./02-sorting-and-order-statistics/) | 比較排序、線性時間排序、選擇演算法 |
| 03 | [分治法](./03-divide-and-conquer/) | 二分搜尋、Merge Sort、Strassen、FFT |
| 04 | [動態規劃](./04-dp-dynamic-programming/) | 背包、LIS/LCS、矩陣鏈乘法 |
| 05 | [貪婪法](./05-greedy/) | 活動選擇、Huffman、擬陣理論 |
| 06 | [雜湊與隨機化](./06-hash-and-randomization/) | 通用雜湊、Bloom Filter、隨機演算法 |
| 07 | [進階資料結構演算法](./07-advanced-data-structure-algorithms/) | Union-Find、Segment Tree 應用 |
| 08 | [基礎圖論](./08-graph-algorithms-basic/) | BFS/DFS、拓撲排序、連通分量 |
| 09 | [進階圖論](./09-graph-algorithms-advanced/) | SCC、最短路徑、MST、Network Flow |
| 10 | [字串演算法](./10-string-algorithms/) | KMP、Rabin-Karp、Suffix Array/Tree |
| 11 | [數值與幾何](./11-numerical-and-geometry/) | GCD、質數、凸包 |
| 12 | [複雜度與 NP 完備](./12-complexity-and-np-completeness/) | P/NP、歸約、近似演算法 |

## 使用方式

每個單元包含：

- `README.md`：觀念說明（中文為主、英文術語標註）
- 多語言實作：`python/` `java/` `javascript/` `c/` `cpp/` `csharp/`
- LeetCode 對應題目與台灣研究所歷屆考題標註

### 執行範例

```bash
# Python
cd 03-divide-and-conquer/01-binary-search/python
python binary_search_iterative.py

# C++
cd 03-divide-and-conquer/01-binary-search/cpp
g++ -o binary_search binary_search.cpp
./binary_search

# Java
cd 03-divide-and-conquer/01-binary-search/java
javac BinarySearch.java
java BinarySearch
```

## 測試

本專案使用多種測試框架確保程式碼品質：

| 語言 | 測試框架 | 執行指令 |
|------|----------|----------|
| Python | pytest | `pytest tests/python/ -v` |
| Java | JUnit 5 | `mvn test` |
| C++ | Google Test | `cmake --build build && ctest` |
| JavaScript | Jest | `npm test` |
| C | Unity Test | `make test` |
| C# | xUnit | `dotnet test` |

## 貢獻指南

歡迎貢獻！請參閱 [CONTRIBUTING.md](./CONTRIBUTING.md) 了解詳情。

## 授權

MIT License - 詳見 [LICENSE](./LICENSE)

## 相關資源

- [CLRS 官方網站](https://mitpress.mit.edu/9780262046305/introduction-to-algorithms/)
- [演算法筆記](https://web.ntnu.edu.tw/~algo/)
- [LeetCode](https://leetcode.com/)
