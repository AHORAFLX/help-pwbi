---

## Visual: Selector de mes (eje mensual)
- **Tipo:** *selector / eje temporal*
- **Qué muestra:** Lista de meses del calendario para seleccionar el periodo por mes.
- **Funcionalidad:** Permite filtrar todas las visualizaciones por mes seleccionado. Sirve como eje temporal en gráficos que muestran series mensuales.

---

## Visual: Selector de año
- **Tipo:** *selector / slicer*
- **Qué muestra:** Años disponibles en el calendario.
- **Funcionalidad:** Filtra el informe por año. Es la referencia temporal para KPIs y comparativas anuales.

---

## Visual: Selector YTD (Año hasta la fecha)
- **Tipo:** *selector / botón de contexto temporal*
- **Qué muestra:** Indicador para activar o desactivar la vista *Year-To-Date* (acumulado hasta la fecha del año).
- **Funcionalidad:** Cambia el contexto temporal de medidas para mostrar valores acumulados desde inicio de año hasta la fecha seleccionada.

---

## Visual: Selector de representante
- **Tipo:** *selector / slicer*
- **Qué muestra:** Lista de comerciales / representantes.
- **Funcionalidad:** Filtra todo el informe por el representante seleccionado. Es la principal dimensión para análisis por fuerza de ventas.

---

## Visual: Tabla/listado de representantes
- **Tipo:** *tabla / lista*
- **Qué muestra:** Relación de representantes disponibles (sin filtro aplicado).
- **Funcionalidad:** Permite la selección directa de uno o varios representantes como filtro para el resto de visualizaciones.

---

## Visual: Selector de planta
- **Tipo:** *selector / slicer*
- **Qué muestra:** Plantas de producción o centros logísticos.
- **Funcionalidad:** Filtra los datos por centro (planta) para analizar la actividad comercial segmentada por origen de suministro.

---

## Visual: Selector de provincia
- **Tipo:** *selector / slicer geográfico*
- **Qué muestra:** Provincias donde existen clientes o ventas.
- **Funcionalidad:** Permite segmentar el análisis por área geográfica y combinarlo con el representante para ver cobertura territorial.

---

## Visual: Selector de empresa
- **Tipo:** *selector / slicer*
- **Qué muestra:** Empresas asociadas al modelo (entidades o unidades de negocio).
- **Funcionalidad:** Filtra el informe por empresa para análisis multiempresa.

---

## Visual: Selector de cliente
- **Tipo:** *selector / slicer*
- **Qué muestra:** Clientes individuales.
- **Funcionalidad:** Permite filtrar el informe para analizar métricas a nivel de cliente concreto.

---

## Visual: Selector de tipo de factura
- **Tipo:** *selector / slicer*
- **Qué muestra:** Categorías de factura (por ejemplo: factura normal, abono, proforma).
- **Funcionalidad:** Filtra ventas según el tipo de documento, útil para separar facturación efectiva de otros documentos.

---

## Visual: Importe facturado (KPI principal)
- **Tipo:** *KPI*
- **Qué muestra:** Importe total facturado en el contexto de filtros activos (periodo, representante, etc.).
- **Funcionalidad:** Indicador principal para evaluar volumen económico. Sirve como referencia en comparativas temporales y de representante.

---

## Visual: Facturación año actual por representante
- **Tipo:** *gráfico de barras agrupadas*
- **Qué muestra:** Facturación acumulada del año actual desglosada por representante.
- **Funcionalidad:** Permite comparar el rendimiento de los comerciales en términos de facturación durante el año en curso. Al seleccionar una barra se filtran las demás visualizaciones por ese representante.
- **Interacción:** Visual afectado por 1 filtro (contexto del informe).

---

## Visual: Evolución mensual de facturación por representante
- **Tipo:** *gráfico de líneas con series por representante*
- **Qué muestra:** Serie temporal mensual de la facturación del año actual desglosada por representante.
- **Funcionalidad:** Muestra tendencias mensuales y estacionalidad por representante. Facilita detectar picos y caídas a lo largo del año.

---

## Visual: Cantidad vendida (unidades) año actual por representante
- **Tipo:** *gráfico de barras*
- **Qué muestra:** Cantidad total de unidades vendidas en el año actual por representante.
- **Funcionalidad:** Complementa la facturación mostrando volumen físico vendido por comercial. Ayuda a identificar diferencias entre volumen y valor.

---

## Visual: Evolución mensual de cantidad vendida por representante
- **Tipo:** *gráfico de líneas*
- **Qué muestra:** Serie mensual de unidades vendidas en el año actual, desglosada por representante.
- **Funcionalidad:** Permite analizar la evolución de volumen por mes y evaluar el impacto de campañas o acciones comerciales.

---

## Visual: Número de pedidos facturados por representante
- **Tipo:** *gráfico de barras / tabla*
- **Qué muestra:** Conteo de pedidos facturados por cada representante.
- **Funcionalidad:** Indica la actividad operativa de cada representante en términos de pedidos. Útil para medir productividad y carga de trabajo.
- **Interacción:** Visual afectado por 1 filtro (contexto del informe).

