# PROBLEMA 3 - Flujo máximo en R
library(igraph)

edges <- c('S','R1','S','R2','S','R3',
           'R1','A','R1','B',
           'R2','A','R2','B','R2','C',
           'R3','B','R3','C',
           'A','D','A','E','B','D','B','E','B','F','C','E','C','F','D','T','E','T','F','T')
caps <- c(1000,1000,1000,130,115,70,90,110,140,120,110,85,130,95,85,130,160,220,330,240)

g <- graph(edges=edges, directed=TRUE)
E(g)$capacity <- caps

mf <- max_flow(g, source=which(V(g)$name=="S")-1, target=which(V(g)$name=="T")-1, capacity=E(g)$capacity)
cat("💧 Flujo máximo total:", mf$value, "\n")
print(mf$flow)
