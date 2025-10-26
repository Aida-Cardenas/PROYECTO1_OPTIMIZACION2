# PROBLEMA 1 - Minimizar tiempo con restricción de presupuesto
import itertools

# Datos (tiempos en meses, costos en millones)
tiempo = {
    '1N':5,'1P':4,'1Q':2,
    '2P':3,'2Q':2,
    '3P':5,'3Q':3,
    '4P':2,'4Q':1
}
costo = {
    '1N':5,'1P':9,'1Q':14,
    '2P':10,'2Q':15,
    '3P':14,'3Q':19,
    '4P':6,'4Q':9
}
presupuesto = 50

# Enumerar todas las combinaciones posibles
mejor = None
mejor_combo = None
for e1 in ['1N','1P','1Q']:
    for e2 in ['2P','2Q']:
        for e3 in ['3P','3Q']:
            for e4 in ['4P','4Q']:
                combo = [e1,e2,e3,e4]
                costo_total = sum(costo[i] for i in combo)
                tiempo_total = sum(tiempo[i] for i in combo)
                if costo_total <= presupuesto:
                    if mejor is None or tiempo_total < mejor:
                        mejor = tiempo_total
                        mejor_combo = (combo, costo_total, tiempo_total)

print("🔹 Mejor combinación:", mejor_combo[0])
print("💰 Costo total:", mejor_combo[1], "millones")
print("⏱️ Tiempo total:", mejor_combo[2], "meses")
