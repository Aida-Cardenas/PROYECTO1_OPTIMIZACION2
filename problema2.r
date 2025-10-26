# PROBLEMA 2 - Árbol de expansión mínima
library(igraph)

# Crear grafo
edges <- c('P','S1','P','S2','P','S3','P','S4','P','S5',
           'S1','S2','S1','S3','S1','S4','S1','S5',
           'S2','S3','S2','S4','S2','S5',
           'S3','S4','S3','S5','S4','S5')

pesos <- c(190,70,115,270,160,100,110,215,50,140,120,220,175,80,310)

g <- graph(edges=edges, directed=FALSE)
E(g)$weight <- pesos

# Árbol mínimo
mst_g <- mst(g, weights=E(g)$weight)
print(mst_g)
cat("Costo total MST:", sum(E(mst_g)$weight), "\n")
