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

#include <iostream>
#include <vector>
#include <stack>
#include <algorithm>
#include "graph.hpp"

using namespace std;

/**
 * DFS 遞迴版本（Recursive DFS）
 *
 * 使用系統呼叫堆疊（call stack）實現 DFS。
 *
 * 參數（Parameters）:
 *   graph: 圖物件
 *   start: 起始頂點
 *
 * 回傳（Returns）:
 *   遍歷順序的頂點列表
 *
 * 時間複雜度：O(V + E)
 */
class DFSRecursive {
private:
    vector<bool> visited;
    vector<int> traversalOrder;

    /**
     * DFS 訪問函數（DFS Visit）
     *
     * 遞迴訪問頂點 u 及其所有未訪問的鄰居。
     */
    void dfsVisit(const Graph& graph, int u) {
        // 標記為已訪問（mark as visited）
        visited[u] = true;
        traversalOrder.push_back(u);

        // 遍歷所有鄰居（explore neighbors）
        for (int v : graph.getNeighbors(u)) {
            if (!visited[v]) {
                // 遞迴呼叫（recursive call）
                dfsVisit(graph, v);
            }
        }
    }

public:
    vector<int> traverse(const Graph& graph, int start) {
        int n = graph.getNumVertices();
        visited.assign(n, false);
        traversalOrder.clear();

        dfsVisit(graph, start);
        return traversalOrder;
    }
};

/**
 * DFS 迭代版本（Iterative DFS）
 *
 * 使用顯式堆疊（explicit stack）實現 DFS，
 * 避免遞迴深度限制的問題。
 *
 * 參數:
 *   graph: 圖物件
 *   start: 起始頂點
 *
 * 回傳:
 *   遍歷順序的頂點列表
 *
 * 時間複雜度：O(V + E)
 */
vector<int> dfsIterative(const Graph& graph, int start) {
    int n = graph.getNumVertices();
    vector<bool> visited(n, false);
    vector<int> traversalOrder;

    // 使用 stack 作為顯式堆疊
    stack<int> stk;
    stk.push(start);

    while (!stk.empty()) {
        // 從堆疊頂端取出頂點（pop）
        int u = stk.top();
        stk.pop();

        // 若已訪問過，跳過
        if (visited[u]) {
            continue;
        }

        // 標記為已訪問
        visited[u] = true;
        traversalOrder.push_back(u);

        // 將未訪問的鄰居加入堆疊
        // 反向加入以維持與遞迴版本相似的順序
        const vector<int>& neighbors = graph.getNeighbors(u);
        for (int i = neighbors.size() - 1; i >= 0; i--) {
            int v = neighbors[i];
            if (!visited[v]) {
                stk.push(v);
            }
        }
    }

    return traversalOrder;
}

/**
 * DFS 時間戳記（DFS with Timestamps）
 *
 * 記錄每個頂點的發現時間（discovery time）和完成時間（finish time）。
 */
class DFSWithTimestamps {
private:
    vector<bool> visited;
    vector<int> discovery;  // 發現時間
    vector<int> finish;     // 完成時間
    int time;

    void dfsVisit(const Graph& graph, int u) {
        // 發現頂點 u（discover vertex u）
        time++;
        discovery[u] = time;
        visited[u] = true;

        // 探索所有鄰居
        for (int v : graph.getNeighbors(u)) {
            if (!visited[v]) {
                dfsVisit(graph, v);
            }
        }

        // 完成頂點 u（finish vertex u）
        time++;
        finish[u] = time;
    }

public:
    void run(const Graph& graph) {
        int n = graph.getNumVertices();
        visited.assign(n, false);
        discovery.assign(n, 0);
        finish.assign(n, 0);
        time = 0;

        // 對所有頂點進行 DFS
        for (int v = 0; v < n; v++) {
            if (!visited[v]) {
                dfsVisit(graph, v);
            }
        }
    }

    int getDiscovery(int v) const { return discovery[v]; }
    int getFinish(int v) const { return finish[v]; }
};

/**
 * 有向圖環路檢測（Cycle Detection in Directed Graph）
 *
 * 使用 DFS 檢測有向圖是否存在環路。
 * 環路存在 ⟺ 存在反向邊（back edge）
 *
 * 時間複雜度：O(V + E)
 */
class CycleDetector {
private:
    enum Color { WHITE, GRAY, BLACK };
    vector<Color> color;

    bool dfsVisit(const Graph& graph, int u) {
        color[u] = GRAY;  // 訪問中

        for (int v : graph.getNeighbors(u)) {
            if (color[v] == GRAY) {
                // 發現反向邊，存在環路！
                return true;
            }
            if (color[v] == WHITE) {
                if (dfsVisit(graph, v)) {
                    return true;
                }
            }
        }

        color[u] = BLACK;  // 已完成
        return false;
    }

public:
    bool hasCycle(const Graph& graph) {
        int n = graph.getNumVertices();
        color.assign(n, WHITE);

        for (int v = 0; v < n; v++) {
            if (color[v] == WHITE) {
                if (dfsVisit(graph, v)) {
                    return true;
                }
            }
        }
        return false;
    }
};

