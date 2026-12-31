
import networkx as nx
import matplotlib.pyplot as plt

centralized = nx.star_graph(5)

plt.figure(figsize=(6, 4))
pos = nx.spring_layout(centralized, seed=42)
nx.draw(centralized, pos, with_labels=True,
        node_color="skyblue", node_size=1200)
plt.title("Centralized Network")
plt.show()

failure_network = centralized.copy()
failure_network.remove_node(0)

plt.figure(figsize=(6, 4))
nx.draw(failure_network, with_labels=True,
        node_color="orange", node_size=1200)
plt.title("Centralized Network - Server Failure")
plt.show()

print("Connected:", nx.is_connected(failure_network))


decentralized = nx.Graph()
decentralized.add_edges_from([
    (0, 1), (1, 2), (2, 3), (3, 4),
    (4, 5), (5, 0), (0, 3), (1, 4)
])

plt.figure(figsize=(6, 4))
pos = nx.spring_layout(decentralized, seed=42)
nx.draw(decentralized, pos, with_labels=True,
        node_color="lightgreen", node_size=1200)
plt.title("Decentralized Network")
plt.show()

failure_network = decentralized.copy()
failure_network.remove_node(0)

plt.figure(figsize=(6, 4))
pos = nx.spring_layout(failure_network, seed=42)
nx.draw(failure_network, pos, with_labels=True,
        node_color="orange", node_size=1200)
plt.title("Decentralized Network - Node Failure")
plt.show()

print("Connected:", nx.is_connected(failure_network))


distributed = nx.erdos_renyi_graph(8, 0.4, seed=42)

plt.figure(figsize=(6, 4))
pos = nx.spring_layout(distributed, seed=42)
nx.draw(distributed, pos, with_labels=True,
        node_color="plum", node_size=1200)
plt.title("Distributed Network")
plt.show()

failure_network = distributed.copy()
failure_network.remove_node(0)

plt.figure(figsize=(6, 4))
pos = nx.spring_layout(failure_network, seed=42)
nx.draw(failure_network, pos, with_labels=True,
        node_color="orange", node_size=1200)
plt.title("Distributed Network - Node Failure")
plt.show()

print("Connected:", nx.is_connected(failure_network))
print("Remaining Nodes:", failure_network.number_of_nodes())


networks = {
    "Centralized": centralized,
    "Decentralized": decentralized,
    "Distributed": distributed
}

for name, graph in networks.items():
    print("\n", name, "Network")
    print("-------------------------")
    print("Number of Nodes:", graph.number_of_nodes())
    print("Number of Connections:", graph.number_of_edges())
    print("Network Connected:", nx.is_connected(graph))
    print("Average Degree:", round(sum(dict(graph.degree()).values()) /
                                   graph.number_of_nodes(), 2))
