"""
深度優先搜尋（Depth-First Search, DFS）

DFS 使用堆疊（stack）或遞迴實現深度優先遍歷，
盡可能深入探索，直到無路可走再回溯（backtrack）。

時間複雜度：O(V + E)
空間複雜度：O(V)

參考：CLRS Chapter 22
"""

from typing import List, Set, Dict, Optional
from graph_representation import Graph, build_graph_from_edges


def dfs_recursive(graph: Graph, start: int) -> List[int]:
    """
    DFS 遞迴版本（Recursive DFS）

    使用系統呼叫堆疊（call stack）實現 DFS。

    參數（Parameters）:
        graph: 圖物件
        start: 起始頂點

    回傳（Returns）:
        遍歷順序的頂點列表

    時間複雜度：O(V + E)

    注意：對於深度很深的圖，可能會造成堆疊溢位（stack overflow）。
    Python 預設遞迴深度限制約 1000。
    """
    visited: Set[int] = set()
    traversal_order: List[int] = []

    def dfs_visit(u: int) -> None:
        """
        DFS 訪問函數（DFS Visit）

        遞迴訪問頂點 u 及其所有未訪問的鄰居。
        """
        # 標記為已訪問（mark as visited）
        visited.add(u)
        traversal_order.append(u)

        # 遍歷所有鄰居（explore neighbors）
        for v in graph.get_neighbors(u):
            if v not in visited:
                # 遞迴呼叫（recursive call）
                dfs_visit(v)

    # 從起始頂點開始 DFS
    dfs_visit(start)
    return traversal_order


def dfs_iterative(graph: Graph, start: int) -> List[int]:
    """
    DFS 迭代版本（Iterative DFS）

    使用顯式堆疊（explicit stack）實現 DFS，
    避免遞迴深度限制的問題。

    參數:
        graph: 圖物件
        start: 起始頂點

    回傳:
        遍歷順序的頂點列表

    時間複雜度：O(V + E)

    注意：迭代版本的遍歷順序可能與遞迴版本不同，
    因為堆疊是 LIFO（後進先出），
    鄰居會以相反順序被訪問。
    """
    visited: Set[int] = set()
    traversal_order: List[int] = []

    # 使用 list 作為堆疊（stack）
    stack: List[int] = [start]

    while stack:
        # 從堆疊頂端取出頂點（pop）
        u = stack.pop()

        # 若已訪問過，跳過
        if u in visited:
            continue

        # 標記為已訪問
        visited.add(u)
        traversal_order.append(u)

        # 將未訪問的鄰居加入堆疊
        # 注意：為了與遞迴版本順序一致，可以反向加入
        for v in reversed(graph.get_neighbors(u)):
            if v not in visited:
                stack.append(v)

    return traversal_order


def dfs_all_vertices(graph: Graph) -> List[int]:
    """
    遍歷整個圖的所有頂點（DFS All Vertices）

    即使圖不連通，也會遍歷所有頂點。
    對於每個未訪問的頂點，啟動一次 DFS。

    參數:
        graph: 圖物件

    回傳:
        遍歷順序的頂點列表（包含所有頂點）

    時間複雜度：O(V + E)
    """
    visited: Set[int] = set()
    traversal_order: List[int] = []

    def dfs_visit(u: int) -> None:
        visited.add(u)
        traversal_order.append(u)

        for v in graph.get_neighbors(u):
            if v not in visited:
                dfs_visit(v)

    # 對所有頂點進行 DFS
    for vertex in sorted(graph.vertices):
        if vertex not in visited:
            dfs_visit(vertex)

    return traversal_order


def dfs_path_exists(graph: Graph, start: int, end: int) -> bool:
    """
    檢查路徑是否存在（Path Existence Check）

    使用 DFS 檢查從 start 到 end 是否存在路徑。

    參數:
        graph: 圖物件
        start: 起始頂點
        end: 目標頂點

    回傳:
        True 若路徑存在，否則 False

    時間複雜度：O(V + E)
    """
    if start == end:
        return True

    visited: Set[int] = set()

    def dfs_visit(u: int) -> bool:
        visited.add(u)

        if u == end:
            return True

        for v in graph.get_neighbors(u):
            if v not in visited:
                if dfs_visit(v):
                    return True

        return False

    return dfs_visit(start)


