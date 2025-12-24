"""
廣度優先搜尋（Breadth-First Search, BFS）

BFS 使用佇列（queue）實現層序遍歷（level-order traversal），
從起點開始逐層向外擴展，適合用於尋找無權圖的最短路徑。

時間複雜度：O(V + E)
空間複雜度：O(V)

參考：CLRS Chapter 22
"""

from collections import deque
from typing import List, Dict, Optional, Set, Tuple
from graph_representation import Graph, build_graph_from_edges


def bfs_traversal(graph: Graph, start: int) -> List[int]:
    """
    BFS 遍歷（BFS Traversal）

    從起始頂點開始，以層序方式訪問所有可達頂點。

    參數（Parameters）:
        graph: 圖物件
        start: 起始頂點（source vertex）

    回傳（Returns）:
        遍歷順序的頂點列表

    時間複雜度：O(V + E)
    """
    # 記錄遍歷順序（traversal order）
    traversal_order: List[int] = []

    # 已訪問集合（visited set）：避免重複訪問
    visited: Set[int] = set()

    # 初始化佇列（queue），將起始頂點加入
    queue = deque([start])
    visited.add(start)

    # BFS 主迴圈（main loop）
    while queue:
        # 從佇列前端取出頂點（dequeue）
        u = queue.popleft()
        traversal_order.append(u)

        # 遍歷所有鄰居（neighbors）
        for v in graph.get_neighbors(u):
            # 若鄰居尚未訪問，加入佇列
            if v not in visited:
                visited.add(v)
                queue.append(v)

    return traversal_order


def bfs_shortest_path(
    graph: Graph,
    start: int,
    end: int
) -> Tuple[int, List[int]]:
    """
    BFS 最短路徑（BFS Shortest Path）

    在無權圖中找出從 start 到 end 的最短路徑。
    BFS 保證第一次到達目標頂點時的路徑即為最短。

    參數（Parameters）:
        graph: 圖物件
        start: 起始頂點（source）
        end: 目標頂點（destination）

    回傳（Returns）:
        (距離, 路徑列表) 的元組
        若不可達，回傳 (-1, [])

    時間複雜度：O(V + E)
    """
    # 若起點就是終點
    if start == end:
        return (0, [start])

    # 已訪問集合
    visited: Set[int] = set([start])

    # 距離陣列（distance array）：記錄從起點到各頂點的距離
    distance: Dict[int, int] = {start: 0}

    # 前驅節點（predecessor）：用於重建路徑
    predecessor: Dict[int, int] = {}

    # 初始化佇列
    queue = deque([start])

    while queue:
        u = queue.popleft()

        for v in graph.get_neighbors(u):
            if v not in visited:
                visited.add(v)
                distance[v] = distance[u] + 1
                predecessor[v] = u
                queue.append(v)

                # 若找到目標頂點，重建路徑並回傳
                if v == end:
                    path = reconstruct_path(predecessor, start, end)
                    return (distance[end], path)

    # 若無法到達目標頂點
    return (-1, [])


def reconstruct_path(
    predecessor: Dict[int, int],
    start: int,
    end: int
) -> List[int]:
    """
    重建路徑（Reconstruct Path）

    根據前驅節點資訊，從終點回溯到起點，重建完整路徑。

    參數:
        predecessor: 前驅節點字典
        start: 起始頂點
        end: 目標頂點

    回傳:
        從 start 到 end 的路徑列表
    """
    path = []
    current = end

    # 從終點回溯到起點
    while current != start:
        path.append(current)
        current = predecessor[current]

    path.append(start)

    # 反轉路徑（從起點到終點）
    path.reverse()
    return path


def bfs_all_distances(graph: Graph, start: int) -> Dict[int, int]:
    """
    計算到所有頂點的距離（All Distances from Source）

    使用 BFS 計算從起點到所有可達頂點的最短距離。

    參數:
        graph: 圖物件
        start: 起始頂點

    回傳:
        字典，key 為頂點，value 為距離
        不可達的頂點不會出現在結果中

    時間複雜度：O(V + E)
    """
    visited: Set[int] = set([start])
    distance: Dict[int, int] = {start: 0}
    queue = deque([start])

    while queue:
        u = queue.popleft()

        for v in graph.get_neighbors(u):
            if v not in visited:
                visited.add(v)
                distance[v] = distance[u] + 1
                queue.append(v)

    return distance


def bfs_level_order(graph: Graph, start: int) -> List[List[int]]:
    """
    BFS 層序輸出（Level Order BFS）

    將頂點按照距離分層輸出。

    參數:
        graph: 圖物件
        start: 起始頂點

    回傳:
        二維列表，levels[i] 包含距離為 i 的所有頂點

    時間複雜度：O(V + E)
    """
    visited: Set[int] = set([start])
    levels: List[List[int]] = [[start]]
    current_level = [start]

    while current_level:
        next_level = []

        for u in current_level:
            for v in graph.get_neighbors(u):
                if v not in visited:
                    visited.add(v)
                    next_level.append(v)

        if next_level:
            levels.append(next_level)

        current_level = next_level

    return levels


# ============================================================
# 示範程式（Demo）
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("廣度優先搜尋示範（BFS Demo）")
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

    # 範例 1：BFS 遍歷
    print("\n【範例 1】BFS 遍歷")
    print("-" * 40)
    start = 0
    order = bfs_traversal(graph, start)
    print(f"從頂點 {start} 開始的 BFS 遍歷順序：{order}")

    # 範例 2：最短路徑
    print("\n【範例 2】BFS 最短路徑")
    print("-" * 40)
    start, end = 0, 5
    dist, path = bfs_shortest_path(graph, start, end)
    print(f"從 {start} 到 {end} 的最短距離：{dist}")
    print(f"最短路徑：{' → '.join(map(str, path))}")

    # 範例 3：到所有頂點的距離
    print("\n【範例 3】從起點到所有頂點的距離")
    print("-" * 40)
    distances = bfs_all_distances(graph, 0)
    for v in sorted(distances.keys()):
        print(f"  頂點 {v}: 距離 = {distances[v]}")

    # 範例 4：層序輸出
    print("\n【範例 4】BFS 層序輸出")
    print("-" * 40)
    levels = bfs_level_order(graph, 0)
    for i, level in enumerate(levels):
        print(f"  第 {i} 層（距離 = {i}）：{level}")

    # 範例 5：不連通的情況
    print("\n【範例 5】不可達的情況")
    print("-" * 40)
    # 新增一個孤立頂點
    graph.add_vertex(6)
    dist, path = bfs_shortest_path(graph, 0, 6)
    if dist == -1:
        print(f"頂點 0 無法到達頂點 6（圖不連通）")

    # 範例 6：有向圖
    print("\n【範例 6】有向圖的 BFS")
    print("-" * 40)
    directed_edges = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]
    directed_graph = build_graph_from_edges(directed_edges, directed=True)
    print("有向圖：")
    print(directed_graph)
    order = bfs_traversal(directed_graph, 0)
    print(f"從頂點 0 開始的 BFS 遍歷順序：{order}")
