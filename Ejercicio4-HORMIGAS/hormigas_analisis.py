"""
Ejercicio 4 - Hormigas y estigmergia: efecto de la tasa de evaporacion
Entrada: hormigas_resultados.csv (BehaviorSpace, formato Table)
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# BehaviorSpace Table escribe 6 lineas de cabecera antes de los datos
df = pd.read_csv("hormigas_resultados.csv", skiprows=6)
df.columns = [c.replace("-", "_") for c in df.columns]

# % de viajes a cada fuente (NaN si la corrida no hizo ningun viaje)
total = df["viajes_A"] + df["viajes_B"]
df["pct_A"] = np.where(total > 0, 100 * df["viajes_A"] / total, np.nan)
df["pct_B"] = np.where(total > 0, 100 * df["viajes_B"] / total, np.nan)

# --- Media y desviacion estandar por tasa de evaporacion (30 replicas c/u) ---
res = df.groupby("tasa_evaporacion").agg(
    comida_media=("comida_recolectada", "mean"),
    comida_std=("comida_recolectada", "std"),
    pctA_media=("pct_A", "mean"),
    pctA_std=("pct_A", "std"),
    pctB_media=("pct_B", "mean"),
    pctB_std=("pct_B", "std"),
).reset_index()
print(res.round(2).to_string(index=False))

# --- Grafica 1: tasa de evaporacion vs comida recolectada ---
plt.figure(figsize=(7, 5))
plt.errorbar(res["tasa_evaporacion"], res["comida_media"], yerr=res["comida_std"],
             fmt="o-", capsize=4)
plt.xlabel("tasa_evaporacion")
plt.ylabel("comida_recolectada promedio (1000 ticks)")
plt.title("Hormigas: evaporacion vs recoleccion")
plt.grid(alpha=0.3)
plt.savefig("grafica1_comida.png", dpi=150, bbox_inches="tight")

# --- Grafica 2: % de explotacion Fuente A vs Fuente B ---
x = np.arange(len(res))
w = 0.38
plt.figure(figsize=(8, 5))
plt.bar(x - w / 2, res["pctA_media"], w, yerr=res["pctA_std"], capsize=3,
        label="Fuente A (cercana)", color="tab:cyan")
plt.bar(x + w / 2, res["pctB_media"], w, yerr=res["pctB_std"], capsize=3,
        label="Fuente B (lejana)", color="tab:orange")
plt.xticks(x, res["tasa_evaporacion"])
plt.xlabel("tasa_evaporacion")
plt.ylabel("% de viajes")
plt.title("Explotacion de cada fuente segun la evaporacion")
plt.legend(); plt.grid(alpha=0.3, axis="y")
plt.savefig("grafica2_fuentes.png", dpi=150, bbox_inches="tight")
plt.show()

# --- Respuestas (los numeros salen de tus datos) ---
print("\nPREGUNTA 1 - Evaporacion optima")
mejor = res.loc[res["comida_media"].idxmax()]
print(f"La tasa que maximiza la recoleccion es {mejor['tasa_evaporacion']} "
      f"(comida promedio = {mejor['comida_media']:.1f}).")
print("""
Respuesta: la evaporacion es el mecanismo de "olvido" de la colonia y necesita
un punto medio.
- Muy baja (0.01): el rastro casi no se evapora, la feromona se acumula hasta
  el tope (100) en muchos parches, incluso en trayectos viejos o poco
  eficientes. El gradiente deja de ser informativo y las hormigas quedan
  atrapadas siguiendo caminos saturados y dando vueltas cerca del nido.
- Muy alta (0.50): el rastro pierde la mitad de su valor en cada tick y
  desaparece antes de que otra hormiga lo encuentre. No hay refuerzo, no se
  forma un camino estable y la colonia se comporta casi como hormigas
  caminando al azar.
- Intermedia: el rastro dura lo suficiente para reclutar a otras hormigas, pero
  los caminos malos se borran y los buenos se refuerzan.
""")

print("PREGUNTA 2 - Emergencia del camino mas corto")
print(f"Con la tasa optima, la Fuente A recibe en promedio "
      f"{res.loc[res['comida_media'].idxmax(), 'pctA_media']:.1f}% de los viajes.")
print("""
Respuesta: es un proceso de retroalimentacion positiva (estigmergia). Ninguna
hormiga conoce las coordenadas de las fuentes; solo sabe volver al nido y
seguir feromona. La Fuente A, al estar mas cerca, se encuentra antes por
exploracion aleatoria y su ida y vuelta es mas corta: cada hormiga completa
mas viajes por unidad de tiempo y deposita mas feromona por tick en ese
camino. Mas feromona atrae a mas hormigas, que depositan aun mas. El camino
a B es mas largo, recibe refuerzo mas lento y la evaporacion lo debilita mas
(hay que mantener concentracion en mas parches), asi que pierde la
competencia. Sin control central, la colonia "elige" el camino corto.
""")
