estudiantes = [
    ("Ana", 85, 90, 78, 92),
    ("Luis", 88, 76, 95),
    ("Carlos", 100, 98),
    ("María", 70, 80, 75, 85, 90)
]

resumen = {}

for estudiante in estudiantes:
    nombre, *calificaciones = estudiante  # unpacking extendido

    promedio = sum(calificaciones) / len(calificaciones) #se usa sum para sumar las calificaciones y len para contar cuántas calificaciones hay, así se obtiene el promedio
    maximo = max(calificaciones) #se usa max para encontrar la calificación más alta entre las calificaciones del estudiante
    minimo = min(calificaciones)#se usa min para encontrar la calificación más baja entre las calificaciones del estudiante

    resumen[nombre] = {
        "promedio": promedio,
        "max": maximo,
        "min": minimo
    }

nombre_mejor, datos_mejor = max(resumen.items(), key=lambda par: par[1]["promedio"])

#EJERCICIO 2

print("Resumen:", resumen)
print("Mejor promedio:", nombre_mejor, "con", datos_mejor["promedio"])


transacciones = [
    ("2024-01-10", "Ana", "deposito", 5000, "MXN"),
    ("2024-01-12", "Luis", "retiro", 1500, "MXN"),
    ("2024-01-15", "Ana", "retiro", 2000, "MXN"),
    ("2024-01-18", "Carlos", "deposito", 7000, "MXN")
]

balances = {}

# Unpacking directo en el ciclo
for fecha, cliente, tipo, monto, moneda in transacciones:

    if cliente not in balances:
        balances[cliente] = 0

    if tipo == "deposito":
        balances[cliente] += monto
    else:
        balances[cliente] -= monto

# Cliente con mayor balance usando unpacking
cliente_mayor, balance_mayor = max(
    balances.items(),
    key=lambda par: par[1]
)

print("Balances finales:", balances)
print("Cliente con mayor balance:", cliente_mayor, "con", balance_mayor, moneda)

#EJERCICIO 3