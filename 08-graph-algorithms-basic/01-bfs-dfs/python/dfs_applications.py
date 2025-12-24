"""
DFS 應用（DFS Applications）

本模組展示 DFS 的各種重要應用：
1. 時間戳記（Timestamps）與邊的分類（Edge Classification）
2. 環路檢測（Cycle Detection）
3. 連通分量（Connected Components）

時間複雜度：O(V + E)
空間複雜度：O(V)

參考：CLRS Chapter 22
"""

from typing import List, Set, Dict, Tuple, Optional
from enum import Enum
from graph_representation import Graph, build_graph_from_edges


class Color(Enum):
    """
    頂點顏色（Vertex Color）

    用於 DFS 過程中標記頂點狀態：
    - WHITE: 尚未發現（not discovered）
    - GRAY: 已發現但未完成（discovered but not finished）
    - BLACK: 已完成（finished）
    """
    WHITE = 0  # 未訪問
    GRAY = 1   # 訪問中（在遞迴堆疊中）
    BLACK = 2  # 已完成


class EdgeType(Enum):
    """
    邊的類型（Edge Type）

    DFS 過程中將邊分為四類：
    - TREE: 樹邊，DFS 樹中的邊
    - BACK: 反向邊，指向祖先（代表有環）
    - FORWARD: 前向邊，指向後代的非樹邊
    - CROSS: 交叉邊，其他情況
    """
    TREE = "樹邊(Tree)"
    BACK = "反向邊(Back)"
    FORWARD = "前向邊(Forward)"
    CROSS = "交叉邊(Cross)"


def dfs_with_timestamps(graph: Graph) -> Tuple[Dict[int, int], Dict[int, int]]:
    """
    DFS 時間戳記（DFS with Timestamps）

    記錄每個頂點的發現時間（discovery time）和完成時間（finish time）。

    參數:
        graph: 圖物件

    回傳:
        (discovery, finish) 元組：
        - discovery[v]: 頂點 v 的發現時間
        - finish[v]: 頂點 v 的完成時間

    時間戳記的性質（Parenthesis Theorem）：
    對於任意兩頂點 u, v，以下三種情況恰有一種成立：
    1. [d[u], f[u]] 與 [d[v], f[v]] 完全不相交
    2. [d[u], f[u]] 完全包含於 [d[v], f[v]]
    3. [d[v], f[v]] 完全包含於 [d[u], f[u]]
    """
    # 頂點顏色（vertex color）
    color: Dict[int, Color] = {v: Color.WHITE for v in graph.vertices}

    # 發現時間（discovery time）
    discovery: Dict[int, int] = {}

    # 完成時間（finish time）
    finish: Dict[int, int] = {}

    # 全域時間計數器（global time counter）
    time = [0]  # 使用列表以便在內部函數中修改

    def dfs_visit(u: int) -> None:
        """DFS 訪問函數，記錄時間戳記"""
        # 發現頂點 u（discover vertex u）
        time[0] += 1
        discovery[u] = time[0]
        color[u] = Color.GRAY

        # 探索所有鄰居
        for v in graph.get_neighbors(u):
            if color[v] == Color.WHITE:
                dfs_visit(v)

        # 完成頂點 u（finish vertex u）
        color[u] = Color.BLACK
        time[0] += 1
        finish[u] = time[0]

    # 對所有頂點進行 DFS
    for vertex in sorted(graph.vertices):
        if color[vertex] == Color.WHITE:
            dfs_visit(vertex)

    return discovery, finish


