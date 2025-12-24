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

import java.util.*;

public class BFS {

    /**
     * BFS 遍歷（BFS Traversal）
     *
     * 從起始頂點開始，以層序方式訪問所有可達頂點。
     *
     * @param graph 圖物件
     * @param start 起始頂點（source vertex）
     * @return 遍歷順序的頂點列表
     */
    public static List<Integer> bfsTraversal(Graph graph, int start) {
        List<Integer> traversalOrder = new ArrayList<>();
        int n = graph.getNumVertices();

        // 已訪問陣列（visited array）：避免重複訪問
        boolean[] visited = new boolean[n];

        // 初始化佇列（queue），將起始頂點加入
        Queue<Integer> queue = new LinkedList<>();
        queue.offer(start);
        visited[start] = true;

        // BFS 主迴圈（main loop）
        while (!queue.isEmpty()) {
            // 從佇列前端取出頂點（dequeue）
            int u = queue.poll();
            traversalOrder.add(u);

            // 遍歷所有鄰居（neighbors）
            for (int v : graph.getNeighbors(u)) {
                // 若鄰居尚未訪問，加入佇列
                if (!visited[v]) {
                    visited[v] = true;
                    queue.offer(v);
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
     * @param graph 圖物件
     * @param start 起始頂點（source）
     * @param end   目標頂點（destination）
     * @return 包含距離和路徑的結果物件，若不可達則距離為 -1
     */
    public static PathResult bfsShortestPath(Graph graph, int start, int end) {
        // 若起點就是終點
        if (start == end) {
            List<Integer> path = new ArrayList<>();
            path.add(start);
            return new PathResult(0, path);
        }

        int n = graph.getNumVertices();

        // 已訪問陣列
        boolean[] visited = new boolean[n];

        // 距離陣列（distance array）
        int[] distance = new int[n];
        Arrays.fill(distance, -1);

        // 前驅節點（predecessor）：用於重建路徑
        int[] predecessor = new int[n];
        Arrays.fill(predecessor, -1);

        // 初始化
        Queue<Integer> queue = new LinkedList<>();
        queue.offer(start);
        visited[start] = true;
        distance[start] = 0;

        while (!queue.isEmpty()) {
            int u = queue.poll();

            for (int v : graph.getNeighbors(u)) {
                if (!visited[v]) {
                    visited[v] = true;
                    distance[v] = distance[u] + 1;
                    predecessor[v] = u;
                    queue.offer(v);

                    // 若找到目標頂點，重建路徑並回傳
                    if (v == end) {
                        List<Integer> path = reconstructPath(predecessor, start, end);
                        return new PathResult(distance[end], path);
                    }
                }
            }
        }

        // 若無法到達目標頂點
        return new PathResult(-1, new ArrayList<>());
    }

    /**
     * 重建路徑（Reconstruct Path）
     */
    private static List<Integer> reconstructPath(int[] predecessor, int start, int end) {
        List<Integer> path = new ArrayList<>();
        int current = end;

        while (current != -1) {
            path.add(current);
            current = predecessor[current];
        }

        Collections.reverse(path);
        return path;
    }

    /**
     * 計算到所有頂點的距離（All Distances from Source）
     *
     * @param graph 圖物件
     * @param start 起始頂點
     * @return 距離陣列，distance[v] = 從起點到 v 的距離，-1 表示不可達
     */
    public static int[] bfsAllDistances(Graph graph, int start) {
        int n = graph.getNumVertices();
        boolean[] visited = new boolean[n];
        int[] distance = new int[n];
        Arrays.fill(distance, -1);

        Queue<Integer> queue = new LinkedList<>();
        queue.offer(start);
        visited[start] = true;
        distance[start] = 0;

        while (!queue.isEmpty()) {
            int u = queue.poll();

            for (int v : graph.getNeighbors(u)) {
                if (!visited[v]) {
                    visited[v] = true;
                    distance[v] = distance[u] + 1;
                    queue.offer(v);
                }
            }
        }

        return distance;
    }

    /**
     * BFS 層序輸出（Level Order BFS）
     *
     * @param graph 圖物件
     * @param start 起始頂點
     * @return 二維列表，levels.get(i) 包含距離為 i 的所有頂點
     */
    public static List<List<Integer>> bfsLevelOrder(Graph graph, int start) {
        int n = graph.getNumVertices();
        boolean[] visited = new boolean[n];
        List<List<Integer>> levels = new ArrayList<>();

        List<Integer> currentLevel = new ArrayList<>();
        currentLevel.add(start);
        visited[start] = true;

        while (!currentLevel.isEmpty()) {
            levels.add(new ArrayList<>(currentLevel));
            List<Integer> nextLevel = new ArrayList<>();

            for (int u : currentLevel) {
                for (int v : graph.getNeighbors(u)) {
                    if (!visited[v]) {
                        visited[v] = true;
                        nextLevel.add(v);
                    }
                }
            }

            currentLevel = nextLevel;
        }

        return levels;
    }

    /**
     * 路徑結果類別
     */
    public static class PathResult {
        public int distance;
        public List<Integer> path;

        public PathResult(int distance, List<Integer> path) {
            this.distance = distance;
            this.path = path;
        }
    }

    /**
     * 示範程式
     */
    public static void main(String[] args) {
        System.out.println("=".repeat(50));
        System.out.println("廣度優先搜尋示範（BFS Demo）");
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

        // 範例 1：BFS 遍歷
        System.out.println("\n【範例 1】BFS 遍歷");
        System.out.println("-".repeat(40));
        List<Integer> order = bfsTraversal(graph, 0);
        System.out.println("從頂點 0 開始的 BFS 遍歷順序：" + order);

        // 範例 2：最短路徑
        System.out.println("\n【範例 2】BFS 最短路徑");
        System.out.println("-".repeat(40));
        PathResult result = bfsShortestPath(graph, 0, 5);
        System.out.println("從 0 到 5 的最短距離：" + result.distance);
        System.out.println("最短路徑：" + result.path);

        // 範例 3：到所有頂點的距離
        System.out.println("\n【範例 3】從起點到所有頂點的距離");
        System.out.println("-".repeat(40));
        int[] distances = bfsAllDistances(graph, 0);
        for (int v = 0; v < graph.getNumVertices(); v++) {
            System.out.println("  頂點 " + v + ": 距離 = " + distances[v]);
        }

        // 範例 4：層序輸出
        System.out.println("\n【範例 4】BFS 層序輸出");
        System.out.println("-".repeat(40));
        List<List<Integer>> levels = bfsLevelOrder(graph, 0);
        for (int i = 0; i < levels.size(); i++) {
            System.out.println("  第 " + i + " 層（距離 = " + i + "）：" + levels.get(i));
        }
    }
}
