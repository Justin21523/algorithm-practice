"""
BFS 與 DFS 單元測試（Unit Tests for BFS & DFS）

使用 pytest 測試框架。
執行方式：pytest tests/python/test_bfs_dfs.py -v
"""

import sys
import os

# 加入模組路徑
sys.path.insert(0, os.path.join(
    os.path.dirname(__file__),
    '../../08-graph-algorithms-basic/01-bfs-dfs/python'
))

import pytest
from graph_representation import Graph, build_graph_from_edges
from bfs import bfs_traversal, bfs_shortest_path, bfs_all_distances, bfs_level_order
from dfs import dfs_recursive, dfs_iterative, dfs_path_exists, dfs_find_path, dfs_all_vertices
from dfs_applications import (
    dfs_with_timestamps,
    has_cycle_directed,
    has_cycle_undirected,
    find_connected_components
)


class TestGraphRepresentation:
    """測試圖的表示法"""

    def test_undirected_graph_creation(self):
        """測試無向圖建立"""
        g = Graph(directed=False)
        g.add_edge(0, 1)
        g.add_edge(1, 2)

        assert g.num_vertices == 3
        assert g.num_edges == 2
        assert 1 in g.get_neighbors(0)
        assert 0 in g.get_neighbors(1)  # 無向圖有反向邊

    def test_directed_graph_creation(self):
        """測試有向圖建立"""
        g = Graph(directed=True)
        g.add_edge(0, 1)
        g.add_edge(1, 2)

        assert g.num_vertices == 3
        assert g.num_edges == 2
        assert 1 in g.get_neighbors(0)
        assert 0 not in g.get_neighbors(1)  # 有向圖無反向邊

    def test_build_from_edges(self):
        """測試從邊列表建立圖"""
        edges = [(0, 1), (1, 2), (2, 3)]
        g = build_graph_from_edges(edges, directed=False)

        assert g.num_vertices == 4
        assert g.num_edges == 3


class TestBFS:
    """測試 BFS 演算法"""

    @pytest.fixture
    def sample_graph(self):
        """建立測試用圖"""
        edges = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]
        return build_graph_from_edges(edges, directed=False)

    def test_bfs_traversal_visits_all_reachable(self, sample_graph):
        """測試 BFS 遍歷所有可達頂點"""
        order = bfs_traversal(sample_graph, 0)

        assert len(order) == 5
        assert set(order) == {0, 1, 2, 3, 4}
        assert order[0] == 0  # 起點必須是第一個

    def test_bfs_level_order(self, sample_graph):
        """測試 BFS 層序遍歷"""
        levels = bfs_level_order(sample_graph, 0)

        assert levels[0] == [0]
        assert set(levels[1]) == {1, 2}
        assert levels[2] == [3]
        assert levels[3] == [4]

    def test_bfs_shortest_path(self, sample_graph):
        """測試 BFS 最短路徑"""
        dist, path = bfs_shortest_path(sample_graph, 0, 4)

        assert dist == 3
        assert path[0] == 0
        assert path[-1] == 4
        assert len(path) == dist + 1

    def test_bfs_shortest_path_same_vertex(self, sample_graph):
        """測試起點終點相同的情況"""
        dist, path = bfs_shortest_path(sample_graph, 2, 2)

        assert dist == 0
        assert path == [2]

    def test_bfs_unreachable(self):
        """測試不可達的情況"""
        g = build_graph_from_edges([(0, 1)], num_vertices=3)
        dist, path = bfs_shortest_path(g, 0, 2)

        assert dist == -1
        assert path == []

    def test_bfs_all_distances(self, sample_graph):
        """測試計算到所有頂點的距離"""
        distances = bfs_all_distances(sample_graph, 0)

        assert distances[0] == 0
        assert distances[1] == 1
        assert distances[2] == 1
        assert distances[3] == 2
        assert distances[4] == 3


