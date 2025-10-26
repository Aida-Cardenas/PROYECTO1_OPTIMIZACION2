# PROBLEMA 3 - Flujo máximo en red de acueductos
import networkx as nx

DG = nx.DiGraph()
cap = [
 ('R1','A',130), ('R1','B',115),
 ('R2','A',70), ('R2','B',90), ('R2','C',110),
 ('R3','B',140), ('R3','C',120),
 ('A','D',110), ('A','E',85),
 ('B','D',130), ('B','E',95), ('B','F',85),
 ('C','E',130), ('C','F',160),
 ('D','T',220), ('E','T',330), ('F','T',240)
]
for u,v,w in cap:
    DG.add_edge(u,v,capacity=w)

# Superfuente que conecta a R1, R2 y R3
DG.add_node('S')
DG.add_edge('S','R1',capacity=1000)
DG.add_edge('S','R2',capacity=1000)
DG.add_edge('S','R3',capacity=1000)

# Calcular flujo máximo
flow_value, flow_dict = nx.maximum_flow(DG, 'S', 'T')
print("💧 Flujo máximo total hacia T:", flow_value)
print("🔹 Aristas con flujo > 0:")
for u,fs in flow_dict.items():
    for v,f in fs.items():
        if f>0 and u!='S':
            print(f"  {u} -> {v}: {f}")