def classify_edges(graph: Graph) -> Dict[Tuple[int, int], EdgeType]:
    """
    邊的分類（Edge Classification）

    將圖中的所有邊分類為：樹邊、反向邊、前向邊、交叉邊。

    參數:
        graph: 圖物件（通常為有向圖）

    回傳:
        字典，key 為邊 (u, v)，value 為邊的類型

    邊的判定規則：
    - 樹邊（Tree Edge）：v 是第一次被發現
    - 反向邊（Back Edge）：v 已發現但未完成（GRAY）
    - 前向邊（Forward Edge）：v 已完成且 d[u] < d[v]
    - 交叉邊（Cross Edge）：v 已完成且 d[u] > d[v]
    """
    color: Dict[int, Color] = {v: Color.WHITE for v in graph.vertices}
    discovery: Dict[int, int] = {}
    edge_types: Dict[Tuple[int, int], EdgeType] = {}
    time = [0]

    def dfs_visit(u: int) -> None:
        time[0] += 1
        discovery[u] = time[0]
        color[u] = Color.GRAY

        for v in graph.get_neighbors(u):
            edge = (u, v)

            if color[v] == Color.WHITE:
                # 樹邊：v 尚未被發現
                edge_types[edge] = EdgeType.TREE
                dfs_visit(v)

            elif color[v] == Color.GRAY:
                # 反向邊：v 正在處理中（是 u 的祖先）
                edge_types[edge] = EdgeType.BACK

            else:  # color[v] == Color.BLACK
                # v 已完成處理
                if discovery[u] < discovery[v]:
                    # 前向邊：u 比 v 早發現，v 是 u 的後代
                    edge_types[edge] = EdgeType.FORWARD
                else:
                    # 交叉邊：其他情況
                    edge_types[edge] = EdgeType.CROSS

        color[u] = Color.BLACK

    for vertex in sorted(graph.vertices):
        if color[vertex] == Color.WHITE:
            dfs_visit(vertex)

    return edge_types


def has_cycle_directed(graph: Graph) -> bool:
    """
    有向圖環路檢測（Cycle Detection in Directed Graph）

    使用 DFS 檢測有向圖是否存在環路。
    環路存在 ⟺ 存在反向邊（back edge）

    參數:
        graph: 有向圖

    回傳:
        True 若存在環路，否則 False

    時間複雜度：O(V + E)
    """
    color: Dict[int, Color] = {v: Color.WHITE for v in graph.vertices}

    def dfs_visit(u: int) -> bool:
        """回傳 True 若發現環路"""
        color[u] = Color.GRAY

        for v in graph.get_neighbors(u):
            if color[v] == Color.GRAY:
                # 發現反向邊，存在環路！
                return True
            if color[v] == Color.WHITE:
                if dfs_visit(v):
                    return True

        color[u] = Color.BLACK
        return False

    for vertex in graph.vertices:
        if color[vertex] == Color.WHITE:
            if dfs_visit(vertex):
                return True

    return False


def has_cycle_undirected(graph: Graph) -> bool:
    """
    無向圖環路檢測（Cycle Detection in Undirected Graph）

    使用 DFS 檢測無向圖是否存在環路。
    需要記錄父節點，避免將 u-v-u 誤判為環。

    參數:
        graph: 無向圖

    回傳:
        True 若存在環路，否則 False

    時間複雜度：O(V + E)
    """
    visited: Set[int] = set()

    def dfs_visit(u: int, parent: Optional[int]) -> bool:
        """回傳 True 若發現環路"""
        visited.add(u)

        for v in graph.get_neighbors(u):
            if v not in visited:
                if dfs_visit(v, u):
                    return True
            elif v != parent:
                # 訪問到已訪問的非父節點，發現環路！
                return True

        return False

    for vertex in graph.vertices:
        if vertex not in visited:
            if dfs_visit(vertex, None):
                return True

    return False


def find_connected_components(graph: Graph) -> List[List[int]]:
    """
    尋找連通分量（Find Connected Components）

    使用 DFS 找出無向圖的所有連通分量。

    參數:
        graph: 無向圖

    回傳:
        二維列表，每個子列表是一個連通分量的頂點

    時間複雜度：O(V + E)
    """
    visited: Set[int] = set()
    components: List[List[int]] = []

    def dfs_visit(u: int, component: List[int]) -> None:
        visited.add(u)
        component.append(u)

        for v in graph.get_neighbors(u):
            if v not in visited:
                dfs_visit(v, component)

    for vertex in sorted(graph.vertices):
        if vertex not in visited:
            component: List[int] = []
            dfs_visit(vertex, component)
            components.append(component)

    return components