---

## Visual: Evolución mensual del número de pedidos por representante
- **Tipo:** *gráfico de líneas*
- **Qué muestra:** Serie mensual con el número de pedidos facturados por representante.
- **Funcionalidad:** Permite detectar variaciones en la frecuencia de pedidos y relacionarlas con acciones comerciales o estacionalidad.

---

## Visual: Clientes activos por representante (actual)
- **Tipo:** *gráfico de barras / KPI compuesto*
- **Qué muestra:** Número de clientes activos asignados a cada representante en el periodo actual.
- **Funcionalidad:** Mide la base de clientes habitual por comercial. Se usa para evaluar cobertura y crecimiento de cartera.
- **Interacción:** Visual afectado por 1 filtro (contexto del informe).

---

## Visual: Clientes activos por mes y representante
- **Tipo:** *gráfico de líneas o área*
- **Qué muestra:** Evolución mensual del número de clientes activos por representante en el año en curso.
- **Funcionalidad:** Permite ver la dinámica de activación/retención de clientes por representante a lo largo del tiempo.

---

## Visual: Crecimiento de clientes por representante
- **Tipo:** *gráfico de barras o KPI con variación*
- **Qué muestra:** Variación (absoluta o porcentual) del número de clientes por representante respecto al periodo anterior.
- **Funcionalidad:** Identifica qué comerciales han aumentado o reducido su cartera de clientes.

---

## Visual: Crecimiento de unidades por representante
- **Tipo:** *gráfico de barras o KPI con indicador de tendencia*
- **Qué muestra:** Cambio en las unidades vendidas por representante respecto al periodo anterior.
- **Funcionalidad:** Usado para evaluar ascensos/descensos en volumen por comercial y detectar drivers de negocio.

---

## Visual: Crecimiento de pedidos por representante
- **Tipo:** *gráfico de barras / KPI*
- **Qué muestra:** Variación en el número de pedidos por representante respecto al periodo comparado.
- **Funcionalidad:** Indica evolución operativa por representante y evidencia cambios en frecuencia de compra.

---

## Visual: Crecimiento general por representante
- **Tipo:** *gráfico combinado / KPI global*
- **Qué muestra:** Indicador consolidado de crecimiento de la actividad del representante (puede combinar facturación, pedidos o clientes).
- **Funcionalidad:** Permite una visión resumida del desempeño relativo de cada representante en términos de crecimiento.

---

## Visual: Media de clientes por representante (actual)
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Promedio de clientes activos por representante en el periodo actual.
- **Funcionalidad:** Indicador de densidad de cartera por comercial para comparar cobertura entre la fuerza de ventas.

---

## Visual: Media de clientes por representante (periodo anterior)
- **Tipo:** *KPI / tarjeta comparativa*
- **Qué muestra:** Promedio de clientes por representante en el periodo anterior.
- **Funcionalidad:** Permite comparar la media actual con la pasada para evaluar la evolución de la base de clientes.

---

## Visual: Media de pedidos por representante (actual)
- **Tipo:** *KPI*
- **Qué muestra:** Promedio de pedidos por representante en el periodo actual.
- **Funcionalidad:** Indicador de actividad comercial promedio por representante.

---

## Visual: Media de pedidos por representante (año pasado)
- **Tipo:** *KPI*
- **Qué muestra:** Promedio de pedidos por representante durante el año anterior.
- **Funcionalidad:** Sirve para comparativa interanual y análisis de tendencias en frecuencia de pedido.

---

## Visual: Media de cantidad por representante (actual)
- **Tipo:** *KPI*
- **Qué muestra:** Media de unidades vendidas por representante en el periodo actual.
- **Funcionalidad:** Complementa la media de facturación para entender si variaciones en ingresos se deben a precio o volumen.

---

## Visual: Media de cantidad por representante (año anterior)
- **Tipo:** *KPI comparativa*
- **Qué muestra:** Media de unidades por representante en el año anterior.
- **Funcionalidad:** Punto de referencia histórico para evaluar la evolución en volumen por comercial.

---

## Visual: Media de facturación por representante (actual)
- **Tipo:** *KPI*
- **Qué muestra:** Media de facturación por representante en el periodo actual.
- **Funcionalidad:** Permite comparar la contribución económica promedio de cada representante.

---

## Visual: Media de facturación por representante (año anterior)
- **Tipo:** *KPI comparativa*
- **Qué muestra:** Media de facturación por representante en el año anterior.
- **Funcionalidad:** Facilita comparaciones interanuales para evaluar si el ticket medio por representante ha crecido o disminuido.

---

## Visual: Distribución por tipo de factura
- **Tipo:** *gráfico de sectores o barras apiladas*
- **Qué muestra:** Porcentaje o importe de ventas por cada tipo de factura.
- **Funcionalidad:** Permite ver la composición de las facturas emitidas (por ejemplo: normales vs abonos) y su impacto en la facturación total.

---