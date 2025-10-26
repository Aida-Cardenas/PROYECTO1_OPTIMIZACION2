# PROBLEMA 1 - Minimizar tiempo con restricción de presupuesto
tiempo <- list('1N'=5,'1P'=4,'1Q'=2,'2P'=3,'2Q'=2,'3P'=5,'3Q'=3,'4P'=2,'4Q'=1)
costo <- list('1N'=5,'1P'=9,'1Q'=14,'2P'=10,'2Q'=15,'3P'=14,'3Q'=19,'4P'=6,'4Q'=9)
presupuesto <- 50

mejor_tiempo <- Inf
mejor_combo <- NULL

for (e1 in c('1N','1P','1Q')) {
  for (e2 in c('2P','2Q')) {
    for (e3 in c('3P','3Q')) {
      for (e4 in c('4P','4Q')) {
        combo <- c(e1,e2,e3,e4)
        costo_total <- sum(unlist(costo)[combo])
        tiempo_total <- sum(unlist(tiempo)[combo])
        if (costo_total <= presupuesto && tiempo_total < mejor_tiempo) {
          mejor_tiempo <- tiempo_total
          mejor_combo <- list(combo=combo, costo=costo_total, tiempo=tiempo_total)
        }
      }
    }
  }
}
print(mejor_combo)
