import numpy as np
import matplotlib.pyplot as plt

equipos = np.loadtxt(
    "equiposChampions.csv",
    delimiter=",",
    usecols=(2, 3, 4, 5, 6),
    skiprows=1,
)

nombres = np.loadtxt(
    "equiposChampions.csv",
    delimiter=",",
    usecols=(0,),
    skiprows=1,
    dtype=str,
)

print(equipos)

ganados = equipos[:, 0]
empatados = equipos[:, 1]
perdidos = equipos[:, 2]
goles_favor = equipos[:, 3]
goles_contra = equipos[:, 4]

puntos = ganados * 3 + empatados * 1 + perdidos * 0

diferencia_goles = goles_favor - goles_contra

orden = np.lexsort((-diferencia_goles, -puntos))

tabla = np.column_stack((
    nombres[orden],
    puntos[orden].astype(int),
    diferencia_goles[orden].astype(int),
))

np.savetxt(
    "tabla_posiciones.csv",
    tabla,
    delimiter=",",
    fmt="%s",
    header="equipo,puntos,diferencia_goles",
    comments="",
)

print("Archivo tabla_posiciones.csv generado")

plt.figure(figsize=(12, 6))
plt.bar(nombres[orden], puntos[orden], color="royalblue")
plt.title("Puntos obtenidos por equipo - Champions League")
plt.xlabel("Equipos")
plt.ylabel("Puntos")
plt.xticks(rotation=60, ha="right")
plt.tight_layout()
plt.savefig("grafica_puntos.png", dpi=150)
plt.show()