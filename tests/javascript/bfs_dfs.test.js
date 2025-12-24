/**
 * BFS 與 DFS 單元測試（Unit Tests for BFS & DFS）
 *
 * 使用 Jest 測試框架。
 * 執行方式：npm test
 */

const { Graph, buildGraphFromEdges } = require('../../08-graph-algorithms-basic/01-bfs-dfs/javascript/graph');
const {
    bfsTraversal,
    bfsShortestPath,
    bfsAllDistances,
    bfsLevelOrder
} = require('../../08-graph-algorithms-basic/01-bfs-dfs/javascript/bfs');
const {
    dfsRecursive,
    dfsIterative,
    hasCycleDirected,
    hasCycleUndirected,
    findConnectedComponents,
    dfsWithTimestamps
} = require('../../08-graph-algorithms-basic/01-bfs-dfs/javascript/dfs');

describe('Graph Representation', () => {
    test('should create undirected graph correctly', () => {
        const g = new Graph(3, false);
        g.addEdge(0, 1);
        g.addEdge(1, 2);

        expect(g.getNumVertices()).toBe(3);
        expect(g.getNumEdges()).toBe(2);
        expect(g.getNeighbors(0)).toContain(1);
        expect(g.getNeighbors(1)).toContain(0); // 無向圖有反向邊
    });

    test('should create directed graph correctly', () => {
        const g = new Graph(3, true);
        g.addEdge(0, 1);
        g.addEdge(1, 2);

        expect(g.getNumVertices()).toBe(3);
        expect(g.getNumEdges()).toBe(2);
        expect(g.getNeighbors(0)).toContain(1);
        expect(g.getNeighbors(1)).not.toContain(0); // 有向圖無反向邊
    });

    test('should build graph from edges', () => {
        const edges = [[0, 1], [1, 2], [2, 3]];
        const g = buildGraphFromEdges(edges, 4, false);

        expect(g.getNumVertices()).toBe(4);
        expect(g.getNumEdges()).toBe(3);
    });
});

describe('BFS', () => {
    let sampleGraph;

    beforeEach(() => {
        const edges = [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4]];
        sampleGraph = buildGraphFromEdges(edges, 5, false);
    });

    test('should visit all reachable vertices', () => {
        const order = bfsTraversal(sampleGraph, 0);

        expect(order.length).toBe(5);
        expect(new Set(order)).toEqual(new Set([0, 1, 2, 3, 4]));
        expect(order[0]).toBe(0); // 起點必須是第一個
    });

    test('should return correct level order', () => {
        const levels = bfsLevelOrder(sampleGraph, 0);

        expect(levels[0]).toEqual([0]);
        expect(new Set(levels[1])).toEqual(new Set([1, 2]));
        expect(levels[2]).toEqual([3]);
        expect(levels[3]).toEqual([4]);
    });

    test('should find shortest path', () => {
        const result = bfsShortestPath(sampleGraph, 0, 4);

        expect(result.distance).toBe(3);
        expect(result.path[0]).toBe(0);
        expect(result.path[result.path.length - 1]).toBe(4);
        expect(result.path.length).toBe(result.distance + 1);
    });

    test('should handle same start and end vertex', () => {
        const result = bfsShortestPath(sampleGraph, 2, 2);

        expect(result.distance).toBe(0);
        expect(result.path).toEqual([2]);
    });

    test('should return -1 for unreachable vertex', () => {
        const g = buildGraphFromEdges([[0, 1]], 3, false);
        const result = bfsShortestPath(g, 0, 2);

        expect(result.distance).toBe(-1);
        expect(result.path).toEqual([]);
    });

    test('should calculate all distances correctly', () => {
        const distances = bfsAllDistances(sampleGraph, 0);

        expect(distances.get(0)).toBe(0);
        expect(distances.get(1)).toBe(1);
        expect(distances.get(2)).toBe(1);
        expect(distances.get(3)).toBe(2);
        expect(distances.get(4)).toBe(3);
    });
});

describe('DFS', () => {
    let sampleGraph;

    beforeEach(() => {
        const edges = [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4]];
        sampleGraph = buildGraphFromEdges(edges, 5, false);
    });

    test('recursive DFS should visit all reachable vertices', () => {
        const order = dfsRecursive(sampleGraph, 0);

        expect(order.length).toBe(5);
        expect(new Set(order)).toEqual(new Set([0, 1, 2, 3, 4]));
        expect(order[0]).toBe(0);
    });

    test('iterative DFS should visit all reachable vertices', () => {
        const order = dfsIterative(sampleGraph, 0);

        expect(order.length).toBe(5);
        expect(new Set(order)).toEqual(new Set([0, 1, 2, 3, 4]));
        expect(order[0]).toBe(0);
    });

    test('should detect cycle in directed graph with cycle', () => {
        const edges = [[0, 1], [1, 2], [2, 0]];
        const g = buildGraphFromEdges(edges, 3, true);

        expect(hasCycleDirected(g)).toBe(true);
    });

    test('should not detect cycle in DAG', () => {
        const edges = [[0, 1], [0, 2], [1, 3], [2, 3]];
        const g = buildGraphFromEdges(edges, 4, true);

        expect(hasCycleDirected(g)).toBe(false);
    });

    test('should detect cycle in undirected graph with cycle', () => {
        const edges = [[0, 1], [1, 2], [2, 0]];
        const g = buildGraphFromEdges(edges, 3, false);

        expect(hasCycleUndirected(g)).toBe(true);
    });

    test('should not detect cycle in tree', () => {
        const edges = [[0, 1], [1, 2], [1, 3]];
        const g = buildGraphFromEdges(edges, 4, false);

        expect(hasCycleUndirected(g)).toBe(false);
    });

    test('should find connected components', () => {
        const edges = [[0, 1], [2, 3], [4, 5], [5, 6]];
        const g = buildGraphFromEdges(edges, 8, false);

        const components = findConnectedComponents(g);

        expect(components.length).toBe(4); // {0,1}, {2,3}, {4,5,6}, {7}

        // 驗證所有頂點都在某個分量中
        const allVertices = new Set();
        components.forEach(comp => comp.forEach(v => allVertices.add(v)));
        expect(allVertices).toEqual(new Set([0, 1, 2, 3, 4, 5, 6, 7]));
    });

    test('should compute timestamps correctly', () => {
        const edges = [[0, 1], [0, 2], [1, 3]];
        const g = buildGraphFromEdges(edges, 4, true);

        const { discovery, finish } = dfsWithTimestamps(g);

        // 驗證括號定理：發現時間 < 完成時間
        for (let v = 0; v < 4; v++) {
            expect(discovery.get(v)).toBeLessThan(finish.get(v));
        }
    });
});

describe('Edge Cases', () => {
    test('should handle single vertex', () => {
        const g = new Graph(1, false);

        expect(bfsTraversal(g, 0)).toEqual([0]);
        expect(dfsRecursive(g, 0)).toEqual([0]);
    });

    test('should handle disconnected start vertex', () => {
        const g = buildGraphFromEdges([[0, 1]], 3, false);

        const order = bfsTraversal(g, 2);
        expect(order).toEqual([2]);
    });
});
