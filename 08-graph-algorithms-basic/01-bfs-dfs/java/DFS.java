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

import java.util.*;

public class DFS {

    /**
     * DFS 遞迴版本（Recursive DFS）
     *
     * 使用系統呼叫堆疊（call stack）實現 DFS。
     *
     * @param graph 圖物件
     * @param start 起始頂點
     * @return 遍歷順序的頂點列表
     */
    public static List<Integer> dfsRecursive(Graph graph, int start) {
        int n = graph.getNumVertices();
        boolean[] visited = new boolean[n];
        List<Integer> traversalOrder = new ArrayList<>();

        dfsVisit(graph, start, visited, traversalOrder);
        return traversalOrder;
    }

    /**
     * DFS 訪問函數（DFS Visit）
     *
     * 遞迴訪問頂點 u 及其所有未訪問的鄰居。
     */
    private static void dfsVisit(Graph graph, int u, boolean[] visited, List<Integer> order) {
        // 標記為已訪問（mark as visited）
        visited[u] = true;
        order.add(u);

        // 遍歷所有鄰居（explore neighbors）
        for (int v : graph.getNeighbors(u)) {
            if (!visited[v]) {
                // 遞迴呼叫（recursive call）
                dfsVisit(graph, v, visited, order);
            }
        }
    }

    /**
     * DFS 迭代版本（Iterative DFS）
     *
     * 使用顯式堆疊（explicit stack）實現 DFS。
     *
     * @param graph 圖物件
     * @param start 起始頂點
     * @return 遍歷順序的頂點列表
     */
    public static List<Integer> dfsIterative(Graph graph, int start) {
        int n = graph.getNumVertices();
        boolean[] visited = new boolean[n];
        List<Integer> traversalOrder = new ArrayList<>();

        // 使用 Deque 作為堆疊（stack）
        Deque<Integer> stack = new ArrayDeque<>();
        stack.push(start);

        while (!stack.isEmpty()) {
            // 從堆疊頂端取出頂點（pop）
            int u = stack.pop();

            // 若已訪問過，跳過
            if (visited[u]) {
                continue;
            }

            // 標記為已訪問
            visited[u] = true;
            traversalOrder.add(u);

            // 將未訪問的鄰居加入堆疊（反向加入以維持順序）
            List<Integer> neighbors = graph.getNeighbors(u);
            for (int i = neighbors.size() - 1; i >= 0; i--) {
                int v = neighbors.get(i);
                if (!visited[v]) {
                    stack.push(v);
                }
            }
        }

        return traversalOrder;
    }

    /**
     * 有向圖環路檢測（Cycle Detection in Directed Graph）
     *
     * 使用 DFS 檢測有向圖是否存在環路。
     * 環路存在 ⟺ 存在反向邊（back edge）
     *
     * @param graph 有向圖
     * @return true 若存在環路，否則 false
     */
    public static boolean hasCycleDirected(Graph graph) {
        int n = graph.getNumVertices();
        // WHITE = 0, GRAY = 1, BLACK = 2
        int[] color = new int[n];

        for (int v = 0; v < n; v++) {
            if (color[v] == 0) {  // WHITE
                if (hasCycleDFS(graph, v, color)) {
                    return true;
                }
            }
        }
        return false;
    }

    private static boolean hasCycleDFS(Graph graph, int u, int[] color) {
        color[u] = 1;  // GRAY - 訪問中

        for (int v : graph.getNeighbors(u)) {
            if (color[v] == 1) {
                // 發現反向邊（back edge），存在環路！
                return true;
            }
            if (color[v] == 0) {
                if (hasCycleDFS(graph, v, color)) {
                    return true;
                }
            }
        }

        color[u] = 2;  // BLACK - 已完成
        return false;
    }

    /**
     * 無向圖環路檢測（Cycle Detection in Undirected Graph）
     *
     * @param graph 無向圖
     * @return true 若存在環路，否則 false
     */
    public static boolean hasCycleUndirected(Graph graph) {
        int n = graph.getNumVertices();
        boolean[] visited = new boolean[n];

        for (int v = 0; v < n; v++) {
            if (!visited[v]) {
                if (hasCycleUndirectedDFS(graph, v, -1, visited)) {
                    return true;
                }
            }
        }
        return false;
    }

    private static boolean hasCycleUndirectedDFS(Graph graph, int u, int parent, boolean[] visited) {
        visited[u] = true;

        for (int v : graph.getNeighbors(u)) {
            if (!visited[v]) {
                if (hasCycleUndirectedDFS(graph, v, u, visited)) {
                    return true;
                }
            } else if (v != parent) {
                // 訪問到已訪問的非父節點，發現環路！
                return true;
            }
        }
        return false;
    }

    /**
     * 尋找連通分量（Find Connected Components）
     *
     * @param graph 無向圖
     * @return 二維列表，每個子列表是一個連通分量的頂點
     */
    public static List<List<Integer>> findConnectedComponents(Graph graph) {
        int n = graph.getNumVertices();
        boolean[] visited = new boolean[n];
        List<List<Integer>> components = new ArrayList<>();

        for (int v = 0; v < n; v++) {
            if (!visited[v]) {
                List<Integer> component = new ArrayList<>();
                dfsComponent(graph, v, visited, component);
                components.add(component);
            }
        }

        return components;
    }

