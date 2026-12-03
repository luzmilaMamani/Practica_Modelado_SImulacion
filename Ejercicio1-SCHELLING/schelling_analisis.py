"""
Ejercicio 1 - Schelling: analisis del barrido de umbral_similitud
Entrada: schelling_resultados.csv (BehaviorSpace, formato Table)
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# BehaviorSpace Table escribe 6 lineas de cabecera antes de los datos
df = pd.read_csv("/Users/Luz/Downloads/modelado-trabajopractico/Ejercicio1-SCHELLING/schelling_resultados.csv", skiprows=6)
df = df.rename(columns={
    "porcentaje-felices": "felices",
    "similitud-real": "similitud",
})

# --- Media y desviacion estandar por umbral (30 replicas c/u) ---
res = df.groupby("umbral_similitud").agg(
    sim_media=("similitud", "mean"),
    sim_std=("similitud", "std"),
    ticks_media=("ticks", "mean"),
    ticks_std=("ticks", "std"),
    pct_convergieron=("felices", lambda s: (s == 100).mean() * 100),
).reset_index()
print(res.round(2).to_string(index=False))

# --- Grafica 1: umbral vs similitud real (con y = x) ---
plt.figure(figsize=(7, 5))
plt.errorbar(res["umbral_similitud"], res["sim_media"], yerr=res["sim_std"],
             fmt="o-", capsize=4, label="Similitud real (media ± std)")
plt.plot([0, 100], [0, 100], "k--", label="y = x")
plt.xlabel("umbral_similitud (%)")
plt.ylabel("% similitud real promedio")
plt.title("Schelling: tolerancia individual vs segregacion emergente")
plt.xlim(0, 90); plt.ylim(0, 105)
plt.grid(alpha=0.3); plt.legend()
plt.savefig("grafica1_similitud.png", dpi=150, bbox_inches="tight")

# --- Grafica 2: umbral vs ticks de convergencia ---
plt.figure(figsize=(7, 5))
plt.errorbar(res["umbral_similitud"], res["ticks_media"], yerr=res["ticks_std"],
             fmt="s-", color="tab:red", capsize=4)
plt.axhline(500, color="gray", ls="--", label="limite 500 ticks")
plt.xlabel("umbral_similitud (%)")
plt.ylabel("ticks promedio de convergencia")
plt.title("Schelling: tiempo de convergencia")
plt.grid(alpha=0.3); plt.legend()
plt.savefig("grafica2_ticks.png", dpi=150, bbox_inches="tight")
plt.show()

# --- Respuestas (los numeros salen de tus datos) ---
fila30 = res[res["umbral_similitud"] == 30].iloc[0]
print("\nPREGUNTA 1")
print(f"Con umbral 30% la similitud real promedio es {fila30['sim_media']:.1f}% "
      f"(± {fila30['sim_std']:.1f}).")
print("""
Respuesta: aunque cada agente solo exige que >= 30% de sus vecinos sean
de su grupo (tolerancia alta), el resultado macro es mucho mas segregado.
Cada vez que un agente infeliz se muda, cambia la composicion del vecindario
que deja y del que llega: deja un vecindario con un poco menos de su grupo
(lo que puede volver infelices a otros) y refuerza uno donde ya era mayoria.
Es un ciclo de retroalimentacion: las pequenas preferencias se amplifican y
se forman clusters. Es un fenomeno emergente: la segregacion no esta en
ninguna regla individual, surge de la interaccion.
""")

print("PREGUNTA 2")
colapso = res[res["pct_convergieron"] < 50]
if len(colapso):
    u = colapso["umbral_similitud"].iloc[0]
    print(f"El sistema colapsa desde umbral = {u}% "
          f"(menos del 50% de las replicas convergen en 500 ticks).")
else:
    print("Ningun umbral baja del 50% de convergencia; mira la grafica 2.")
print("""
Respuesta: a umbrales altos casi nadie puede estar feliz a la vez con solo
20% de celdas vacias (todos buscan vecindarios mayoritariamente de su grupo
y compiten por pocos espacios), asi que los agentes siguen mudandose y el
sistema llega a los 500 ticks sin alcanzar %_felices = 100.
""")
