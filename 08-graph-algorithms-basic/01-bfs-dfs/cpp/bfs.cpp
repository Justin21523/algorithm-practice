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

#include <iostream>
#include <vector>
#include <queue>
#include <algorithm>
#include "graph.hpp"

using namespace std;

/**
 * BFS 遍歷（BFS Traversal）
 *
 * 從起始頂點開始，以層序方式訪問所有可達頂點。
 *
 * 參數（Parameters）:
 *   graph: 圖物件
 *   start: 起始頂點（source vertex）
 *
 * 回傳（Returns）:
 *   遍歷順序的頂點列表
 *
 * 時間複雜度：O(V + E)
 */
vector<int> bfsTraversal(const Graph& graph, int start) {
    int n = graph.getNumVertices();
    vector<int> traversalOrder;

    // 已訪問陣列（visited array）：避免重複訪問
    vector<bool> visited(n, false);

    // 初始化佇列（queue），將起始頂點加入
    queue<int> q;
    q.push(start);
    visited[start] = true;

    // BFS 主迴圈（main loop）
    while (!q.empty()) {
        // 從佇列前端取出頂點（dequeue）
        int u = q.front();
        q.pop();
        traversalOrder.push_back(u);

        // 遍歷所有鄰居（neighbors）
        for (int v : graph.getNeighbors(u)) {
            // 若鄰居尚未訪問，加入佇列
            if (!visited[v]) {
                visited[v] = true;
                q.push(v);
            }
        }
    }

    return traversalOrder;
}

/**
 * BFS 最短路徑（BFS Shortest Path）
 *
 * 在無權圖中找出從 start 到 end 的最短路徑。
 * BFS 保證第一次到達目標頂點時的路徑即為最短。
 *
 * 參數（Parameters）:
 *   graph: 圖物件
 *   start: 起始頂點（source）
 *   end: 目標頂點（destination）
 *   path: 用於儲存最短路徑的向量（輸出參數）
 *
 * 回傳（Returns）:
 *   最短距離，若不可達則回傳 -1
 *
 * 時間複雜度：O(V + E)
 */
int bfsShortestPath(const Graph& graph, int start, int end, vector<int>& path) {
    path.clear();

    // 若起點就是終點
    if (start == end) {
        path.push_back(start);
        return 0;
    }

    int n = graph.getNumVertices();

    // 已訪問陣列
    vector<bool> visited(n, false);

    // 距離陣列（distance array）：記錄從起點到各頂點的距離
    vector<int> distance(n, -1);

    // 前驅節點（predecessor）：用於重建路徑
    vector<int> predecessor(n, -1);

    // 初始化
    queue<int> q;
    q.push(start);
    visited[start] = true;
    distance[start] = 0;

    while (!q.empty()) {
        int u = q.front();
        q.pop();

        for (int v : graph.getNeighbors(u)) {
            if (!visited[v]) {
                visited[v] = true;
                distance[v] = distance[u] + 1;
                predecessor[v] = u;
                q.push(v);

                // 若找到目標頂點，重建路徑並回傳
                if (v == end) {
                    // 重建路徑（reconstruct path）
                    int current = end;
                    while (current != -1) {
                        path.push_back(current);
                        current = predecessor[current];
                    }
                    // 反轉路徑（從起點到終點）
                    reverse(path.begin(), path.end());
                    return distance[end];
                }
            }
        }
    }

    // 若無法到達目標頂點
    return -1;
}

/**
 * 計算到所有頂點的距離（All Distances from Source）
 *
 * 使用 BFS 計算從起點到所有可達頂點的最短距離。
 *
 * 參數:
 *   graph: 圖物件
 *   start: 起始頂點
 *
 * 回傳:
 *   距離陣列，distance[v] = 從起點到 v 的距離
 *   不可達的頂點距離為 -1
 *
 * 時間複雜度：O(V + E)
 */
vector<int> bfsAllDistances(const Graph& graph, int start) {
    int n = graph.getNumVertices();
    vector<bool> visited(n, false);
    vector<int> distance(n, -1);  // -1 表示不可達

    queue<int> q;
    q.push(start);
    visited[start] = true;
    distance[start] = 0;

    while (!q.empty()) {
        int u = q.front();
        q.pop();

        for (int v : graph.getNeighbors(u)) {
            if (!visited[v]) {
                visited[v] = true;
                distance[v] = distance[u] + 1;
                q.push(v);
            }
        }
    }

    return distance;
}

