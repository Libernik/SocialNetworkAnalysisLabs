import networkx as nx

n = 60
p = 0.45

G = nx.erdos_renyi_graph(n, p)
a = 0
for i in range(n):
    a = a + G.degree(i)
print("Средняя степень практическая = ", a / n)
print("Средняя степень теоретическая = ", (n - 1) * p)