class TestDFS:
    """測試 DFS 演算法"""

    @pytest.fixture
    def sample_graph(self):
        """建立測試用圖"""
        edges = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]
        return build_graph_from_edges(edges, directed=False)

    def test_dfs_recursive_visits_all(self, sample_graph):
        """測試遞迴 DFS 遍歷所有可達頂點"""
        order = dfs_recursive(sample_graph, 0)

        assert len(order) == 5
        assert set(order) == {0, 1, 2, 3, 4}
        assert order[0] == 0

    def test_dfs_iterative_visits_all(self, sample_graph):
        """測試迭代 DFS 遍歷所有可達頂點"""
        order = dfs_iterative(sample_graph, 0)

        assert len(order) == 5
        assert set(order) == {0, 1, 2, 3, 4}
        assert order[0] == 0

    def test_dfs_path_exists(self, sample_graph):
        """測試路徑存在檢查"""
        assert dfs_path_exists(sample_graph, 0, 4) is True
        assert dfs_path_exists(sample_graph, 4, 0) is True

    def test_dfs_path_not_exists(self):
        """測試路徑不存在的情況"""
        g = build_graph_from_edges([(0, 1)], num_vertices=3)
        assert dfs_path_exists(g, 0, 2) is False

    def test_dfs_find_path(self, sample_graph):
        """測試 DFS 尋找路徑"""
        path = dfs_find_path(sample_graph, 0, 4)

        assert path is not None
        assert path[0] == 0
        assert path[-1] == 4

    def test_dfs_all_vertices_disconnected(self):
        """測試不連通圖的完整遍歷"""
        g = build_graph_from_edges([(0, 1), (2, 3)], num_vertices=4)
        order = dfs_all_vertices(g)

        assert len(order) == 4
        assert set(order) == {0, 1, 2, 3}


class TestDFSApplications:
    """測試 DFS 應用"""

    def test_timestamps(self):
        """測試時間戳記"""
        edges = [(0, 1), (0, 2), (1, 3)]
        g = build_graph_from_edges(edges, directed=True)

        discovery, finish = dfs_with_timestamps(g)

        # 驗證括號定理：發現時間 < 完成時間
        for v in g.vertices:
            assert discovery[v] < finish[v]

        # 驗證時間範圍
        all_times = list(discovery.values()) + list(finish.values())
        assert min(all_times) >= 1
        assert max(all_times) <= 2 * g.num_vertices

    def test_cycle_detection_directed_with_cycle(self):
        """測試有環的有向圖"""
        edges = [(0, 1), (1, 2), (2, 0)]
        g = build_graph_from_edges(edges, directed=True)

        assert has_cycle_directed(g) is True

    def test_cycle_detection_directed_dag(self):
        """測試 DAG（無環有向圖）"""
        edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
        g = build_graph_from_edges(edges, directed=True)

        assert has_cycle_directed(g) is False

    def test_cycle_detection_undirected_with_cycle(self):
        """測試有環的無向圖"""
        edges = [(0, 1), (1, 2), (2, 0)]
        g = build_graph_from_edges(edges, directed=False)

        assert has_cycle_undirected(g) is True

    def test_cycle_detection_undirected_tree(self):
        """測試樹（無環無向圖）"""
        edges = [(0, 1), (1, 2), (1, 3)]
        g = build_graph_from_edges(edges, directed=False)

        assert has_cycle_undirected(g) is False

    def test_connected_components(self):
        """測試連通分量"""
        edges = [(0, 1), (2, 3), (4, 5), (5, 6)]
        g = build_graph_from_edges(edges, num_vertices=8, directed=False)

        components = find_connected_components(g)

        assert len(components) == 4  # {0,1}, {2,3}, {4,5,6}, {7}

        # 驗證所有頂點都在某個分量中
        all_vertices = set()
        for comp in components:
            all_vertices.update(comp)
        assert all_vertices == {0, 1, 2, 3, 4, 5, 6, 7}


class TestEdgeCases:
    """測試邊界情況"""

    def test_single_vertex(self):
        """測試單一頂點"""
        g = Graph()
        g.add_vertex(0)

        assert bfs_traversal(g, 0) == [0]
        assert dfs_recursive(g, 0) == [0]

    def test_disconnected_start(self):
        """測試從孤立頂點開始"""
        g = build_graph_from_edges([(0, 1)], num_vertices=3)

        order = bfs_traversal(g, 2)
        assert order == [2]

    def test_self_loop(self):
        """測試自環"""
        g = Graph(directed=True)
        g.add_edge(0, 0)

        assert has_cycle_directed(g) is True


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
