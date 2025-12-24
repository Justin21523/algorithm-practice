# 排序與順序統計（Sorting and Order Statistics）

排序是最基本也最重要的演算法問題之一，本章涵蓋各類排序演算法及其分析。

## 學習目標

- 理解各種比較排序（comparison sort）演算法的原理與複雜度
- 掌握線性時間排序（linear time sort）的適用場景
- 學會選擇演算法（selection algorithm）解決順序統計問題
- 理解比較排序的下界證明

## 單元列表

| 單元 | 主題 | 時間複雜度 |
|------|------|-----------|
| [01-comparison-sorts](./01-comparison-sorts/) | 比較排序 | O(n log n) |
| [02-linear-time-sorts](./02-linear-time-sorts/) | 線性時間排序 | O(n) |
| [03-selection-algorithms](./03-selection-algorithms/) | 選擇演算法 | O(n) |
| [04-sorting-lower-bound](./04-sorting-lower-bound/) | 排序下界 | Ω(n log n) |

## 排序演算法比較

| 演算法 | 最佳 | 平均 | 最差 | 空間 | 穩定 |
|--------|------|------|------|------|------|
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) | ✓ |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | ✓ |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | ✗ |
| Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) | ✗ |
| Counting Sort | O(n+k) | O(n+k) | O(n+k) | O(k) | ✓ |
| Radix Sort | O(d(n+k)) | O(d(n+k)) | O(d(n+k)) | O(n+k) | ✓ |
| Bucket Sort | O(n+k) | O(n+k) | O(n²) | O(n) | ✓ |

## 對應 CLRS 章節

- Chapter 2: Getting Started (Insertion Sort, Merge Sort)
- Chapter 6: Heapsort
- Chapter 7: Quicksort
- Chapter 8: Sorting in Linear Time
- Chapter 9: Medians and Order Statistics

## 相依資料結構

- 堆積（Heap）：參考 tw-gradcs-data-structures `/05-heap`
