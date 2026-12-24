# practica_puntos_histogramas.R — Práctica guiada 4b-bis (R)
# Análisis completo por pasos. Ejecuta desde la raíz del repositorio:
#   Rscript scripts/practica_puntos_histogramas.R
#
# Requiere: ggplot2, dplyr.
#
# Reglas del buen gráfico que debes aplicar:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

library(ggplot2)
library(dplyr)

AZUL <- "#205080"
ORO <- "#8a6d1f"

guardar <- function(p, nombre, width = 7, height = 4.2) {
  ggsave(file.path("figuras", paste0(nombre, ".png")), p,
         width = width, height = height, dpi = 150, bg = "white")
}

# PASO 0: crea la carpeta figuras/ si no existe.
#         Pista: dir.create("figuras", showWarnings = FALSE)
dir.create("figuras", showWarnings = FALSE)

# ---------------------------------------------------------------------------
# PASO 1: carga data/ventas_express.csv en `ventas` e inspecciona la estructura
#         Pista: read.csv("data/ventas_express.csv"); str(ventas); head(ventas)
# ---------------------------------------------------------------------------
ventas <- read.csv("data/ventas_express.csv", encoding = "UTF-8")
str(ventas)
print(head(ventas))
print(colSums(is.na(ventas)))

# ---------------------------------------------------------------------------
# PASO 2: tablas resumen por tienda y por tipo_dia
#         Columnas: n, media, mediana, desv, minimo, maximo.
#         Verifica: 120 registros; 30 por tienda; 80 laborables + 40 de fin de semana.
#         Pista: group_by(...) |> summarise(n = n(), media = mean(ventas), ...)
# ---------------------------------------------------------------------------
resumir <- function(datos) {
  datos |>
    summarise(n = n(), media = mean(ventas), mediana = median(ventas),
              desv = sd(ventas), minimo = min(ventas), maximo = max(ventas))
}
resumen_tienda <- ventas |> group_by(tienda) |> resumir() |> arrange(desc(mediana))
resumen_tipo <- ventas |> group_by(tipo_dia) |> resumir()
print(as.data.frame(resumen_tienda))
print(as.data.frame(resumen_tipo))
print(resumir(ventas))

# Si alguna verificación no cierra, el script se detiene aquí.
stopifnot(
  nrow(ventas) == 120,
  nrow(resumen_tienda) == 4,
  all(resumen_tienda$n == 30),
  sum(ventas$tipo_dia == "Laborable") == 80,
  sum(ventas$tipo_dia == "Fin de semana") == 40,
  !anyNA(ventas)
)

# ---------------------------------------------------------------------------
# PASO 3: ordena las tiendas por mediana descendente y conviértelas en factor.
#         Pista: levels = resumen_tienda$tienda (después de arrange(desc(mediana)))
#         Convierte tipo_dia en factor con niveles c("Laborable", "Fin de semana").
# ---------------------------------------------------------------------------
ventas$tienda <- factor(ventas$tienda, levels = resumen_tienda$tienda)
ventas$tipo_dia <- factor(ventas$tipo_dia, levels = c("Laborable", "Fin de semana"))

# ---------------------------------------------------------------------------
# PASO 4: gráfico de puntos por tienda
#         - geom_jitter(width = 0.16, height = 0, alpha = 0.65, color = AZUL)
#         - mediana de cada tienda: stat_summary(fun = median, fun.min = median,
#           fun.max = median, geom = "errorbar", width = 0.5, color = ORO)
#         - labs(title, x = "Tienda", y = "Ventas diarias (USD)")
#         - coord_cartesian(ylim = c(0, 4000)) + theme_minimal()
#         - Guardar "puntos_ventas_tienda".
# ---------------------------------------------------------------------------
# El jitter se calcula una sola vez, con semilla fija, para que cada punto quede
# en la misma posición en los dos gráficos. Solo mueve el eje x, nunca las ventas.
set.seed(7)
ventas$x_jitter <- as.integer(ventas$tienda) + runif(nrow(ventas), -0.16, 0.16)

p_tienda <- ggplot(ventas, aes(x = tienda, y = ventas)) +
  scale_x_discrete(limits = levels(ventas$tienda)) +
  geom_point(aes(x = x_jitter), alpha = 0.65, color = AZUL) +
  stat_summary(fun = median, fun.min = median, fun.max = median,
               geom = "errorbar", width = 0.5, color = ORO, linewidth = 1) +
  labs(title = "Ventas diarias por tienda: un punto por día",
       subtitle = "Segmento dorado: mediana de la tienda",
       x = "Tienda", y = "Ventas diarias (USD)") +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()
guardar(p_tienda, "puntos_ventas_tienda")

# ---------------------------------------------------------------------------
# PASO 5: los mismos puntos, coloreados por tipo_dia
#         - aes(color = tipo_dia) + scale_color_manual(values = c("Laborable" = AZUL,
#           "Fin de semana" = ORO))
#         - Leyenda con labs(color = "Tipo de día").
#         - Guardar "puntos_ventas_tipo_dia".
# ---------------------------------------------------------------------------
colores <- c("Laborable" = AZUL, "Fin de semana" = ORO)

p_tipo <- ggplot(ventas, aes(x = tienda, y = ventas, color = tipo_dia)) +
  scale_x_discrete(limits = levels(ventas$tienda)) +
  geom_point(aes(x = x_jitter), alpha = 0.65) +
  scale_color_manual(values = colores) +
  labs(title = "Ventas diarias por tienda y tipo de día",
       x = "Tienda", y = "Ventas diarias (USD)", color = "Tipo de día") +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()
