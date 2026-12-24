# practica_puntos_histogramas.py — Práctica guiada 4b-bis (Python)
# Análisis completo por pasos. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_puntos_histogramas.py
#
# Requiere: pandas, numpy, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # ------------------------------------------------------------------
    # PASO 1: carga data/ventas_express.csv en `ventas`
    #         Imprime shape, dtypes y las primeras filas.
    #         Pista: pd.read_csv("data/ventas_express.csv")
    # ------------------------------------------------------------------
    ventas = pd.read_csv("data/ventas_express.csv")
    print("Dimensiones:", ventas.shape)
    print(ventas.dtypes)
    print(ventas.head())
    print("Valores faltantes por columna:")
    print(ventas.isna().sum())

    # ------------------------------------------------------------------
    # PASO 2: tablas resumen por tienda y por tipo_dia
    #         Columnas: count, mean, median, std, min, max.
    #         Verifica: 120 registros; 30 por tienda; 80 laborables + 40 de fin de semana.
    #         Pista: ventas.groupby("tienda")["ventas"].agg([...])
    # ------------------------------------------------------------------
    medidas = ["count", "mean", "median", "std", "min", "max"]
    resumen_tienda = (
        ventas.groupby("tienda")["ventas"].agg(medidas)
        .sort_values("median", ascending=False)
    )
    resumen_tipo = ventas.groupby("tipo_dia")["ventas"].agg(medidas)
    resumen_total = ventas["ventas"].agg(medidas)
    print("\nResumen por tienda (USD):\n", resumen_tienda.round(2))
    print("\nResumen por tipo de día (USD):\n", resumen_tipo.round(2))
    print("\nResumen de todos los días (USD):\n", resumen_total.round(2))

    # Si alguna verificación no cierra, el script se detiene aquí.
    assert len(ventas) == 120
    assert ventas["tienda"].nunique() == 4
    assert (ventas.groupby("tienda")["fecha"].nunique() == 30).all()
    assert (ventas["tipo_dia"] == "Laborable").sum() == 80
    assert (ventas["tipo_dia"] == "Fin de semana").sum() == 40
    assert ventas.isna().sum().sum() == 0
    print("\nVerificación correcta: 120 registros, 30 por tienda, 80/40, sin faltantes")

    # ------------------------------------------------------------------
    # PASO 3: gráfico de puntos por tienda
    #         - Ordena las tiendas por mediana descendente.
    #         - Un punto por observación: ax.scatter(x + jitter, ventas)
    #         - Jitter reproducible: rng = np.random.default_rng(7)
    #           jitter = rng.uniform(-0.16, 0.16, size=len(ventas))
    #         - Marca la mediana de cada tienda con un segmento dorado (ax.hlines).
    #         - Título, xlabel "Tienda", ylabel "Ventas diarias (USD)", ylim (0, 4000).
    #         - Leyenda con la mediana; guardar "puntos_ventas_tienda".
    # ------------------------------------------------------------------
    orden = resumen_tienda.index.tolist()
    posicion = {tienda: i for i, tienda in enumerate(orden)}
    x = ventas["tienda"].map(posicion).to_numpy()
    rng = np.random.default_rng(7)  # semilla fija: el jitter siempre sale igual
    jitter = rng.uniform(-0.16, 0.16, size=len(ventas))

    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.scatter(x + jitter, ventas["ventas"], color=AZUL, alpha=0.65, s=28, linewidths=0)
    for tienda, i in posicion.items():
        mediana = resumen_tienda.loc[tienda, "median"]
        ax.hlines(mediana, i - 0.28, i + 0.28, color=ORO, linewidth=2.5,
                  label="Mediana de la tienda" if i == 0 else None)
        ax.text(i + 0.31, mediana, f"{mediana:.0f}", color=ORO, va="center", fontsize=9)
    ax.set_xticks(range(len(orden)), orden)
    ax.set_xlim(-0.5, len(orden) - 0.3)
    ax.set_ylim(0, 4000)
    ax.set_title("Ventas diarias por tienda: un punto por día")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    ax.legend(frameon=False, loc="upper right")
    ax.spines[["top", "right"]].set_visible(False)
    guardar(fig, "puntos_ventas_tienda")

    # ------------------------------------------------------------------
    # PASO 4: los mismos puntos, coloreados por tipo_dia
    #         - Un color por tipo de día (AZUL laborable, ORO fin de semana).
    #         - Leyenda con el título "Tipo de día"; mismo orden de tiendas y mismo jitter.
    #         - Guardar "puntos_ventas_tipo_dia".
    # ------------------------------------------------------------------
    colores = {"Laborable": AZUL, "Fin de semana": ORO}
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.scatter(x + jitter, ventas["ventas"], c=ventas["tipo_dia"].map(colores),
               alpha=0.65, s=28, linewidths=0)
    marcas = [
        Line2D([], [], marker="o", linestyle="", color=color, alpha=0.8, label=tipo)
        for tipo, color in colores.items()
    ]
    ax.set_xticks(range(len(orden)), orden)
    ax.set_xlim(-0.5, len(orden) - 0.3)
    ax.set_ylim(0, 4000)
    ax.set_title("Ventas diarias por tienda y tipo de día")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    ax.legend(handles=marcas, title="Tipo de día", frameon=False, loc="upper right")
    ax.spines[["top", "right"]].set_visible(False)
    guardar(fig, "puntos_ventas_tipo_dia")

    # ------------------------------------------------------------------
    # PASO 5: histogramas de 10 y 40 intervalos
    #         - Mismos límites en los dos: range=(ventas.min(), ventas.max()).
    #         - Título, xlabel "Ventas diarias (USD)", ylabel "Días", xlim (0, 4000).
    #         - Guardar "hist_bins10" y "hist_bins40".
    # ------------------------------------------------------------------
    limites = (ventas["ventas"].min(), ventas["ventas"].max())
    for b in (10, 40):
        fig, ax = plt.subplots(figsize=(7, 4.2))
        ax.hist(ventas["ventas"], bins=b, range=limites, color=AZUL, edgecolor="white")
        ax.set_xlim(0, 4000)
        ax.set_title(f"Distribución de las ventas diarias ({b} intervalos)")
        ax.set_xlabel("Ventas diarias (USD)")
        ax.set_ylabel("Días")
        ax.spines[["top", "right"]].set_visible(False)
        guardar(fig, f"hist_bins{b}")

    # ------------------------------------------------------------------
    # PASO 6: histograma elegido (20 intervalos) con media y mediana
    #         - ax.axvline para la media (línea sólida) y la mediana (discontinua).
    #         - Leyenda con los valores redondeados.
    #         - Guardar "hist_bins20".
    # ------------------------------------------------------------------
    media, mediana = ventas["ventas"].mean(), ventas["ventas"].median()
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.hist(ventas["ventas"], bins=20, range=limites, color=AZUL, edgecolor="white")
    ax.axvline(media, color=ORO, linewidth=2, label=f"Media: {media:.0f} USD")
    ax.axvline(mediana, color=ORO, linewidth=2, linestyle="--",
               label=f"Mediana: {mediana:.0f} USD")
    ax.set_xlim(0, 4000)
    ax.set_title("Distribución de las ventas diarias (20 intervalos)")
    ax.set_xlabel("Ventas diarias (USD)")
    ax.set_ylabel("Días")
    ax.legend(frameon=False, loc="upper right")
    ax.spines[["top", "right"]].set_visible(False)
    guardar(fig, "hist_bins20")

    # ------------------------------------------------------------------
    # PASO 7: histograma por tipo de día (dos paneles)
    #         - fig, axes = plt.subplots(1, 2, sharex=True, sharey=True)
    #         - Mismos bins (20) y el mismo range en los dos paneles.
    #         - Una línea vertical con la mediana de cada grupo.
    #         - Guardar "hist_por_tipo_dia".
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 4), sharex=True, sharey=True)
    for ax, (tipo, color) in zip(axes, colores.items()):
        grupo = ventas.loc[ventas["tipo_dia"] == tipo, "ventas"]
        ax.hist(grupo, bins=20, range=limites, color=color, edgecolor="white")
        ax.axvline(grupo.median(), color="#333333", linestyle="--", linewidth=1.8,
                   label=f"Mediana: {grupo.median():.1f} USD".replace(".", ","))
        ax.set_title(f"{tipo} (n = {len(grupo)})")
        ax.set_xlabel("Ventas diarias (USD)")
        ax.set_xlim(0, 4000)
        ax.set_ylim(0, 30)
        # La leyenda va del lado libre para no tapar la línea de la mediana.
        ax.legend(frameon=False, loc="upper right" if tipo == "Laborable" else "upper left")
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("Días")
    fig.suptitle("Distribución de las ventas diarias por tipo de día")
    guardar(fig, "hist_por_tipo_dia")

    # ------------------------------------------------------------------
    # PASO 8: verificación final
    #         - Imprime los conteos por bin para 10, 20 y 40
    #           (np.histogram con el mismo range).
    #         - Imprime los 3 valores más bajos y los 3 más altos con su fecha.
    #         - Confirma que hay 6 gráficos en figuras/.
    # ------------------------------------------------------------------
    for b in (10, 20, 40):
        conteos, _ = np.histogram(ventas["ventas"], bins=b, range=limites)
        ancho = (limites[1] - limites[0]) / b
        print(f"\n{b} intervalos (ancho {ancho:.1f} USD): {conteos.tolist()}")
        assert conteos.sum() == 120

    columnas = ["fecha", "dia_semana", "tienda", "tipo_dia", "ventas"]
    print("\nTres valores más bajos:\n", ventas.nsmallest(3, "ventas")[columnas])
    print("\nTres valores más altos:\n", ventas.nlargest(3, "ventas")[columnas])
    laborables = ventas[ventas["tipo_dia"] == "Laborable"]
    print("\nLaborable más alto:\n", laborables.nlargest(1, "ventas")[columnas])

    esperadas = ["puntos_ventas_tienda", "puntos_ventas_tipo_dia", "hist_bins10",
                 "hist_bins20", "hist_bins40", "hist_por_tipo_dia"]
    assert all((SALIDA / f"{nombre}.png").exists() for nombre in esperadas)
    print(f"\nGráficos guardados: {len(esperadas)}")

    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
