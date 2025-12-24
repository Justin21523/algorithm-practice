# 貢獻指南（Contributing Guide）

感謝您對 tw-gradcs-algorithms 的興趣！本指南說明如何為此專案做出貢獻。

## 如何貢獻

### 1. 回報問題（Report Issues）

如果您發現錯誤或有改進建議，請開啟一個 Issue，並包含：

- 問題描述
- 重現步驟（如適用）
- 預期行為 vs 實際行為
- 相關程式碼片段或截圖

### 2. 提交程式碼（Submit Code）

1. Fork 此 repository
2. 建立您的功能分支：`git checkout -b feature/your-feature-name`
3. 提交變更：`git commit -m 'Add: your feature description'`
4. 推送至分支：`git push origin feature/your-feature-name`
5. 開啟 Pull Request

## 程式碼規範

### 檔案結構

每個演算法單元應包含：

```
/XX-chapter-name/
└── YY-algorithm-name/
    ├── README.md          # 中文說明 + 英文術語
    ├── python/
    │   └── algorithm.py
    ├── java/
    │   └── Algorithm.java
    ├── javascript/
    │   └── algorithm.js
    ├── c/
    │   └── algorithm.c
    ├── cpp/
    │   └── algorithm.cpp
    └── csharp/
        └── Algorithm.cs
```

### 命名規範

- **檔案名稱**：使用 snake_case（如 `merge_sort.py`）
- **函式名稱**：
  - Python/C/C++：snake_case（如 `merge_sort()`）
  - Java/C#：camelCase（如 `mergeSort()`）
  - JavaScript：camelCase（如 `mergeSort()`）
- **類別名稱**：PascalCase（如 `BinarySearchTree`）

### 註解風格

所有註解應遵循「**繁體中文說明 + 英文術語**」格式：

```python
# 使用分治法（divide and conquer）將陣列分成兩半
# 時間複雜度（time complexity）：O(n log n)
# 空間複雜度（space complexity）：O(n)

def merge_sort(arr):
    """
    合併排序（Merge Sort）

    將陣列遞迴分割後再合併，達成排序效果。

    參數（Parameters）:
        arr: 待排序的陣列（array to be sorted）

    回傳（Returns）:
        已排序的陣列（sorted array）
    """
    pass
```

### README 格式

每個單元的 README.md 應包含以下區塊：

1. **標題**（中英對照）
2. **概述**（Overview）
3. **核心概念**（英文術語標註）
4. **演算法步驟**
5. **複雜度分析**（Time/Space Complexity）
6. **程式檔案說明**
7. **相依資料結構**（連結至 tw-gradcs-data-structures）
8. **相關練習題目**
   - LeetCode 對應題目
   - 台灣研究所歷屆考題
9. **延伸閱讀**

### 測試要求

- 每個演算法至少要有基本測試案例
- 測試應涵蓋：
  - 正常情況（normal cases）
  - 邊界情況（edge cases）
  - 空輸入（empty input）
  - 大量資料（large input）

## Commit 訊息規範

使用以下前綴：

- `Add:` 新增功能或檔案
- `Fix:` 修正錯誤
- `Update:` 更新現有內容
- `Refactor:` 重構程式碼
- `Docs:` 文件更新
- `Test:` 新增或修改測試

範例：
```
Add: 實作 Dijkstra 演算法 Python 版本
Fix: 修正 BFS 在空圖時的錯誤處理
Docs: 更新動態規劃章節 README
```

## 問題與討論

如有任何問題，歡迎在 Issues 中討論或直接聯繫維護者。