guardar(p_tipo, "puntos_ventas_tipo_dia")

# ---------------------------------------------------------------------------
# PASO 6: histogramas de 10 y 40 intervalos
#         - geom_histogram(bins = b, boundary = limites[1], fill = AZUL, color = "white")
#         - limites <- range(ventas$ventas) para que todos los gráficos sean comparables.
#         - coord_cartesian(xlim = c(0, 4000)).
#         - Guardar "hist_bins10" y "hist_bins40".
# ---------------------------------------------------------------------------
limites <- range(ventas$ventas)

# Cortes explícitos: b intervalos iguales entre el mínimo y el máximo. Con
# bins = b y boundary, ggplot2 puede correr los límites; con breaks los conteos
# coinciden con los de hist() y con los de Python.
cortes <- function(b) seq(limites[1], limites[2], length.out = b + 1)

for (b in c(10, 40)) {
  p_hist <- ggplot(ventas, aes(x = ventas)) +
    geom_histogram(breaks = cortes(b), closed = "left", fill = AZUL, color = "white") +
    labs(title = paste0("Distribución de las ventas diarias (", b, " intervalos)"),
         x = "Ventas diarias (USD)", y = "Días") +
    coord_cartesian(xlim = c(0, 4000)) +
    theme_minimal()
  guardar(p_hist, paste0("hist_bins", b))
}

# ---------------------------------------------------------------------------
# PASO 7: histograma elegido (20 intervalos) con media y mediana
#         - geom_vline(xintercept = media, color = ORO) y otra discontinua para la mediana.
#         - subtitle que explique qué línea es cuál.
#         - Guardar "hist_bins20".
# ---------------------------------------------------------------------------
media <- mean(ventas$ventas)
mediana <- median(ventas$ventas)

p_hist20 <- ggplot(ventas, aes(x = ventas)) +
  geom_histogram(breaks = cortes(20), closed = "left", fill = AZUL, color = "white") +
  geom_vline(xintercept = media, color = ORO, linewidth = 1) +
  geom_vline(xintercept = mediana, color = ORO, linewidth = 1, linetype = "dashed") +
  labs(title = "Distribución de las ventas diarias (20 intervalos)",
       subtitle = sprintf("Línea sólida: media (%.0f USD). Línea discontinua: mediana (%.0f USD)",
                          media, mediana),
       x = "Ventas diarias (USD)", y = "Días") +
  coord_cartesian(xlim = c(0, 4000)) +
  theme_minimal()
guardar(p_hist20, "hist_bins20")

# ---------------------------------------------------------------------------
# PASO 8: histograma por tipo de día (dos paneles)
#         - aes(x = ventas, fill = tipo_dia) + geom_histogram(bins = 20, ...)
#         - facet_wrap(~ tipo_dia, ncol = 2)
#         - geom_vline con la mediana de cada grupo (data = medianas por tipo).
#         - coord_cartesian(xlim = c(0, 4000), ylim = c(0, 30)).
#         - Guardar "hist_por_tipo_dia" (width = 9.2, height = 4).
# ---------------------------------------------------------------------------
medianas <- ventas |> group_by(tipo_dia) |> summarise(mediana = median(ventas))

p_grupos <- ggplot(ventas, aes(x = ventas, fill = tipo_dia)) +
  geom_histogram(breaks = cortes(20), closed = "left", color = "white", show.legend = FALSE) +
  geom_vline(data = medianas, aes(xintercept = mediana), linetype = "dashed", color = "#333333") +
  facet_wrap(~ tipo_dia, ncol = 2) +
  scale_fill_manual(values = colores) +
  labs(title = "Distribución de las ventas diarias por tipo de día",
       subtitle = "Línea discontinua: mediana del grupo",
       x = "Ventas diarias (USD)", y = "Días") +
  coord_cartesian(xlim = c(0, 4000), ylim = c(0, 30)) +
  theme_minimal()
guardar(p_grupos, "hist_por_tipo_dia", width = 9.2, height = 4)

# ---------------------------------------------------------------------------
# PASO 9: verificación final
#         - Imprime los conteos por bin para 10, 20 y 40 con hist(..., plot = FALSE).
#         - Imprime los 3 valores más bajos y los 3 más altos con su fecha.
#         - Confirma que hay 6 gráficos en figuras/.
# ---------------------------------------------------------------------------
for (b in c(10, 20, 40)) {
  h <- hist(ventas$ventas, breaks = cortes(b), right = FALSE,
            include.lowest = TRUE, plot = FALSE)
  cat("\n", b, " intervalos: ", paste(h$counts, collapse = " "), "\n", sep = "")
  stopifnot(sum(h$counts) == 120)
}

columnas <- c("fecha", "dia_semana", "tienda", "tipo_dia", "ventas")
cat("\nTres valores más bajos:\n")
print(ventas |> arrange(ventas) |> head(3) |> select(all_of(columnas)))
cat("\nTres valores más altos:\n")
print(ventas |> arrange(desc(ventas)) |> head(3) |> select(all_of(columnas)))
cat("\nLaborable más alto:\n")
print(ventas |> filter(tipo_dia == "Laborable") |> arrange(desc(ventas)) |>
        head(1) |> select(all_of(columnas)))

esperadas <- paste0(c("puntos_ventas_tienda", "puntos_ventas_tipo_dia", "hist_bins10",
                      "hist_bins20", "hist_bins40", "hist_por_tipo_dia"), ".png")
stopifnot(all(file.exists(file.path("figuras", esperadas))))
cat("\nGráficos guardados:", length(esperadas), "\n")

cat("Listo: revisa los gráficos en figuras/\n")
