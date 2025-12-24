/**
 * 廣度優先搜尋（Breadth-First Search, BFS）
 *
 * BFS 使用佇列（queue）實現層序遍歷（level-order traversal），
 * 從起點開始逐層向外擴展，適合用於尋找無權圖的最短路徑。
 *
 * 時間複雜度：O(V + E)
 * 空間複雜度：O(V)
 *
 * 參考：CLRS Chapter 22
 */

const { Graph, buildGraphFromEdges } = require('./graph');

/**
 * BFS 遍歷（BFS Traversal）
 *
 * 從起始頂點開始，以層序方式訪問所有可達頂點。
 *
 * @param {Graph} graph - 圖物件
 * @param {number} start - 起始頂點（source vertex）
 * @returns {number[]} 遍歷順序的頂點列表
 */
function bfsTraversal(graph, start) {
    const traversalOrder = [];
    const n = graph.getNumVertices();

    // 已訪問集合（visited set）：避免重複訪問
    const visited = new Set();

    // 初始化佇列（queue），將起始頂點加入
    const queue = [start];
    visited.add(start);

    // BFS 主迴圈（main loop）
    while (queue.length > 0) {
        // 從佇列前端取出頂點（dequeue）
        const u = queue.shift();
        traversalOrder.push(u);

        // 遍歷所有鄰居（neighbors）
        for (const v of graph.getNeighbors(u)) {
            // 若鄰居尚未訪問，加入佇列
            if (!visited.has(v)) {
                visited.add(v);
                queue.push(v);
            }
        }
    }

    return traversalOrder;
}

/**
 * BFS 最短路徑（BFS Shortest Path）
 *
 * 在無權圖中找出從 start 到 end 的最短路徑。
 *
 * @param {Graph} graph - 圖物件
 * @param {number} start - 起始頂點（source）
 * @param {number} end - 目標頂點（destination）
 * @returns {{distance: number, path: number[]}} 距離和路徑，若不可達則距離為 -1
 */
function bfsShortestPath(graph, start, end) {
    // 若起點就是終點
    if (start === end) {
        return { distance: 0, path: [start] };
    }

    const n = graph.getNumVertices();

    // 已訪問集合
    const visited = new Set([start]);

    // 距離 Map（distance）
    const distance = new Map([[start, 0]]);

    // 前驅節點（predecessor）：用於重建路徑
    const predecessor = new Map();

    // 初始化佇列
    const queue = [start];

    while (queue.length > 0) {
        const u = queue.shift();

        for (const v of graph.getNeighbors(u)) {
            if (!visited.has(v)) {
                visited.add(v);
                distance.set(v, distance.get(u) + 1);
                predecessor.set(v, u);
                queue.push(v);

                // 若找到目標頂點，重建路徑並回傳
                if (v === end) {
                    const path = reconstructPath(predecessor, start, end);
                    return { distance: distance.get(end), path };
                }
            }
        }
    }

    // 若無法到達目標頂點
    return { distance: -1, path: [] };
}

/**
 * 重建路徑（Reconstruct Path）
 */
function reconstructPath(predecessor, start, end) {
    const path = [];
    let current = end;

    while (current !== start) {
        path.push(current);
        current = predecessor.get(current);
    }
    path.push(start);

    return path.reverse();
}

/**
 * 計算到所有頂點的距離（All Distances from Source）
 *
 * @param {Graph} graph - 圖物件
 * @param {number} start - 起始頂點
 * @returns {Map<number, number>} 距離 Map
 */
function bfsAllDistances(graph, start) {
    const visited = new Set([start]);
    const distance = new Map([[start, 0]]);
    const queue = [start];

    while (queue.length > 0) {
        const u = queue.shift();

        for (const v of graph.getNeighbors(u)) {
            if (!visited.has(v)) {
                visited.add(v);
                distance.set(v, distance.get(u) + 1);
                queue.push(v);
            }
        }
    }

    return distance;
}

/**
 * BFS 層序輸出（Level Order BFS）
 *
 * @param {Graph} graph - 圖物件
 * @param {number} start - 起始頂點
 * @returns {number[][]} 二維陣列，levels[i] 包含距離為 i 的所有頂點
 */
function bfsLevelOrder(graph, start) {
    const visited = new Set([start]);
    const levels = [];
    let currentLevel = [start];

    while (currentLevel.length > 0) {
        levels.push([...currentLevel]);
        const nextLevel = [];

        for (const u of currentLevel) {
            for (const v of graph.getNeighbors(u)) {
                if (!visited.has(v)) {
                    visited.add(v);
                    nextLevel.push(v);
                }
            }
        }

        currentLevel = nextLevel;
    }

    return levels;
}

// 匯出模組
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        bfsTraversal,
        bfsShortestPath,
        bfsAllDistances,
        bfsLevelOrder
    };
}

// ============================================================
// 示範程式（Demo）
// ============================================================

if (require.main === module) {
    console.log('='.repeat(50));
    console.log('廣度優先搜尋示範（BFS Demo）');
    console.log('='.repeat(50));

    // 建立範例圖
    const edges = [
        [0, 1], [0, 3],
        [1, 2], [1, 3],
        [2, 4],
        [3, 4],
        [4, 5]
    ];
    const graph = buildGraphFromEdges(edges, 6, false);

    console.log('\n圖的結構：');
    graph.print();

    // 範例 1：BFS 遍歷
    console.log('\n【範例 1】BFS 遍歷');
    console.log('-'.repeat(40));
    const order = bfsTraversal(graph, 0);
    console.log(`從頂點 0 開始的 BFS 遍歷順序：[${order.join(' → ')}]`);

    // 範例 2：最短路徑
    console.log('\n【範例 2】BFS 最短路徑');
    console.log('-'.repeat(40));
    const result = bfsShortestPath(graph, 0, 5);
    console.log(`從 0 到 5 的最短距離：${result.distance}`);
    console.log(`最短路徑：[${result.path.join(' → ')}]`);

    // 範例 3：到所有頂點的距離
    console.log('\n【範例 3】從起點到所有頂點的距離');
    console.log('-'.repeat(40));
    const distances = bfsAllDistances(graph, 0);
    for (let v = 0; v < graph.getNumVertices(); v++) {
        const dist = distances.has(v) ? distances.get(v) : -1;
        console.log(`  頂點 ${v}: 距離 = ${dist}`);
    }

    // 範例 4：層序輸出
    console.log('\n【範例 4】BFS 層序輸出');
    console.log('-'.repeat(40));
    const levels = bfsLevelOrder(graph, 0);
    levels.forEach((level, i) => {
        console.log(`  第 ${i} 層（距離 = ${i}）：[${level.join(', ')}]`);
    });
}