/**
 * 連通分量（Connected Components）
 *
 * 使用 DFS 找出無向圖的所有連通分量。
 *
 * 時間複雜度：O(V + E)
 */
class ConnectedComponents {
private:
    vector<bool> visited;

    void dfsVisit(const Graph& graph, int u, vector<int>& component) {
        visited[u] = true;
        component.push_back(u);

        for (int v : graph.getNeighbors(u)) {
            if (!visited[v]) {
                dfsVisit(graph, v, component);
            }
        }
    }

public:
    vector<vector<int>> findComponents(const Graph& graph) {
        int n = graph.getNumVertices();
        visited.assign(n, false);
        vector<vector<int>> components;

        for (int v = 0; v < n; v++) {
            if (!visited[v]) {
                vector<int> component;
                dfsVisit(graph, v, component);
                components.push_back(component);
            }
        }

        return components;
    }
};

// ============================================================
// 示範程式（Demo）
// ============================================================

int main() {
    cout << "========================================" << endl;
    cout << "深度優先搜尋示範（DFS Demo）" << endl;
    cout << "========================================" << endl;

    // 建立範例圖（Example Graph）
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

    // 範例 1：遞迴版 DFS
    cout << "\n【範例 1】DFS 遞迴版本" << endl;
    cout << "----------------------------------------" << endl;
    DFSRecursive dfsRec;
    vector<int> order = dfsRec.traverse(graph, 0);
    cout << "從頂點 0 開始的 DFS 遍歷順序（遞迴）：";
    for (size_t i = 0; i < order.size(); i++) {
        if (i > 0) cout << " → ";
        cout << order[i];
    }
    cout << endl;

    // 範例 2：迭代版 DFS
    cout << "\n【範例 2】DFS 迭代版本" << endl;
    cout << "----------------------------------------" << endl;
    order = dfsIterative(graph, 0);
    cout << "從頂點 0 開始的 DFS 遍歷順序（迭代）：";
    for (size_t i = 0; i < order.size(); i++) {
        if (i > 0) cout << " → ";
        cout << order[i];
    }
    cout << endl;

    // 範例 3：時間戳記
    cout << "\n【範例 3】DFS 時間戳記" << endl;
    cout << "----------------------------------------" << endl;
    Graph directedGraph(5, true);  // 有向圖
    directedGraph.addEdge(0, 1);
    directedGraph.addEdge(0, 2);
    directedGraph.addEdge(1, 3);
    directedGraph.addEdge(1, 4);
    directedGraph.addEdge(2, 4);

    cout << "有向圖：" << endl;
    directedGraph.print();

    DFSWithTimestamps dfsTime;
    dfsTime.run(directedGraph);

    cout << "\n時間戳記：" << endl;
    cout << "頂點\t發現時間(d)\t完成時間(f)" << endl;
    cout << "----------------------------------------" << endl;
    for (int v = 0; v < directedGraph.getNumVertices(); v++) {
        cout << v << "\t" << dfsTime.getDiscovery(v)
             << "\t\t" << dfsTime.getFinish(v) << endl;
    }

    // 範例 4：環路檢測
    cout << "\n【範例 4】環路檢測" << endl;
    cout << "----------------------------------------" << endl;

    // 有環的有向圖
    Graph cycleGraph(4, true);
    cycleGraph.addEdge(0, 1);
    cycleGraph.addEdge(1, 2);
    cycleGraph.addEdge(2, 3);
    cycleGraph.addEdge(3, 1);  // 形成環

    CycleDetector detector;
    cout << "有環的有向圖：" << endl;
    cycleGraph.print();
    cout << "是否有環？" << (detector.hasCycle(cycleGraph) ? "是" : "否") << endl;

    // 無環的有向圖（DAG）
    Graph dagGraph(4, true);
    dagGraph.addEdge(0, 1);
    dagGraph.addEdge(0, 2);
    dagGraph.addEdge(1, 3);
    dagGraph.addEdge(2, 3);

    cout << "\nDAG（無環有向圖）：" << endl;
    dagGraph.print();
    cout << "是否有環？" << (detector.hasCycle(dagGraph) ? "是" : "否") << endl;

    // 範例 5：連通分量
    cout << "\n【範例 5】連通分量" << endl;
    cout << "----------------------------------------" << endl;

    // 不連通的無向圖
    Graph disconnectedGraph(8, false);
    disconnectedGraph.addEdge(0, 1);
    disconnectedGraph.addEdge(1, 2);
    disconnectedGraph.addEdge(3, 4);
    disconnectedGraph.addEdge(5, 6);
    disconnectedGraph.addEdge(6, 7);
    // 頂點沒有連接的形成獨立分量

    cout << "不連通的無向圖：" << endl;
    disconnectedGraph.print();

    ConnectedComponents cc;
    vector<vector<int>> components = cc.findComponents(disconnectedGraph);

    cout << "\n共有 " << components.size() << " 個連通分量：" << endl;
    for (size_t i = 0; i < components.size(); i++) {
        cout << "  分量 " << (i + 1) << ": [";
        for (size_t j = 0; j < components[i].size(); j++) {
            if (j > 0) cout << ", ";
            cout << components[i][j];
        }
        cout << "]" << endl;
    }

    return 0;
}
