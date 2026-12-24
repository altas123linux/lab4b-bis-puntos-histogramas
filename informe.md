# Informe — Puntos e histogramas: el piloto Express (Práctica 4b-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 23/12/2026

## Resumen ejecutivo

Las ventas diarias del piloto no forman un solo grupo: los días laborables se concentran alrededor de 1573,5 USD y los de fin de semana alrededor de 2470,5 USD, es decir, 897 USD más. La media general (1868 USD) cae entre los dos grupos y no describe bien a ninguno. Cuatro días se salen del patrón: El Batán el 15/11 (320 USD), Samborondón el 01/11 (3377 USD) y el 21/11 (3781 USD), y Cumbayá el 06/11 (2534 USD). Antes de escalar, gerencia debería planificar con la mediana de cada tipo de día y averiguar qué pasó en esas fechas.

## 1. Datos y verificación

| Verificación | Resultado |
|---|---|
| Registros totales | 120 |
| Tiendas | 4 |
| Días por tienda | 30 |
| Días laborables | 80 |
| Días de fin de semana | 40 |
| Valores faltantes | 0 |

Los totales cierran: 4 × 30 = 120 y 80 + 40 = 120. Cada tienda tiene los mismos 30 días (20 laborables y 10 de fin de semana), así que sus resúmenes se comparan directamente: ninguna parece vender más por tener más sábados o domingos.

## 2. Tabla resumen

### Por tienda

| Tienda | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Samborondón | 30 | 2115,33 | 1858,0 | 547,47 | 1566 | 3781 |
| Cumbayá | 30 | 1999,33 | 1780,0 | 456,50 | 1445 | 2738 |
| El Inca | 30 | 1788,97 | 1589,5 | 440,37 | 1274 | 2558 |
| El Batán | 30 | 1569,70 | 1482,0 | 503,36 | 320 | 2472 |

### Por tipo de día

| Tipo de día | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Laborable | 80 | 1583,09 | 1573,5 | 242,69 | 1025 | 2534 |
| Fin de semana | 40 | 2438,83 | 2470,5 | 473,28 | 320 | 3781 |
| **Todos** | 120 | 1868,33 | 1731,5 | 525,93 | 320 | 3781 |

Samborondón tiene la mediana más alta (1858 USD). La mediana de fin de semana supera a la de laborable en 897 USD (57 %). La mediana es más estable frente a los atípicos: si se quitan los dos días más altos de Samborondón, su media baja 105 USD y su mediana solo 28,5 USD.

## 3. Gráfico de puntos

![Figura 1. Ventas diarias por tienda](figuras/puntos_ventas_tienda.png)

Cada tienda muestra dos nubes: una densa de ventas bajas y otra casi toda entre 2000 y 2700 USD. Una barra de promedios (de 1570 a 2115 USD) las escondería, junto con los días de 320, 3377 y 3781 USD.

![Figura 2. Ventas diarias por tienda y tipo de día](figuras/puntos_ventas_tipo_dia.png)

La banda laborable va de 1025 a 1965 USD y la de fin de semana de 1906 a 2738 USD, sin contar los puntos aislados: 320, 3377 y 3781 USD en fin de semana y 2534 USD en un laborable de Cumbayá.

**Reglas que debes aplicar:** un punto por observación · jitter reproducible · transparencia · tiendas ordenadas por mediana · título que diga qué se muestra · ejes con unidades.

## 4. Histogramas y elección de intervalos

![Figura 3. Histograma de 10 intervalos](figuras/hist_bins10.png)

La mayoría de los días está entre 1012 y 2743 USD, pero no se distingue bien dónde termina un grupo y empieza el otro.

![Figura 4. Histograma de 20 intervalos, con media y mediana](figuras/hist_bins20.png)

La media (1868 USD) supera en 137 USD a la mediana (1732 USD): los fines de semana la arrastran. No representa a los dos grupos: solo 16 de 120 días están a 100 USD o menos de ella.

![Figura 5. Histograma de 40 intervalos](figuras/hist_bins40.png)

