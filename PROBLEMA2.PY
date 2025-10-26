# PROBLEMA 2 - Árbol de expansión mínima
import networkx as nx

# Definir nodos y distancias
distancias = {
 ('P','S1'):190, ('P','S2'):70, ('P','S3'):115, ('P','S4'):270, ('P','S5'):160,
 ('S1','S2'):100, ('S1','S3'):110, ('S1','S4'):215, ('S1','S5'):50,
 ('S2','S3'):140, ('S2','S4'):120, ('S2','S5'):220,
 ('S3','S4'):175, ('S3','S5'):80,
 ('S4','S5'):310
}

G = nx.Graph()
for (u,v),w in distancias.items():
    G.add_edge(u, v, weight=w)

# MST usando algoritmo de Kruskal
T = nx.minimum_spanning_tree(G, weight='weight')

print("🔹 Aristas seleccionadas (u-v: distancia):")
for u,v,d in T.edges(data=True):
    print(f"  {u} - {v} : {d['weight']}")
print("💰 Costo total MST:", sum(d['weight'] for (_,_,d) in T.edges(data=True)))
