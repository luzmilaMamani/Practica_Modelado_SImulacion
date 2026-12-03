# Trabajo Práctico N° 3 — Simulación Basada en Agentes (ABS)

**Universidad Católica Boliviana "San Pablo"** · Facultad de Ingeniería · Ingeniería de Sistemas
**Autora:** Luzmila Mamani Asillanes

Repositorio con los siete modelos del TP N° 3, implementados en **NetLogo** y, cuando el enunciado lo pide, analizados con **Python** (`pandas` + `matplotlib`) a partir de experimentos de **BehaviorSpace**.

## Índice

| N°  | Ejercicio                                                                               | Carpeta                 | Python |
| --- | --------------------------------------------------------------------------------------- | ----------------------- | :----: |
| 1   | [Segregación espacial (Schelling)](#1-segregación-espacial-schelling)                   | `Ejercicio1-SCHELLING/` |   Sí   |
| 2   | [Flujo de tráfico (Nagel-Schreckenberg)](#2-flujo-de-tráfico-nagel-schreckenberg)       | `Ejercicio2-TRAFICO/`   |   Sí   |
| 3   | [Incendio forestal (percolación)](#3-incendio-forestal-percolación)                     | `Ejercicio3-INCENDIO/`  |   Sí   |
| 4   | [Hormigas y estigmergia](#4-hormigas-y-estigmergia)                                     | `Ejercicio4-HORMIGAS/`  |   Sí   |
| 5   | [Difusión de una innovación (ODD)](#5-difusión-de-una-innovación-tecnológica-odd)       | `Ejercicio5-DIFUSION/`  |   No   |
| 6   | [Tragedia de los comunes: pesca (ODD)](#6-tragedia-de-los-comunes-pesca-sostenible-odd) | `Ejercicio6-PESCA/`     |   No   |
| 7   | [Flocking (Boids)](#7-flocking-boids)                                                   | `Ejercicio7-BOIDS/`     |   Sí   |

## Cómo leer cada carpeta

Todas las carpetas siguen el mismo esquema de archivos:

| Tipo de archivo            | Qué es                                                                                                                     |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `*.nlogox`                 | Modelo de NetLogo (el archivo de la simulación).                                                                           |
| `*_analisis.py`            | Código en Python que procesa el `.csv`, calcula media y desviación estándar, genera las gráficas e imprime las respuestas. |
| `*_resultados.csv`         | Datos crudos exportados por el experimento de BehaviorSpace (formato Table).                                               |
| `captura_netlogo*.png`     | Captura de la simulación corriendo en NetLogo.                                                                             |
| `grafica*.png`             | Gráficas generadas por el script de Python.                                                                                |
| `analisis_resultados*.png` | Captura de la salida del script de Python (tablas y descripciones/respuestas impresas).                                    |

---

## 1. Segregación espacial (Schelling)

Cuadrícula 2D con 80 % de celdas ocupadas y dos grupos iguales (A y B). Cada agente evalúa sus 8 vecinos (vecindario de Moore) y, si la proporción de vecinos de su grupo es menor que `umbral_similitud`, se muda a una celda vacía al azar.

**Experimento:** `umbral_similitud` de 10 % a 80 % (pasos de 10), 30 réplicas por nivel, parada al llegar a 100 % de felices o a 500 ticks.

| Archivo                    | Descripción                                                        |
| -------------------------- | ------------------------------------------------------------------ |
| `Schelling.nlogox`         | Modelo de NetLogo                                                  |
| `schelling_analisis.py`    | Código en Python del análisis                                      |
| `schelling_resultados.csv` | Datos del experimento de BehaviorSpace                             |
| `captura_netlogo1.png`     | Captura de la simulación en NetLogo                                |
| `grafica1_similitud.png`   | Gráfica 1: umbral vs. similitud real promedio (con la recta y = x) |
| `grafica2_ticks.png`       | Gráfica 2: umbral vs. ticks de convergencia                        |
| `analisis_resultados1.png` | Captura de la salida del script de Python                          |

**Simulación en NetLogo**

![Simulación de Schelling en NetLogo](Ejercicio1-SCHELLING/captura_netlogo1.png)

**Gráficas del análisis**

| ![Umbral vs. similitud real](Ejercicio1-SCHELLING/grafica1_similitud.png) | ![Umbral vs. ticks de convergencia](Ejercicio1-SCHELLING/grafica2_ticks.png) |
| ------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |

**Salida del script de Python**

![Salida del análisis del ejercicio 1](Ejercicio1-SCHELLING/analisis_resultados1.png)

---

## 2. Flujo de tráfico (Nagel-Schreckenberg)

Autopista circular de 100 celdas con las reglas de aceleración, frenado por distancia, aleatoriedad y movimiento.

**Experimento:** `num_coches` de 10 a 90 (pasos de 10), `p_frenado` = 0.0 y 0.3, `velocidad_maxima` = 5, 30 réplicas por combinación, 300 ticks.

| Archivo                      | Descripción                                                       |
| ---------------------------- | ----------------------------------------------------------------- |
| `nagel-schreckengerg.nlogox` | Modelo de NetLogo                                                 |
| `trafico_analisis.py`        | Código en Python del análisis                                     |
| `trafico_resultados.csv`     | Datos del experimento de BehaviorSpace                            |
| `captura_netlogo2.png`       | Captura de la simulación en NetLogo                               |
| `grafica1_velocidad.png`     | Gráfica 1: densidad vs. velocidad promedio (diagrama fundamental) |
| `grafica2_flujo.png`         | Gráfica 2: densidad vs. flujo vehicular                           |
| `analisis_resultados2.png`   | Captura de la salida del script de Python                         |

**Simulación en NetLogo**

![Simulación de tráfico en NetLogo](Ejercicio2-TRAFICO/captura_netlogo2.png)

**Gráficas del análisis**

| ![Densidad vs. velocidad promedio](Ejercicio2-TRAFICO/grafica1_velocidad.png) | ![Densidad vs. flujo vehicular](Ejercicio2-TRAFICO/grafica2_flujo.png) |
| ----------------------------------------------------------------------------- | ---------------------------------------------------------------------- |

**Salida del script de Python**

![Salida del análisis del ejercicio 2](Ejercicio2-TRAFICO/analisis_resultados2.png)

---

## 3. Incendio forestal (percolación)

Modelo solo con _patches_ (verde = árbol sano, rojo = en llamas, negro = ceniza). Cada patch en llamas intenta incendiar a sus 4 vecinos ortogonales con `probabilidad_propagacion`. Incluye un _switch_ de cortafuegos (filas de patches que nunca se queman).

**Análisis (opcional en el enunciado):** barrido de `probabilidad_propagacion` para ubicar el umbral crítico, con y sin cortafuegos.

| Archivo                            | Descripción                                                                                        |
| ---------------------------------- | -------------------------------------------------------------------------------------------------- |
| `Incendio.nlogox`                  | Modelo de NetLogo                                                                                  |
| `incendio_analisis.py`             | Código en Python del análisis                                                                      |
| `incendio_resultados.csv`          | Datos del experimento sin cortafuegos                                                              |
| `incendio_cortafuegos.csv`         | Datos del experimento con cortafuegos                                                              |
| `captura_netlogo3_incendio.png`    | Captura de la simulación del incendio en NetLogo                                                   |
| `captura_netlogo3_cortafuegos.png` | Captura de la simulación con cortafuegos                                                           |
| `grafica1_quemado.png`             | Gráfica 1: probabilidad de propagación vs. % de bosque quemado                                     |
| `grafica2_atraviesa.png`           | Gráfica 2: probabilidad de propagación vs. fracción de réplicas donde el fuego atraviesa el bosque |
| `analisis_resultados3.png`         | Captura de la salida del script de Python                                                          |

**Simulación en NetLogo**

| ![Incendio forestal en NetLogo](Ejercicio3-INCENDIO/captura_netlogo3_incendio.png) | ![Incendio forestal con cortafuegos](Ejercicio3-INCENDIO/captura_netlogo3_cortafuegos.png) |
| ---------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |

**Gráficas del análisis**

| ![Probabilidad vs. porcentaje quemado](Ejercicio3-INCENDIO/grafica1_quemado.png) | ![Probabilidad de atravesar el bosque](Ejercicio3-INCENDIO/grafica2_atraviesa.png) |
| -------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |

**Salida del script de Python**

![Salida del análisis del ejercicio 3](Ejercicio3-INCENDIO/analisis_resultados3.png)

---

## 4. Hormigas y estigmergia

Mundo de 51 × 51 con un nido en el centro y dos fuentes de comida (A cercana, B lejana). Las hormigas depositan feromona al volver al nido y la siguen al explorar; la feromona se evapora con `tasa_evaporacion`.

**Experimento:** 100 hormigas, `tasa_evaporacion` ∈ {0.01, 0.05, 0.10, 0.20, 0.35, 0.50}, 30 réplicas por nivel, 1000 ticks.

| Archivo                         | Descripción                                                         |
| ------------------------------- | ------------------------------------------------------------------- |
| `hormigas.nlogox`               | Modelo de NetLogo                                                   |
| `hormigas_analisis.py`          | Código en Python del análisis                                       |
| `hormigas_resultados.csv`       | Datos del experimento de BehaviorSpace                              |
| `captura_netlogo4_hormigas.png` | Captura de la simulación en NetLogo                                 |
| `grafica1_comida.png`           | Gráfica 1: tasa de evaporación vs. comida recolectada               |
| `grafica2_fuentes.png`          | Gráfica 2: % de explotación de la fuente A (cercana) vs. B (lejana) |
| `analisis_resultados4.png`      | Captura de la salida del script de Python                           |

**Simulación en NetLogo**

![Simulación de hormigas en NetLogo](Ejercicio4-HORMIGAS/captura_netlogo4_hormigas.png)

**Gráficas del análisis**

| ![Evaporación vs. comida recolectada](Ejercicio4-HORMIGAS/grafica1_comida.png) | ![Explotación de la fuente A vs. B](Ejercicio4-HORMIGAS/grafica2_fuentes.png) |
| ------------------------------------------------------------------------------ | ----------------------------------------------------------------------------- |

**Salida del script de Python**

![Salida del análisis del ejercicio 4](Ejercicio4-HORMIGAS/analisis_resultados4.png)

---

## 5. Difusión de una innovación tecnológica (ODD)

200 personas distribuidas en el espacio. Cada persona adopta la innovación por influencia de los vecinos dentro de un radio de 3 (`umbral-influencia`) o espontáneamente por publicidad (`probabilidad-publicidad`). El patrón esperado es una curva de adopción en forma de "S".

Este ejercicio no incluye análisis en Python (el enunciado solo pide implementar el modelo).

| Archivo                         | Descripción                                                    |
| ------------------------------- | -------------------------------------------------------------- |
| `difusion.nlogox`               | Modelo de NetLogo                                              |
| `captura_netlogo5_difusion.png` | Captura de la simulación en NetLogo                            |
| `captura_resultados5.png`       | Captura de los resultados de la simulación (curva de adopción) |

**Simulación en NetLogo**

![Simulación de difusión en NetLogo](Ejercicio5-DIFUSION/captura_netlogo5_difusion.png)

**Resultados**

![Resultados de la difusión de innovación](Ejercicio5-DIFUSION/captura_resultados5.png)

---

## 6. Tragedia de los comunes: pesca sostenible (ODD)

50 pescadores codiciosos se mueven al patch vecino con más biomasa y extraen `cantidad-pesca`; el mar se regenera con crecimiento logístico (`tasa-regeneracion`, `capacidad-carga`). Se comparan escenarios de pesca moderada y de sobrepesca.

Este ejercicio no incluye análisis en Python. El análisis y la discusión de los escenarios están en el informe [`Informe Pesca.pdf`](Ejercicio6-PESCA/Informe%20Pesca.pdf).

| Archivo                                                    | Descripción                                                         |
| ---------------------------------------------------------- | ------------------------------------------------------------------- |
| `pesca.nlogox`                                             | Modelo de NetLogo                                                   |
| `Informe Pesca.pdf`                                        | Informe con el análisis de los escenarios                           |
| `captura_resultados6_1.png` a `captura_resulltados6_4.png` | Capturas de los resultados de la simulación en distintos escenarios |

**Resultados de la simulación**

| ![Resultados de la pesca, captura 1](Ejercicio6-PESCA/captura_resultados6_1.png) | ![Resultados de la pesca, captura 2](Ejercicio6-PESCA/captura_resultados6_2.png) |
| -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |

| ![Resultados de la pesca, captura 3](Ejercicio6-PESCA/captura_resultados6_3.png) | ![Resultados de la pesca, captura 4](Ejercicio6-PESCA/captura_resulltados6_4.png) |
| -------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- |

---

## 7. Flocking (Boids)

100 agentes con reglas de separación, alineación y cohesión en un mundo de 51 × 51 con _wrapping_. Se mide la polarización (alineación global entre 0 y 1) y el número promedio de vecinos.

**Experimento:** `peso_separacion` = 1.5, `peso_cohesion` = 1.0, `peso_alineacion` ∈ {0.0, 0.3, 0.6, 1.0, 1.5, 2.5}, 30 réplicas por nivel, 500 ticks.

| Archivo                     | Descripción                                        |
| --------------------------- | -------------------------------------------------- |
| `boids.nlogox`              | Modelo de NetLogo                                  |
| `boids_analisis.py`         | Código en Python del análisis                      |
| `boids_resultados.csv`      | Datos del experimento de BehaviorSpace             |
| `captura_netlogo7.png`      | Captura de la simulación en NetLogo                |
| `grafica1_polarizacion.png` | Gráfica 1: peso de alineación vs. polarización     |
| `grafica2_vecinos.png`      | Gráfica 2: peso de alineación vs. vecinos promedio |
| `analisis_resultados7.png`  | Captura de la salida del script de Python          |

**Simulación en NetLogo**

![Simulación de boids en NetLogo](Ejercicio7-BOIDS/captura_netlogo7.png)

**Gráficas del análisis**

| ![Alineación vs. polarización](Ejercicio7-BOIDS/grafica1_polarizacion.png) | ![Alineación vs. vecinos promedio](Ejercicio7-BOIDS/grafica2_vecinos.png) |
| -------------------------------------------------------------------------- | ------------------------------------------------------------------------- |

**Salida del script de Python**

![Salida del análisis del ejercicio 7](Ejercicio7-BOIDS/analisis_resultados7.png)

---

## Cómo reproducir los resultados

**Requisitos**

- [NetLogo 7](https://ccl.northwestern.edu/netlogo/) (los modelos están en formato `.nlogox`)
- Python 3.9 o superior con `pandas` y `matplotlib`:

```bash
pip install pandas matplotlib
```

**Pasos**

1. Abrir el modelo `.nlogox` del ejercicio en NetLogo.
2. Ejecutar `setup` y luego `go` para ver la simulación.
3. Para repetir el experimento: _Tools > BehaviorSpace_, configurar los parámetros indicados en cada ejercicio y exportar en formato **Table** (`.csv`).
4. Ejecutar el análisis **desde la carpeta del ejercicio**, porque los scripts leen el `.csv` por ruta relativa:

```bash
cd Ejercicio1-SCHELLING
python schelling_analisis.py
```

Cada script calcula media y desviación estándar por nivel del parámetro, guarda las gráficas en `.png` e imprime en consola las respuestas numéricas a las preguntas del enunciado.

## Notas

- Los experimentos son estocásticos, por lo que los valores exactos pueden variar levemente entre ejecuciones.
- Los archivos `.csv` de BehaviorSpace tienen 6 líneas de cabecera; los scripts las omiten con `skiprows=6`.
