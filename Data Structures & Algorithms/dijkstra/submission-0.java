class Solution {
    public Map<Integer, Integer> shortestPath(int n, List<List<Integer>> edges, int src) {
        // convert edges to an adjacency list.
        Map<Integer, List<int[]>> adj = new HashMap<>();
        for (int i = 0; i < n; i++) {
            adj.put(i, new ArrayList<int[]>());
        }
        for (List<Integer> edge : edges) {
            int s = edge.get(0);// source used as key
            int d = edge.get(1);// destination
            int w = edge.get(2);// weight
            adj.get(s).add(new int[] {d, w});
        }
        // hash map storing the shortest path to every node from src
        Map<Integer, Integer> shortest = new HashMap<>();
        // min heap ranked by weight, which is the first element in the array --------------------|
        PriorityQueue<int[]> minHeap = new PriorityQueue<>(Comparator.comparingInt(a -> a[0]));// |
        minHeap.offer(new int[] {0, src});// <--------------------------------------------^-------|
        while (!minHeap.isEmpty()) {
            int[] current = minHeap.poll();
            int weight = current[0];
            int node = current[1];

            // if we already visited this node skip
            if (shortest.containsKey(node))
                continue;
            shortest.put(node, weight);

            // loop through all current node's neighbors
            for (int[] edge : adj.get(node)) {
                int node2 = edge[0], weight2 = edge[1];
                // if (node2 != node) {
                    minHeap.offer(new int[] {weight + weight2, node2});
                // }
            }
        }
        for (int i = 0; i < n; i++) {
            shortest.putIfAbsent(i, -1);
        }
        return shortest;
    }
}
