/**
 * 圖的表示法（Graph Representation）
 *
 * 本模組提供圖的鄰接串列（adjacency list）表示法實作。
 * 支援有向圖（directed graph）與無向圖（undirected graph）。
 *
 * 時間複雜度：
 * - 新增邊（add edge）：O(1)
 * - 查詢鄰居（get neighbors）：O(1)
 *
 * 空間複雜度：O(V + E)
 */

/**
 * 圖類別（Graph Class）
 *
 * 使用 Map 儲存鄰接串列。
 */
class Graph {
    /**
     * 建構子（Constructor）
     *
     * @param {number} numVertices - 頂點數量
     * @param {boolean} directed - 是否為有向圖（true = 有向, false = 無向）
     */
    constructor(numVertices, directed = false) {
        this.numVertices = numVertices;
        this.directed = directed;
        this.numEdges = 0;

        // 鄰接串列（adjacency list）
        // adj.get(u) = 頂點 u 的所有鄰居陣列
        this.adj = new Map();

        // 初始化每個頂點的鄰居列表
        for (let i = 0; i < numVertices; i++) {
            this.adj.set(i, []);
        }
    }

    /**
     * 新增邊（Add Edge）
     *
     * 對於有向圖：新增 u → v
     * 對於無向圖：新增 u — v（雙向）
     *
     * @param {number} u - 起始頂點（source vertex）
     * @param {number} v - 目標頂點（target vertex）
     */
    addEdge(u, v) {
        // 檢查頂點範圍
        if (u < 0 || u >= this.numVertices || v < 0 || v >= this.numVertices) {
            throw new Error('頂點超出範圍');
        }

        // 新增邊 u → v
        this.adj.get(u).push(v);
        this.numEdges++;

        // 若為無向圖（undirected），也要加反向邊
        if (!this.directed) {
            this.adj.get(v).push(u);
        }
    }

    /**
     * 取得頂點的所有鄰居（Get Neighbors）
     *
     * @param {number} v - 頂點編號
     * @returns {number[]} 鄰居列表
     */
    getNeighbors(v) {
        return this.adj.get(v) || [];
    }

    /**
     * 取得頂點數量
     */
    getNumVertices() {
        return this.numVertices;
    }

    /**
     * 取得邊的數量
     */
    getNumEdges() {
        return this.directed ? this.numEdges : Math.floor(this.numEdges / 2);
    }

    /**
     * 是否為有向圖
     */
    isDirected() {
        return this.directed;
    }

    /**
     * 輸出圖的資訊
     */
    print() {
        const graphType = this.directed ? '有向圖' : '無向圖';
        console.log(`${graphType}（${this.numVertices} 頂點, ${this.getNumEdges()} 邊）:`);

        for (let v = 0; v < this.numVertices; v++) {
            console.log(`  ${v} → [${this.adj.get(v).join(', ')}]`);
        }
    }
}

/**
 * 從邊列表建構圖（Build Graph from Edge List）
 *
 * @param {number[][]} edges - 邊的列表，每個元素為 [u, v]
 * @param {number} numVertices - 頂點數量
 * @param {boolean} directed - 是否為有向圖
 * @returns {Graph} 建構好的圖物件
 */
function buildGraphFromEdges(edges, numVertices, directed = false) {
    const graph = new Graph(numVertices, directed);

    for (const [u, v] of edges) {
        graph.addEdge(u, v);
    }

    return graph;
}

// 匯出模組（Export for Node.js）
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { Graph, buildGraphFromEdges };
}

// ============================================================
// 示範程式（Demo）
// ============================================================

if (require.main === module) {
    console.log('='.repeat(50));
    console.log('圖的表示法示範（Graph Representation Demo）');
    console.log('='.repeat(50));

    // 建立無向圖
    console.log('\n【範例】無向圖');
    const edges = [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4]];
    const g = buildGraphFromEdges(edges, 5, false);
    g.print();

    console.log(`\n頂點 1 的鄰居：[${g.getNeighbors(1).join(', ')}]`);
}
