/**
 * 圖的表示法（Graph Representation）
 *
 * 本類別提供圖的鄰接串列（adjacency list）表示法實作。
 * 支援有向圖（directed graph）與無向圖（undirected graph）。
 *
 * 時間複雜度：
 * - 新增邊（add edge）：O(1)
 * - 查詢鄰居（get neighbors）：O(1)
 *
 * 空間複雜度：O(V + E)
 */

import java.util.ArrayList;
import java.util.List;

public class Graph {
    // 鄰接串列（adjacency list）
    // adj.get(u) = 頂點 u 的所有鄰居
    private List<List<Integer>> adj;

    // 頂點數量
    private int numVertices;

    // 是否為有向圖
    private boolean directed;

    // 邊的數量
    private int numEdges;

    /**
     * 建構子（Constructor）
     *
     * @param n          頂點數量
     * @param isDirected 是否為有向圖（true = 有向, false = 無向）
     */
    public Graph(int n, boolean isDirected) {
        this.numVertices = n;
        this.directed = isDirected;
        this.numEdges = 0;

        // 初始化鄰接串列
        adj = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            adj.add(new ArrayList<>());
        }
    }

    /**
     * 建構子 - 預設為無向圖
     */
    public Graph(int n) {
        this(n, false);
    }

    /**
     * 新增邊（Add Edge）
     *
     * 對於有向圖：新增 u → v
     * 對於無向圖：新增 u — v（雙向）
     *
     * @param u 起始頂點（source vertex）
     * @param v 目標頂點（target vertex）
     */
    public void addEdge(int u, int v) {
        // 檢查頂點範圍
        if (u < 0 || u >= numVertices || v < 0 || v >= numVertices) {
            throw new IllegalArgumentException("頂點超出範圍");
        }

        // 新增邊 u → v
        adj.get(u).add(v);
        numEdges++;

        // 若為無向圖（undirected），也要加反向邊
        if (!directed) {
            adj.get(v).add(u);
        }
    }

    /**
     * 取得頂點的所有鄰居（Get Neighbors）
     *
     * @param v 頂點編號
     * @return 鄰居列表
     */
    public List<Integer> getNeighbors(int v) {
        return adj.get(v);
    }

    /**
     * 取得頂點數量
     */
    public int getNumVertices() {
        return numVertices;
    }

    /**
     * 取得邊的數量
     */
    public int getNumEdges() {
        return directed ? numEdges : numEdges / 2;
    }

    /**
     * 是否為有向圖
     */
    public boolean isDirected() {
        return directed;
    }

    /**
     * 輸出圖的資訊
     */
    public void print() {
        String graphType = directed ? "有向圖" : "無向圖";
        System.out.println(graphType + "（" + numVertices + " 頂點, " + getNumEdges() + " 邊）:");

        for (int v = 0; v < numVertices; v++) {
            System.out.println("  " + v + " → " + adj.get(v));
        }
    }

    /**
     * 示範程式
     */
    public static void main(String[] args) {
        System.out.println("=".repeat(50));
        System.out.println("圖的表示法示範（Graph Representation Demo）");
        System.out.println("=".repeat(50));

        // 建立無向圖
        System.out.println("\n【範例】無向圖");
        Graph g = new Graph(5, false);
        g.addEdge(0, 1);
        g.addEdge(0, 2);
        g.addEdge(1, 3);
        g.addEdge(2, 3);
        g.addEdge(3, 4);
        g.print();

        System.out.println("\n頂點 1 的鄰居：" + g.getNeighbors(1));
    }
}
