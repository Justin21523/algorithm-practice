/**
 * 深度優先搜尋（Depth-First Search, DFS）
 *
 * DFS 使用堆疊（stack）或遞迴實現深度優先遍歷，
 * 盡可能深入探索，直到無路可走再回溯（backtrack）。
 *
 * 時間複雜度：O(V + E)
 * 空間複雜度：O(V)
 *
 * 參考：CLRS Chapter 22
 */

const { Graph, buildGraphFromEdges } = require('./graph');

/**
 * DFS 遞迴版本（Recursive DFS）
 *
 * 使用系統呼叫堆疊（call stack）實現 DFS。
 *
 * @param {Graph} graph - 圖物件
 * @param {number} start - 起始頂點
 * @returns {number[]} 遍歷順序的頂點列表
 */
function dfsRecursive(graph, start) {
    const visited = new Set();
    const traversalOrder = [];

    function dfsVisit(u) {
        // 標記為已訪問（mark as visited）
        visited.add(u);
        traversalOrder.push(u);

        // 遍歷所有鄰居（explore neighbors）
        for (const v of graph.getNeighbors(u)) {
            if (!visited.has(v)) {
                // 遞迴呼叫（recursive call）
                dfsVisit(v);
            }
        }
    }

    dfsVisit(start);
    return traversalOrder;
}

/**
 * DFS 迭代版本（Iterative DFS）
 *
 * 使用顯式堆疊（explicit stack）實現 DFS。
 *
 * @param {Graph} graph - 圖物件
 * @param {number} start - 起始頂點
 * @returns {number[]} 遍歷順序的頂點列表
 */
function dfsIterative(graph, start) {
    const visited = new Set();
    const traversalOrder = [];

    // 使用陣列作為堆疊（stack）
    const stack = [start];

    while (stack.length > 0) {
        // 從堆疊頂端取出頂點（pop）
        const u = stack.pop();

        // 若已訪問過，跳過
        if (visited.has(u)) {
            continue;
        }

        // 標記為已訪問
        visited.add(u);
        traversalOrder.push(u);

        // 將未訪問的鄰居加入堆疊（反向加入以維持順序）
        const neighbors = graph.getNeighbors(u);
        for (let i = neighbors.length - 1; i >= 0; i--) {
            const v = neighbors[i];
            if (!visited.has(v)) {
                stack.push(v);
            }
        }
    }

    return traversalOrder;
}

/**
 * 遍歷整個圖的所有頂點（DFS All Vertices）
 *
 * @param {Graph} graph - 圖物件
 * @returns {number[]} 遍歷順序的頂點列表（包含所有頂點）
 */
function dfsAllVertices(graph) {
    const visited = new Set();
    const traversalOrder = [];

    function dfsVisit(u) {
        visited.add(u);
        traversalOrder.push(u);

        for (const v of graph.getNeighbors(u)) {
            if (!visited.has(v)) {
                dfsVisit(v);
            }
        }
    }

    for (let v = 0; v < graph.getNumVertices(); v++) {
        if (!visited.has(v)) {
            dfsVisit(v);
        }
    }

    return traversalOrder;
}

/**
 * 有向圖環路檢測（Cycle Detection in Directed Graph）
 *
 * @param {Graph} graph - 有向圖
 * @returns {boolean} true 若存在環路，否則 false
 */
function hasCycleDirected(graph) {
    const WHITE = 0, GRAY = 1, BLACK = 2;
    const color = new Map();

    for (let v = 0; v < graph.getNumVertices(); v++) {
        color.set(v, WHITE);
    }

    function dfsVisit(u) {
        color.set(u, GRAY);

        for (const v of graph.getNeighbors(u)) {
            if (color.get(v) === GRAY) {
                // 發現反向邊，存在環路！
                return true;
            }
            if (color.get(v) === WHITE) {
                if (dfsVisit(v)) {
                    return true;
                }
            }
        }

        color.set(u, BLACK);
        return false;
    }

    for (let v = 0; v < graph.getNumVertices(); v++) {
        if (color.get(v) === WHITE) {
            if (dfsVisit(v)) {
                return true;
            }
        }
    }

    return false;
}

/**
 * 無向圖環路檢測（Cycle Detection in Undirected Graph）
 *
 * @param {Graph} graph - 無向圖
 * @returns {boolean} true 若存在環路，否則 false
 */
function hasCycleUndirected(graph) {
    const visited = new Set();

    function dfsVisit(u, parent) {
        visited.add(u);

        for (const v of graph.getNeighbors(u)) {
            if (!visited.has(v)) {
                if (dfsVisit(v, u)) {
                    return true;
                }
            } else if (v !== parent) {
                // 訪問到已訪問的非父節點，發現環路！
                return true;
            }
        }

        return false;
    }

    for (let v = 0; v < graph.getNumVertices(); v++) {
        if (!visited.has(v)) {
            if (dfsVisit(v, -1)) {
                return true;
            }
        }
    }

    return false;
}