def dfs_find_path(
    graph: Graph,
    start: int,
    end: int
) -> Optional[List[int]]:
    """
    DFS 尋找路徑（Find Path using DFS）

    找出從 start 到 end 的一條路徑（不保證最短）。

    參數:
        graph: 圖物件
        start: 起始頂點
        end: 目標頂點

    回傳:
        路徑列表，若不存在則回傳 None

    時間複雜度：O(V + E)
    """
    if start == end:
        return [start]

    visited: Set[int] = set()
    # 記錄前驅節點（predecessor）
    predecessor: Dict[int, int] = {}

    def dfs_visit(u: int) -> bool:
        visited.add(u)

        if u == end:
            return True

        for v in graph.get_neighbors(u):
            if v not in visited:
                predecessor[v] = u
                if dfs_visit(v):
                    return True

        return False

    if dfs_visit(start):
        # 重建路徑
        path = []
        current = end
        while current != start:
            path.append(current)
            current = predecessor[current]
        path.append(start)
        path.reverse()
        return path

    return None


# ============================================================
# 示範程式（Demo）
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("深度優先搜尋示範（DFS Demo）")
    print("=" * 60)

    # 建立範例圖（Example Graph）
    #
    #       1 --- 2
    #      /|     |
    #     0 |     |
    #      \|     |
    #       3 --- 4 --- 5
    #
    edges = [
        (0, 1), (0, 3),
        (1, 2), (1, 3),
        (2, 4),
        (3, 4),
        (4, 5)
    ]
    graph = build_graph_from_edges(edges, directed=False)

    print("\n圖的結構：")
    print(graph)

    # 範例 1：遞迴版 DFS
    print("\n【範例 1】DFS 遞迴版本")
    print("-" * 40)
    start = 0
    order = dfs_recursive(graph, start)
    print(f"從頂點 {start} 開始的 DFS 遍歷順序（遞迴）：{order}")

    # 範例 2：迭代版 DFS
    print("\n【範例 2】DFS 迭代版本")
    print("-" * 40)
    order = dfs_iterative(graph, start)
    print(f"從頂點 {start} 開始的 DFS 遍歷順序（迭代）：{order}")

    # 範例 3：檢查路徑存在
    print("\n【範例 3】檢查路徑是否存在")
    print("-" * 40)
    for end in [5, 6]:
        exists = dfs_path_exists(graph, 0, end)
        status = "存在" if exists else "不存在"
        print(f"從 0 到 {end} 的路徑{status}")

    # 範例 4：尋找路徑
    print("\n【範例 4】DFS 尋找路徑")
    print("-" * 40)
    start, end = 0, 5
    path = dfs_find_path(graph, start, end)
    if path:
        print(f"從 {start} 到 {end} 的路徑：{' → '.join(map(str, path))}")
        print("（注意：DFS 找到的路徑不一定是最短路徑）")
    else:
        print(f"從 {start} 到 {end} 不存在路徑")

    # 範例 5：不連通圖的完整遍歷
    print("\n【範例 5】不連通圖的完整 DFS")
    print("-" * 40)
    # 建立不連通圖：兩個分離的連通分量
    disconnected_edges = [(0, 1), (1, 2), (3, 4), (4, 5)]
    disconnected_graph = build_graph_from_edges(disconnected_edges, num_vertices=6)
    print("不連通圖：")
    print(disconnected_graph)
    order = dfs_all_vertices(disconnected_graph)
    print(f"完整 DFS 遍歷順序：{order}")

    # 範例 6：有向圖
    print("\n【範例 6】有向圖的 DFS")
    print("-" * 40)
    directed_edges = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]
    directed_graph = build_graph_from_edges(directed_edges, directed=True)
    print("有向圖：")
    print(directed_graph)
    order = dfs_recursive(directed_graph, 0)
    print(f"從頂點 0 開始的 DFS 遍歷順序：{order}")
