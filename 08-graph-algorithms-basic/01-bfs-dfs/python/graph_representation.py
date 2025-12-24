"""
圖的表示法（Graph Representation）

本模組提供圖的鄰接串列（adjacency list）表示法實作。
支援有向圖（directed graph）與無向圖（undirected graph）。

時間複雜度：
- 新增頂點（add vertex）：O(1)
- 新增邊（add edge）：O(1)
- 查詢鄰居（get neighbors）：O(1)

空間複雜度：O(V + E)
"""

from collections import defaultdict
from typing import List, Dict, Set, Optional, Iterator


class Graph:
    """
    圖的鄰接串列表示法（Adjacency List Representation）

    使用字典（dictionary）儲存每個頂點的鄰居列表。
    """

    def __init__(self, directed: bool = False):
        """
        初始化圖（Initialize Graph）

        參數（Parameters）:
            directed: 是否為有向圖（directed graph）
                     True = 有向圖, False = 無向圖
        """
        # 使用 defaultdict 自動初始化空列表
        # 鄰接串列（adjacency list）：key = 頂點, value = 鄰居列表
        self.adj: Dict[int, List[int]] = defaultdict(list)

        # 記錄是否為有向圖
        self.directed = directed

        # 記錄所有頂點（包含沒有出邊的頂點）
        self._vertices: Set[int] = set()

    def add_vertex(self, v: int) -> None:
        """
        新增頂點（Add Vertex）

        即使頂點沒有邊，也會被記錄。

        參數:
            v: 頂點編號
        """
        self._vertices.add(v)
        # 確保該頂點在 adj 中存在（即使沒有鄰居）
        if v not in self.adj:
            self.adj[v] = []

    def add_edge(self, u: int, v: int) -> None:
        """
        新增邊（Add Edge）

        對於有向圖：新增 u → v
        對於無向圖：新增 u — v（雙向）

        參數:
            u: 起始頂點（source vertex）
            v: 目標頂點（target vertex）
        """
        # 記錄頂點
        self._vertices.add(u)
        self._vertices.add(v)

        # 新增邊 u → v
        self.adj[u].append(v)

        # 若為無向圖（undirected），也要加反向邊
        if not self.directed:
            self.adj[v].append(u)

    def get_neighbors(self, v: int) -> List[int]:
        """
        取得頂點的所有鄰居（Get Neighbors）

        參數:
            v: 頂點編號

        回傳:
            鄰居列表（list of neighbors）
        """
        return self.adj.get(v, [])

    def has_edge(self, u: int, v: int) -> bool:
        """
        檢查邊是否存在（Check Edge Existence）

        時間複雜度：O(degree(u))

        參數:
            u: 起始頂點
            v: 目標頂點

        回傳:
            True 若邊存在，否則 False
        """
        return v in self.adj.get(u, [])

    @property
    def vertices(self) -> Set[int]:
        """
        取得所有頂點（Get All Vertices）

        回傳:
            頂點集合
        """
        return self._vertices

    @property
    def num_vertices(self) -> int:
        """
        取得頂點數量（Number of Vertices）

        回傳:
            頂點數 V
        """
        return len(self._vertices)

    @property
    def num_edges(self) -> int:
        """
        取得邊的數量（Number of Edges）

        回傳:
            邊數 E
        """
        total = sum(len(neighbors) for neighbors in self.adj.values())
        # 無向圖每條邊被計算兩次
        return total if self.directed else total // 2

    def __iter__(self) -> Iterator[int]:
        """
        迭代所有頂點（Iterate Over Vertices）
        """
        return iter(self._vertices)

    def __str__(self) -> str:
        """
        輸出圖的字串表示（String Representation）
        """
        graph_type = "有向圖" if self.directed else "無向圖"
        lines = [f"{graph_type}（{self.num_vertices} 頂點, {self.num_edges} 邊）:"]

        for v in sorted(self._vertices):
            neighbors = sorted(self.adj[v])
            lines.append(f"  {v} → {neighbors}")

        return "\n".join(lines)


def build_graph_from_edges(
    edges: List[tuple],
    directed: bool = False,
    num_vertices: Optional[int] = None
) -> Graph:
    """
    從邊列表建構圖（Build Graph from Edge List）

    參數:
        edges: 邊的列表，每個元素為 (u, v) 表示一條邊
        directed: 是否為有向圖
        num_vertices: 若提供，會確保頂點 0 到 num_vertices-1 都存在

    回傳:
        建構好的 Graph 物件

    範例:
        >>> edges = [(0, 1), (1, 2), (2, 0)]
        >>> g = build_graph_from_edges(edges)
    """
    graph = Graph(directed=directed)

    # 如果指定頂點數，先新增所有頂點
    if num_vertices is not None:
        for v in range(num_vertices):
            graph.add_vertex(v)

    # 新增所有邊
    for u, v in edges:
        graph.add_edge(u, v)

    return graph


# ============================================================
# 示範程式（Demo）
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("圖的表示法示範（Graph Representation Demo）")
    print("=" * 60)

    # 範例 1：無向圖（Undirected Graph）
    print("\n【範例 1】無向圖")
    print("-" * 40)

    # 建立無向圖
    #     0 --- 1
    #     |     |
    #     3 --- 2
    undirected_edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    g1 = build_graph_from_edges(undirected_edges, directed=False)

    print(g1)
    print(f"\n頂點 1 的鄰居：{g1.get_neighbors(1)}")
    print(f"邊 (0, 1) 存在？{g1.has_edge(0, 1)}")
    print(f"邊 (0, 2) 存在？{g1.has_edge(0, 2)}")

    # 範例 2：有向圖（Directed Graph）
    print("\n【範例 2】有向圖")
    print("-" * 40)

    # 建立有向圖
    #     0 → 1
    #     ↓   ↓
    #     3 ← 2
    directed_edges = [(0, 1), (0, 3), (1, 2), (2, 3)]
    g2 = build_graph_from_edges(directed_edges, directed=True)

    print(g2)
    print(f"\n頂點 0 的鄰居（出邊）：{g2.get_neighbors(0)}")
    print(f"邊 (0, 1) 存在？{g2.has_edge(0, 1)}")
    print(f"邊 (1, 0) 存在？{g2.has_edge(1, 0)}")  # 有向圖中反向不存在

    # 範例 3：含孤立頂點（Isolated Vertex）
    print("\n【範例 3】含孤立頂點的圖")
    print("-" * 40)

    g3 = build_graph_from_edges([(0, 1)], num_vertices=4)
    print(g3)
    print(f"頂點 2 的鄰居：{g3.get_neighbors(2)}")  # 空列表