# ============================================================
# 示範程式（Demo）
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("DFS 應用示範（DFS Applications Demo）")
    print("=" * 60)

    # 範例 1：時間戳記
    print("\n【範例 1】DFS 時間戳記")
    print("-" * 40)

    # 建立有向圖
    #     0 → 1 → 3
    #     ↓   ↓
    #     2 → 4
    directed_edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 4)]
    g1 = build_graph_from_edges(directed_edges, directed=True)
    print("有向圖：")
    print(g1)

    discovery, finish = dfs_with_timestamps(g1)
    print("\n時間戳記：")
    print(f"{'頂點':<6} {'發現時間(d)':<12} {'完成時間(f)':<12}")
    print("-" * 30)
    for v in sorted(g1.vertices):
        print(f"{v:<6} {discovery[v]:<12} {finish[v]:<12}")

    # 範例 2：邊的分類
    print("\n【範例 2】邊的分類")
    print("-" * 40)

    # 建立含環的有向圖
    #     0 → 1
    #     ↓   ↓
    #     2 ← 3
    #     ↑___↓ (3 → 0 形成環)
    cycle_edges = [(0, 1), (0, 2), (1, 3), (3, 2), (3, 0)]
    g2 = build_graph_from_edges(cycle_edges, directed=True)
    print("有向圖（含環）：")
    print(g2)

    edge_types = classify_edges(g2)
    print("\n邊的分類：")
    for edge, etype in sorted(edge_types.items()):
        print(f"  {edge[0]} → {edge[1]}: {etype.value}")

    # 範例 3：環路檢測
    print("\n【範例 3】環路檢測")
    print("-" * 40)

    # 有向圖 - 有環
    print(f"有向圖 g2 是否有環？{has_cycle_directed(g2)}")

    # 有向圖 - 無環（DAG）
    dag_edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
    dag = build_graph_from_edges(dag_edges, directed=True)
    print(f"DAG 是否有環？{has_cycle_directed(dag)}")

    # 無向圖 - 有環
    undirected_cycle = build_graph_from_edges(
        [(0, 1), (1, 2), (2, 0)], directed=False
    )
    print(f"無向圖（三角形）是否有環？{has_cycle_undirected(undirected_cycle)}")

    # 無向圖 - 無環（樹）
    tree = build_graph_from_edges(
        [(0, 1), (1, 2), (1, 3)], directed=False
    )
    print(f"無向圖（樹）是否有環？{has_cycle_undirected(tree)}")

    # 範例 4：連通分量
    print("\n【範例 4】連通分量")
    print("-" * 40)

    # 不連通的無向圖
    disconnected = build_graph_from_edges(
        [(0, 1), (1, 2), (3, 4), (5, 6), (6, 7)],
        directed=False,
        num_vertices=9  # 頂點 8 是孤立的
    )
    print("不連通的無向圖：")
    print(disconnected)

    components = find_connected_components(disconnected)
    print(f"\n共有 {len(components)} 個連通分量：")
    for i, comp in enumerate(components, 1):
        print(f"  分量 {i}: {comp}")

    # 範例 5：括號定理視覺化
    print("\n【範例 5】括號定理視覺化")
    print("-" * 40)

    discovery, finish = dfs_with_timestamps(g1)
    max_time = max(finish.values())

    print("時間線（括號表示）：")
    for v in sorted(g1.vertices):
        d, f = discovery[v], finish[v]
        line = "." * (d - 1) + "(" + "=" * (f - d - 1) + ")" + "." * (max_time - f)
        print(f"  頂點 {v}: {line}  [{d}, {f}]")