/**
 * BFS 層序輸出（Level Order BFS）
 *
 * 將頂點按照距離分層輸出。
 *
 * 參數:
 *   graph: 圖物件
 *   start: 起始頂點
 *
 * 回傳:
 *   二維向量，levels[i] 包含距離為 i 的所有頂點
 *
 * 時間複雜度：O(V + E)
 */
vector<vector<int>> bfsLevelOrder(const Graph& graph, int start) {
    int n = graph.getNumVertices();
    vector<bool> visited(n, false);
    vector<vector<int>> levels;

    vector<int> currentLevel = {start};
    visited[start] = true;

    while (!currentLevel.empty()) {
        levels.push_back(currentLevel);
        vector<int> nextLevel;

        for (int u : currentLevel) {
            for (int v : graph.getNeighbors(u)) {
                if (!visited[v]) {
                    visited[v] = true;
                    nextLevel.push_back(v);
                }
            }
        }

        currentLevel = nextLevel;
    }

    return levels;
}

// ============================================================
// 示範程式（Demo）
// ============================================================

int main() {
    cout << "========================================" << endl;
    cout << "廣度優先搜尋示範（BFS Demo）" << endl;
    cout << "========================================" << endl;

    // 建立範例圖（Example Graph）
    //
    //       1 --- 2
    //      /|     |
    //     0 |     |
    //      \|     |
    //       3 --- 4 --- 5
    //
    Graph graph(6, false);  // 6 個頂點的無向圖
    graph.addEdge(0, 1);
    graph.addEdge(0, 3);
    graph.addEdge(1, 2);
    graph.addEdge(1, 3);
    graph.addEdge(2, 4);
    graph.addEdge(3, 4);
    graph.addEdge(4, 5);

    cout << "\n圖的結構：" << endl;
    graph.print();

    // 範例 1：BFS 遍歷
    cout << "\n【範例 1】BFS 遍歷" << endl;
    cout << "----------------------------------------" << endl;
    int start = 0;
    vector<int> order = bfsTraversal(graph, start);
    cout << "從頂點 " << start << " 開始的 BFS 遍歷順序：";
    for (size_t i = 0; i < order.size(); i++) {
        if (i > 0) cout << " → ";
        cout << order[i];
    }
    cout << endl;

    // 範例 2：最短路徑
    cout << "\n【範例 2】BFS 最短路徑" << endl;
    cout << "----------------------------------------" << endl;
    int end = 5;
    vector<int> path;
    int dist = bfsShortestPath(graph, start, end, path);
    cout << "從 " << start << " 到 " << end << " 的最短距離：" << dist << endl;
    cout << "最短路徑：";
    for (size_t i = 0; i < path.size(); i++) {
        if (i > 0) cout << " → ";
        cout << path[i];
    }
    cout << endl;

    // 範例 3：到所有頂點的距離
    cout << "\n【範例 3】從起點到所有頂點的距離" << endl;
    cout << "----------------------------------------" << endl;
    vector<int> distances = bfsAllDistances(graph, 0);
    for (int v = 0; v < graph.getNumVertices(); v++) {
        cout << "  頂點 " << v << ": 距離 = " << distances[v] << endl;
    }

    // 範例 4：層序輸出
    cout << "\n【範例 4】BFS 層序輸出" << endl;
    cout << "----------------------------------------" << endl;
    vector<vector<int>> levels = bfsLevelOrder(graph, 0);
    for (size_t i = 0; i < levels.size(); i++) {
        cout << "  第 " << i << " 層（距離 = " << i << "）：[";
        for (size_t j = 0; j < levels[i].size(); j++) {
            if (j > 0) cout << ", ";
            cout << levels[i][j];
        }
        cout << "]" << endl;
    }

    // 範例 5：有向圖
    cout << "\n【範例 5】有向圖的 BFS" << endl;
    cout << "----------------------------------------" << endl;
    Graph directedGraph(5, true);  // 有向圖
    directedGraph.addEdge(0, 1);
    directedGraph.addEdge(0, 2);
    directedGraph.addEdge(1, 3);
    directedGraph.addEdge(2, 3);
    directedGraph.addEdge(3, 4);

    cout << "有向圖：" << endl;
    directedGraph.print();

    order = bfsTraversal(directedGraph, 0);
    cout << "從頂點 0 開始的 BFS 遍歷順序：";
    for (size_t i = 0; i < order.size(); i++) {
        if (i > 0) cout << " → ";
        cout << order[i];
    }
    cout << endl;

    return 0;
}