/**
 * 尋找連通分量（Find Connected Components）
 *
 * @param {Graph} graph - 無向圖
 * @returns {number[][]} 二維陣列，每個子陣列是一個連通分量的頂點
 */
function findConnectedComponents(graph) {
    const visited = new Set();
    const components = [];

    function dfsVisit(u, component) {
        visited.add(u);
        component.push(u);

        for (const v of graph.getNeighbors(u)) {
            if (!visited.has(v)) {
                dfsVisit(v, component);
            }
        }
    }

    for (let v = 0; v < graph.getNumVertices(); v++) {
        if (!visited.has(v)) {
            const component = [];
            dfsVisit(v, component);
            components.push(component);
        }
    }

    return components;
}

/**
 * DFS 時間戳記（DFS with Timestamps）
 *
 * @param {Graph} graph - 圖物件
 * @returns {{discovery: Map, finish: Map}} 發現時間和完成時間
 */
function dfsWithTimestamps(graph) {
    const visited = new Set();
    const discovery = new Map();
    const finish = new Map();
    let time = 0;

    function dfsVisit(u) {
        time++;
        discovery.set(u, time);
        visited.add(u);

        for (const v of graph.getNeighbors(u)) {
            if (!visited.has(v)) {
                dfsVisit(v);
            }
        }

        time++;
        finish.set(u, time);
    }

    for (let v = 0; v < graph.getNumVertices(); v++) {
        if (!visited.has(v)) {
            dfsVisit(v);
        }
    }

    return { discovery, finish };
}

// 匯出模組
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        dfsRecursive,
        dfsIterative,
        dfsAllVertices,
        hasCycleDirected,
        hasCycleUndirected,
        findConnectedComponents,
        dfsWithTimestamps
    };
}

// ============================================================
// 示範程式（Demo）
// ============================================================

if (require.main === module) {
    console.log('='.repeat(50));
    console.log('深度優先搜尋示範（DFS Demo）');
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

    // 範例 1：遞迴版 DFS
    console.log('\n【範例 1】DFS 遞迴版本');
    console.log('-'.repeat(40));
    let order = dfsRecursive(graph, 0);
    console.log(`從頂點 0 開始的 DFS 遍歷順序（遞迴）：[${order.join(' → ')}]`);

    // 範例 2：迭代版 DFS
    console.log('\n【範例 2】DFS 迭代版本');
    console.log('-'.repeat(40));
    order = dfsIterative(graph, 0);
    console.log(`從頂點 0 開始的 DFS 遍歷順序（迭代）：[${order.join(' → ')}]`);

    // 範例 3：時間戳記
    console.log('\n【範例 3】DFS 時間戳記');
    console.log('-'.repeat(40));
    const directedEdges = [[0, 1], [0, 2], [1, 3], [1, 4], [2, 4]];
    const directedGraph = buildGraphFromEdges(directedEdges, 5, true);
    console.log('有向圖：');
    directedGraph.print();

    const { discovery, finish } = dfsWithTimestamps(directedGraph);
    console.log('\n時間戳記：');
    console.log('頂點\t發現時間(d)\t完成時間(f)');
    console.log('-'.repeat(40));
    for (let v = 0; v < directedGraph.getNumVertices(); v++) {
        console.log(`${v}\t${discovery.get(v)}\t\t${finish.get(v)}`);
    }

    // 範例 4：環路檢測
    console.log('\n【範例 4】環路檢測');
    console.log('-'.repeat(40));

    // 有環的有向圖
    const cycleEdges = [[0, 1], [1, 2], [2, 3], [3, 1]];
    const cycleGraph = buildGraphFromEdges(cycleEdges, 4, true);
    console.log(`有環的有向圖是否有環？${hasCycleDirected(cycleGraph)}`);

    // DAG
    const dagEdges = [[0, 1], [0, 2], [1, 3], [2, 3]];
    const dagGraph = buildGraphFromEdges(dagEdges, 4, true);
    console.log(`DAG 是否有環？${hasCycleDirected(dagGraph)}`);

    // 範例 5：連通分量
    console.log('\n【範例 5】連通分量');
    console.log('-'.repeat(40));

    const disconnectedEdges = [[0, 1], [1, 2], [3, 4], [5, 6], [6, 7]];
    const disconnectedGraph = buildGraphFromEdges(disconnectedEdges, 8, false);

    const components = findConnectedComponents(disconnectedGraph);
    console.log(`共有 ${components.length} 個連通分量：`);
    components.forEach((comp, i) => {
        console.log(`  分量 ${i + 1}: [${comp.join(', ')}]`);
    });
}
