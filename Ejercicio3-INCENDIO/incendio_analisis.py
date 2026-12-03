"""
Ejercicio 3 - Incendio forestal (percolacion): analisis del umbral critico
Entrada: incendio_resultados.csv  (BehaviorSpace, Table, cortafuegos? = false)
Opcional: incendio_cortafuegos.csv (mismo experimento con cortafuegos? = true)
"""
import os
import pandas as pd
import matplotlib.pyplot as plt


def cargar(ruta):
    df = pd.read_csv(ruta, skiprows=6)          # 6 lineas de cabecera de BehaviorSpace
    df.columns = [c.replace("-", "_") for c in df.columns]
    return df.groupby("probabilidad_propagacion").agg(
        quemado_media=("porcentaje_quemado", "mean"),
        quemado_std=("porcentaje_quemado", "std"),
        p_atraviesa=("atraviesa", "mean"),       # fraccion de replicas que cruzan el bosque
    ).reset_index()


res = cargar("incendio_resultados.csv")
print(res.round(3).to_string(index=False))

hay_cf = os.path.exists("incendio_cortafuegos.csv")
res_cf = cargar("incendio_cortafuegos.csv") if hay_cf else None

# --- Grafica 1: % de bosque quemado vs probabilidad de propagacion ---
plt.figure(figsize=(7, 5))
plt.errorbar(res["probabilidad_propagacion"], res["quemado_media"],
             yerr=res["quemado_std"], fmt="o-", capsize=3, label="sin cortafuegos")
if hay_cf:
    plt.errorbar(res_cf["probabilidad_propagacion"], res_cf["quemado_media"],
                 yerr=res_cf["quemado_std"], fmt="s--", color="tab:red",
                 capsize=3, label="con cortafuegos")
plt.xlabel("probabilidad_propagacion (%)")
plt.ylabel("% de bosque quemado")
plt.title("Incendio forestal: transicion de percolacion")
plt.grid(alpha=0.3); plt.legend()
plt.savefig("grafica1_quemado.png", dpi=150, bbox_inches="tight")

# --- Grafica 2: probabilidad de que el fuego atraviese el bosque ---
plt.figure(figsize=(7, 5))
plt.plot(res["probabilidad_propagacion"], res["p_atraviesa"], "o-", label="sin cortafuegos")
if hay_cf:
    plt.plot(res_cf["probabilidad_propagacion"], res_cf["p_atraviesa"], "s--",
             color="tab:red", label="con cortafuegos")
plt.axhline(0.5, color="gray", ls=":")
plt.xlabel("probabilidad_propagacion (%)")
plt.ylabel("fraccion de replicas donde el fuego cruza el bosque")
plt.title("Probabilidad de atravesar el bosque")
plt.grid(alpha=0.3); plt.legend()
plt.savefig("grafica2_atraviesa.png", dpi=150, bbox_inches="tight")
plt.show()

# --- Respuestas (los numeros salen de tus datos) ---
print("\nPREGUNTA 1 - Umbral critico")
cruza = res[res["p_atraviesa"] >= 0.5]
casi_todo = res[res["quemado_media"] >= 90]
if len(cruza):
    print(f"El fuego cruza el bosque en al menos 50% de las replicas desde "
          f"p = {cruza['probabilidad_propagacion'].iloc[0]}%.")
if len(casi_todo):
    print(f"Se quema en promedio >= 90% del bosque desde "
          f"p = {casi_todo['probabilidad_propagacion'].iloc[0]}%.")
print("""
Respuesta: hay una transicion de fase. Por debajo del umbral el fuego se
apaga rapido y quema solo un grupo pequeno de arboles; por encima, aparece
un cluster conectado que cruza todo el bosque. En una malla cuadrada con
vecindad de 4 el umbral teorico (percolacion de enlaces) es p = 50%, y cerca
de ese valor el resultado es muy variable entre replicas (std alta). Para
que se queme "casi todo" el bosque hace falta una probabilidad algo mayor
al umbral (ver el valor de arriba).
""")

print("PREGUNTA 2 - Cortafuegos")
if hay_cf:
    print("Comparacion con cortafuegos (ver grafica 1): el % quemado maximo con "
          f"cortafuegos es {res_cf['quemado_media'].max():.1f}% vs "
          f"{res['quemado_media'].max():.1f}% sin ellos.")
print("""
Respuesta: las filas de cortafuegos son patches que nunca pueden ser rojos,
asi que el fuego no puede cruzarlas (solo se propaga a vecinos ortogonales).
El bosque queda dividido en franjas aisladas: el incendio queda confinado a
la franja donde empezo, el % quemado total baja aunque la probabilidad sea
alta, y el umbral de "atravesar el bosque completo" deja de alcanzarse. En
la realidad habria que modelar tambien saltos de brasas (propagacion a
distancia), que pueden saltarse un cortafuegos con cierta probabilidad.
""")
