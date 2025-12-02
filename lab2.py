import networkx as nx

G = nx.path_graph(50)
G.add_edge(0,25)
#G.add_edge(49,25)

centrality = nx.eigenvector_centrality_numpy(G)
for n in centrality:
    print("c(", n, ")=", centrality[n])
