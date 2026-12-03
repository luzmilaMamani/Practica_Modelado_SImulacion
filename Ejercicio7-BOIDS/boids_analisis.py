"""
Ejercicio 7 - Boids: transicion orden-desorden segun peso_alineacion
Entrada: boids_resultados.csv (BehaviorSpace, formato Table)
"""
import pandas as pd
import matplotlib.pyplot as plt

# BehaviorSpace Table escribe 6 lineas de cabecera antes de los datos
df = pd.read_csv("boids_resultados.csv", skiprows=6)
df.columns = [c.replace("-", "_") for c in df.columns]

# --- Media y desviacion estandar por peso_alineacion (30 replicas c/u) ---
res = df.groupby("peso_alineacion").agg(
    pol_media=("polarizacion", "mean"),
    pol_std=("polarizacion", "std"),
    vec_media=("vecinos_promedio", "mean"),
    vec_std=("vecinos_promedio", "std"),
).reset_index()
print(res.round(3).to_string(index=False))

# --- Grafica 1: peso_alineacion vs polarizacion ---
plt.figure(figsize=(7, 5))
plt.errorbar(res["peso_alineacion"], res["pol_media"], yerr=res["pol_std"],
             fmt="o-", capsize=4, label="polarizacion (media ± std)")
plt.axhline(0.85, color="gray", ls="--", label="umbral 0.85")
plt.xlabel("peso_alineacion")
plt.ylabel("polarizacion promedio (0 a 1)")
plt.title("Boids: transicion orden-desorden")
plt.ylim(0, 1.05)
plt.grid(alpha=0.3); plt.legend()
plt.savefig("grafica1_polarizacion.png", dpi=150, bbox_inches="tight")

# --- Grafica 2: peso_alineacion vs vecinos promedio ---
plt.figure(figsize=(7, 5))
plt.errorbar(res["peso_alineacion"], res["vec_media"], yerr=res["vec_std"],
             fmt="s-", color="tab:green", capsize=4)
plt.xlabel("peso_alineacion")
plt.ylabel("vecinos_promedio")
plt.title("Boids: agrupamiento segun la alineacion")
plt.grid(alpha=0.3)
plt.savefig("grafica2_vecinos.png", dpi=150, bbox_inches="tight")
plt.show()

# --- Respuestas (los numeros salen de tus datos) ---
print("\nPREGUNTA 1 - Transicion de fase")
sobre = res[res["pol_media"] > 0.85]
if len(sobre):
    print(f"La polarizacion promedio supera 0.85 desde peso_alineacion = "
          f"{sobre['peso_alineacion'].iloc[0]} "
          f"(polarizacion = {sobre['pol_media'].iloc[0]:.2f}).")
else:
    print("Ningun valor supera 0.85; revisa las graficas.")
print("""
Respuesta: con peso_alineacion bajo (0 a ~0.3) la polarizacion es cercana a 0:
cada agente apunta a una direccion distinta y los vectores se cancelan
(movimiento caotico). Al aumentar el peso, aparece una transicion donde la
polarizacion sube rapidamente (la alineacion con los vecinos se propaga por
el grupo) hasta valores > 0.85, y despues se satura cerca de 1 (bandada
sincronizada). Es una transicion orden-desorden: un cambio cualitativo del
comportamiento colectivo a partir de un peso critico, sin lider central.
""")

print("PREGUNTA 2 - Tension entre reglas")
print("""
Respuesta: con peso_cohesion y peso_separacion altos y peso_alineacion = 0.0,
los agentes se atraen hacia el centro de masa del grupo pero se repelen si
estan muy cerca. Sin alineacion no hay una direccion comun: el grupo forma
nubes o remolinos (milling) donde cada agente circula en torno al centro, o
cumulos que se mueven de forma desordenada.
- polarizacion: queda cercana a 0, porque los rumbos apuntan en todas las
  direcciones (en un remolino las velocidades se compensan entre si).
- vecinos_promedio: se mantiene alto (agrupamiento), sobre todo si la
  cohesion domina a la separacion. Es decir: el grupo esta unido pero NO
  sincronizado. Esto muestra que cohesion y alineacion son mecanismos
  distintos: agruparse no implica moverse en la misma direccion.
(Para verlo en NetLogo: peso_separacion=3, peso_cohesion=3, peso_alineacion=0.)
""")
