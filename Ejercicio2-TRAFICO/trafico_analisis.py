"""
Ejercicio 2 - Nagel-Schreckenberg: Diagrama Fundamental del Trafico
Entrada: trafico_resultados.csv (BehaviorSpace, formato Table)
"""
import pandas as pd
import matplotlib.pyplot as plt

# BehaviorSpace Table escribe 6 lineas de cabecera antes de los datos
df = pd.read_csv("trafico_resultados.csv", skiprows=6)
df.columns = [c.replace("-", "_") for c in df.columns]   # por si vienen con guion

# densidad = coches / 100 celdas
df["densidad"] = df["num_coches"] / 100

# --- Media y desviacion estandar por (p_frenado, densidad) ---
res = df.groupby(["p_frenado", "densidad"]).agg(
    vel_media=("velocidad_promedio", "mean"),
    vel_std=("velocidad_promedio", "std"),
    flujo_media=("flujo_vehicular", "mean"),
    flujo_std=("flujo_vehicular", "std"),
).reset_index()
print(res.round(3).to_string(index=False))

etiquetas = {0.0: "p_frenado = 0.0 (ideales)", 0.3: "p_frenado = 0.3 (reales)"}
estilos = {0.0: ("o-", "tab:blue"), 0.3: ("s-", "tab:red")}

# --- Grafica 1: densidad vs velocidad promedio ---
plt.figure(figsize=(7, 5))
for p, g in res.groupby("p_frenado"):
    fmt, col = estilos[round(p, 1)]
    plt.errorbar(g["densidad"], g["vel_media"], yerr=g["vel_std"], fmt=fmt,
                 color=col, capsize=4, label=etiquetas[round(p, 1)])
plt.xlabel("densidad (coches / celda)")
plt.ylabel("velocidad promedio")
plt.title("Diagrama fundamental: densidad vs velocidad")
plt.grid(alpha=0.3); plt.legend()
plt.savefig("grafica1_velocidad.png", dpi=150, bbox_inches="tight")

# --- Grafica 2: densidad vs flujo vehicular ---
plt.figure(figsize=(7, 5))
for p, g in res.groupby("p_frenado"):
    fmt, col = estilos[round(p, 1)]
    plt.errorbar(g["densidad"], g["flujo_media"], yerr=g["flujo_std"], fmt=fmt,
                 color=col, capsize=4, label=etiquetas[round(p, 1)])
plt.xlabel("densidad (coches / celda)")
plt.ylabel("flujo vehicular (densidad x velocidad)")
plt.title("Diagrama fundamental: densidad vs flujo")
plt.grid(alpha=0.3); plt.legend()
plt.savefig("grafica2_flujo.png", dpi=150, bbox_inches="tight")
plt.show()

# --- Respuestas (los numeros salen de tus datos) ---
print("\nPREGUNTA 1 - Capacidad critica")
maximos = res.loc[res.groupby("p_frenado")["flujo_media"].idxmax()]
for _, r in maximos.iterrows():
    print(f"p_frenado={r['p_frenado']}: flujo maximo = {r['flujo_media']:.3f} "
          f"en densidad = {r['densidad']:.2f}")
print("""
Respuesta: el flujo sube casi linealmente con la densidad (flujo libre: cada
coche va a velocidad maxima) hasta una densidad critica; despues la
interaccion entre coches obliga a frenar y el flujo cae (atasco fantasma).
Teoricamente, con p_frenado = 0 la densidad critica es 1/(velocidad_maxima+1)
= 1/6 = 0.167; con nuestros pasos de 0.1 el maximo se observa en la densidad
medida mas cercana (ver arriba). Con p_frenado = 0.3 el pico aparece a una
densidad menor.
""")

print("PREGUNTA 2 - Impacto humano")
for p, g in res.groupby("p_frenado"):
    print(f"p_frenado={p}: flujo max = {g['flujo_media'].max():.3f}, "
          f"std promedio entre replicas (flujo) = {g['flujo_std'].mean():.3f}")
print("""
Respuesta: la aleatoriedad (frenados espontaneos) reduce la capacidad maxima
de la via, porque cada frenado se propaga hacia atras y genera ondas de
congestion que aparecen aun a densidades donde un conductor ideal fluiria
libremente. Ademas aumenta mucho la variabilidad entre replicas: con
p_frenado = 0 el sistema converge siempre al mismo estado (std ~ 0), mientras
que con p_frenado = 0.3 el resultado depende de la historia estocastica de
cada corrida (formacion y disolucion de atascos).
""")
