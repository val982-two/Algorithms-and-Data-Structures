#include <iostream>
#include <vector>
#include <queue>

using namespace std;

const long long INF = 1e18;

int main() {
    int n, k;
    cin >> n >> k;

    vector<vector<pair<int, int>>> graph(n);
    for (int i = 0; i < k; ++i) {
        int u, v, val;
        cin >> u >> v >> val;
        --u;
        --v;
        graph[u].push_back({v, val});
        graph[v].push_back({u, val});
    }

    int a, b;
    cin >> a >> b;
    --a;
    --b;

    vector<long long> dist(n, INF);
    dist[a] = 0;

    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> heap;
    heap.push({0, a});

    while (!heap.empty()) {
        long long cur_dist = heap.top().first;
        int cur_vert = heap.top().second;
        heap.pop();

        if (cur_vert == b) {
            break;
        }
        if (cur_dist > dist[cur_vert]) {
            continue;
        }

        for (auto edge : graph[cur_vert]) {
            int neighbour = edge.first;
            int weight = edge.second;
            long long d = cur_dist + weight;

            if (d < dist[neighbour]) {
                dist[neighbour] = d;
                heap.push({d, neighbour});
            }
        }
    }

    if (dist[b] == INF) {
        cout << -1 << endl;
    } else {
        cout << dist[b] << endl;
    }

    return 0;
}