Con 40 intervalos el pico se parte en barras de 15, 13 y 13 días y surge un hueco de 1 día junto a ellas: es efecto del ancho (87 USD), no del negocio.

| Bins | Lectura | Problema |
|---:|---|---|
| 10 | Forma gruesa: picos de 42 y 25 días. | Barras de 346 USD; valle poco marcado (23, 11, 25). |
| 20 | Picos de 26 y 15 días, con un valle de 4 días. | Los extremos se ven como barras de un solo día. |
| 40 | Más detalle y extremos bien aislados. | Ruido: conteos de 9, 1 y 15; 17 intervalos vacíos. |

**Bins elegidos:** 20 · **Justificación con conteos:** los conteos centrales (4, 12, 16, 26, 13, 10, 4, 7, 15, 10) suben, bajan a un valle y vuelven a subir. Con 10 intervalos ese valle se diluye y con 40 aparecen saltos que no reflejan un patrón.

La media es 1868,33 USD y la mediana 1731,5 USD. Se separan porque el grupo de fin de semana, más pequeño y de ventas más altas, desplaza la media hacia la derecha y casi no mueve la mediana.

## 5. Histograma por tipo de día

![Figura 6. Histograma por tipo de día](figuras/hist_por_tipo_dia.png)

Cada grupo tiene un solo pico: el laborable entre 1531 y 1704 USD (26 días) y el de fin de semana entre 2397 y 2570 USD (14 días). La forma bimodal general resulta de mezclarlos. Un histograma puede mezclar dos grupos: sepáralos antes de interpretar.

## 6. Días atípicos

| Fecha | Día | Tienda | Tipo de día | Ventas (USD) | Explicación plausible |
|---|---|---|---|---:|---|
| 15/11/2026 | Domingo | El Batán | Fin de semana | 320 | Mínimo. Cierre parcial o registro incompleto: 8 clientes frente a 60,5 habituales. |
| 21/11/2026 | Sábado | Samborondón | Fin de semana | 3781 | Máximo. Promoción o aniversario en fin de semana largo; 103 clientes. |
| 06/11/2026 | Viernes | Cumbayá | Laborable | 2534 | Laborable más alto. Promoción o evento local: 62 clientes frente a 43 habituales. |
| 01/11/2026 | Domingo | Samborondón | Fin de semana | 3377 | Feriado de Difuntos; 94 clientes. |

Las causas son hipótesis que cada tienda debe confirmar; «habituales» es la mediana de clientes de esa tienda en ese tipo de día. Con la regla de 1,5 veces el rango intercuartílico, 2534 USD es normal en el total (límite: 3517 USD), pero atípico entre los laborables (límite: 2169,6 USD). En cambio, los 2738 USD de Cumbayá el sábado 14/11 son un valor alto, pero normal en su grupo (límite: 3051,9 USD).

## 7. Interpretación para gerencia

Las ventas diarias siguen dos patrones: unos 1573,5 USD en laborables y 2470,5 USD en fines de semana. Se salen de ellos los cuatro días de la tabla anterior. Antes de escalar, gerencia debería fijar metas, personal e inventario por tipo de día, no con la media de 1868 USD, y confirmar qué ocurrió en esas fechas. Conviene además ampliar el período: 30 días y cuatro tiendas son pocos para generalizar.

## Checklist antes de entregar

- [x] Las verificaciones cierran en 120, 30 por tienda y 80/40 por tipo.
- [x] La tabla resumen tiene n, media, mediana, desviación, mínimo y máximo.
- [x] Los puntos muestran **una observación por día**, no promedios.
- [x] El jitter es pequeño y no inventa categorías.
- [x] Los tres histogramas usan los mismos límites.
- [x] Los bins elegidos están justificados con los conteos.
- [x] El histograma por tipo de día usa los mismos bins y escala en ambos paneles.
- [x] Hay tres días atípicos con fecha y explicación plausible.
- [x] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [x] El código corre desde la raíz del repositorio y guarda los gráficos en `figuras/`.
