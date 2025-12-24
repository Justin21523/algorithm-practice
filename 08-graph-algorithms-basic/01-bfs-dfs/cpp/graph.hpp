/**
 * 圖的表示法（Graph Representation）
 *
 * 本標頭檔提供圖的鄰接串列（adjacency list）表示法實作。
 * 支援有向圖（directed graph）與無向圖（undirected graph）。
 *
 * 時間複雜度：
 * - 新增頂點（add vertex）：O(1)
 * - 新增邊（add edge）：O(1)
 * - 查詢鄰居（get neighbors）：O(1)
 *
 * 空間複雜度：O(V + E)
 */

#ifndef GRAPH_HPP
#define GRAPH_HPP

#include <vector>
#include <iostream>
#include <algorithm>

/**
 * 圖類別（Graph Class）
 *
 * 使用 vector<vector<int>> 儲存鄰接串列。
 * 頂點編號從 0 開始。
 */
class Graph {
private:
    // 鄰接串列（adjacency list）
    // adj[u] = 頂點 u 的所有鄰居
    std::vector<std::vector<int>> adj;

    // 頂點數量
    int numVertices;

    // 是否為有向圖
    bool directed;

    // 邊的數量
    int numEdges;

public:
    /**
     * 建構子（Constructor）
     *
     * 參數（Parameters）:
     *   n: 頂點數量
     *   isDirected: 是否為有向圖（true = 有向, false = 無向）
     */
    Graph(int n, bool isDirected = false)
        : numVertices(n), directed(isDirected), numEdges(0) {
        // 初始化鄰接串列，每個頂點一個空的鄰居列表
        adj.resize(n);
    }

    /**
     * 新增邊（Add Edge）
     *
     * 對於有向圖：新增 u → v
     * 對於無向圖：新增 u — v（雙向）
     *
     * 參數:
     *   u: 起始頂點（source vertex）
     *   v: 目標頂點（target vertex）
     */
    void addEdge(int u, int v) {
        // 檢查頂點範圍
        if (u < 0 || u >= numVertices || v < 0 || v >= numVertices) {
            std::cerr << "錯誤：頂點超出範圍" << std::endl;
            return;
        }

        // 新增邊 u → v
        adj[u].push_back(v);
        numEdges++;

        // 若為無向圖（undirected），也要加反向邊
        if (!directed) {
            adj[v].push_back(u);
        }
    }

    /**
     * 取得頂點的所有鄰居（Get Neighbors）
     *
     * 參數:
     *   v: 頂點編號
     *
     * 回傳:
     *   鄰居列表的參考（reference to neighbor list）
     */
    const std::vector<int>& getNeighbors(int v) const {
        return adj[v];
    }

    /**
     * 取得頂點數量（Get Number of Vertices）
     */
    int getNumVertices() const {
        return numVertices;
    }

    /**
     * 取得邊的數量（Get Number of Edges）
     */
    int getNumEdges() const {
        return directed ? numEdges : numEdges / 2;
    }

    /**
     * 是否為有向圖（Is Directed）
     */
    bool isDirected() const {
        return directed;
    }

    /**
     * 輸出圖的資訊（Print Graph Info）
     */
    void print() const {
        std::cout << (directed ? "有向圖" : "無向圖")
                  << "（" << numVertices << " 頂點, "
                  << getNumEdges() << " 邊）:" << std::endl;

        for (int v = 0; v < numVertices; v++) {
            std::cout << "  " << v << " → [";
            for (size_t i = 0; i < adj[v].size(); i++) {
                if (i > 0) std::cout << ", ";
                std::cout << adj[v][i];
            }
            std::cout << "]" << std::endl;
        }
    }
};

#endif // GRAPH_HPP