    private static void dfsComponent(Graph graph, int u, boolean[] visited, List<Integer> component) {
        visited[u] = true;
        component.add(u);

        for (int v : graph.getNeighbors(u)) {
            if (!visited[v]) {
                dfsComponent(graph, v, visited, component);
            }
        }
    }

    /**
     * DFS 時間戳記（DFS with Timestamps）
     */
    public static class DFSWithTimestamps {
        private int[] discovery;
        private int[] finish;
        private int time;

        public void run(Graph graph) {
            int n = graph.getNumVertices();
            boolean[] visited = new boolean[n];
            discovery = new int[n];
            finish = new int[n];
            time = 0;

            for (int v = 0; v < n; v++) {
                if (!visited[v]) {
                    dfsVisitWithTime(graph, v, visited);
                }
            }
        }

        private void dfsVisitWithTime(Graph graph, int u, boolean[] visited) {
            time++;
            discovery[u] = time;
            visited[u] = true;

            for (int v : graph.getNeighbors(u)) {
                if (!visited[v]) {
                    dfsVisitWithTime(graph, v, visited);
                }
            }

            time++;
            finish[u] = time;
        }

        public int getDiscovery(int v) { return discovery[v]; }
        public int getFinish(int v) { return finish[v]; }
    }

    /**
     * 示範程式
     */
    public static void main(String[] args) {
        System.out.println("=".repeat(50));
        System.out.println("深度優先搜尋示範（DFS Demo）");
        System.out.println("=".repeat(50));

        // 建立範例圖
        Graph graph = new Graph(6, false);
        graph.addEdge(0, 1);
        graph.addEdge(0, 3);
        graph.addEdge(1, 2);
        graph.addEdge(1, 3);
        graph.addEdge(2, 4);
        graph.addEdge(3, 4);
        graph.addEdge(4, 5);

        System.out.println("\n圖的結構：");
        graph.print();

        // 範例 1：遞迴版 DFS
        System.out.println("\n【範例 1】DFS 遞迴版本");
        System.out.println("-".repeat(40));
        List<Integer> order = dfsRecursive(graph, 0);
        System.out.println("從頂點 0 開始的 DFS 遍歷順序（遞迴）：" + order);

        // 範例 2：迭代版 DFS
        System.out.println("\n【範例 2】DFS 迭代版本");
        System.out.println("-".repeat(40));
        order = dfsIterative(graph, 0);
        System.out.println("從頂點 0 開始的 DFS 遍歷順序（迭代）：" + order);

        // 範例 3：時間戳記
        System.out.println("\n【範例 3】DFS 時間戳記");
        System.out.println("-".repeat(40));
        Graph directedGraph = new Graph(5, true);
        directedGraph.addEdge(0, 1);
        directedGraph.addEdge(0, 2);
        directedGraph.addEdge(1, 3);
        directedGraph.addEdge(1, 4);
        directedGraph.addEdge(2, 4);

        System.out.println("有向圖：");
        directedGraph.print();

        DFSWithTimestamps dfsTime = new DFSWithTimestamps();
        dfsTime.run(directedGraph);

        System.out.println("\n時間戳記：");
        System.out.println("頂點\t發現時間(d)\t完成時間(f)");
        System.out.println("-".repeat(40));
        for (int v = 0; v < directedGraph.getNumVertices(); v++) {
            System.out.println(v + "\t" + dfsTime.getDiscovery(v) + "\t\t" + dfsTime.getFinish(v));
        }

        // 範例 4：環路檢測
        System.out.println("\n【範例 4】環路檢測");
        System.out.println("-".repeat(40));

        // 有環的有向圖
        Graph cycleGraph = new Graph(4, true);
        cycleGraph.addEdge(0, 1);
        cycleGraph.addEdge(1, 2);
        cycleGraph.addEdge(2, 3);
        cycleGraph.addEdge(3, 1);  // 形成環

        System.out.println("有環的有向圖是否有環？" + hasCycleDirected(cycleGraph));

        // DAG
        Graph dagGraph = new Graph(4, true);
        dagGraph.addEdge(0, 1);
        dagGraph.addEdge(0, 2);
        dagGraph.addEdge(1, 3);
        dagGraph.addEdge(2, 3);
        System.out.println("DAG 是否有環？" + hasCycleDirected(dagGraph));

        // 範例 5：連通分量
        System.out.println("\n【範例 5】連通分量");
        System.out.println("-".repeat(40));

        Graph disconnectedGraph = new Graph(8, false);
        disconnectedGraph.addEdge(0, 1);
        disconnectedGraph.addEdge(1, 2);
        disconnectedGraph.addEdge(3, 4);
        disconnectedGraph.addEdge(5, 6);
        disconnectedGraph.addEdge(6, 7);

        List<List<Integer>> components = findConnectedComponents(disconnectedGraph);
        System.out.println("共有 " + components.size() + " 個連通分量：");
        for (int i = 0; i < components.size(); i++) {
            System.out.println("  分量 " + (i + 1) + ": " + components.get(i));
        }
    }
}
