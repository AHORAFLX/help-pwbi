## Página: V.REPRESENTANTES

## Visual: Selector de mes (eje mensual)
- **Tipo:** selector (slicer) / eje temporal
- **Qué muestra:** Lista de los meses del año para limitar el análisis temporal.
- **Funcionalidad:** Permite segmentar todas las visualizaciones del informe por mes. Se usa como eje en gráficos de tendencia y como filtro para comparar periodos mensuales.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el modelo para filtrar el período analizado.
- **Funcionalidad:** Cambia el contexto temporal del informe (año completo). Se utiliza para comparar ejercicios y activar medidas año a año o año hasta la fecha.

---

## Visual: Toggle Year-To-Date (YTD)
- **Tipo:** selector (slicer) / conmutador
- **Qué muestra:** Activación del cálculo acumulado del año hasta la fecha.
- **Funcionalidad:** Al activar YTD, las medidas se calculan acumuladas desde el inicio del año hasta el mes seleccionado. Al desactivarlo, las medidas muestran valores del periodo seleccionado sin acumulado.

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales.
- **Funcionalidad:** Filtra el resto del panel por el representante seleccionado. Sirve para analizar rendimiento individual y comparar con promedios del resto del equipo.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Provincias geográficas de los clientes.
- **Funcionalidad:** Permite segmentar la analítica por territorio para entender distribución geográfica de ventas y actividad comercial.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Plantas o centros de venta/distribución.
- **Funcionalidad:** Filtra ventas y actividades por planta, útil para análisis operativos y para comparar rendimiento entre centros.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o unidades comerciales.
- **Funcionalidad:** Permite aislar datos por empresa para informes multi-empresa o segmentación corporativa.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes.
- **Funcionalidad:** Filtra el panel para analizar la actividad de clientes concretos, revisar pedidos facturados y clientes activos por representante.

---

## Visual: Facturación total (tarjeta)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total facturado en el periodo seleccionado.
- **Funcionalidad:** Mide el volumen de negocio en el contexto temporal y filtros aplicados. Funciona como referencia principal para el análisis de rendimiento comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe facturado en el periodo de análisis.
- **Lógica:**
  1. Agrega el importe de las facturas filtradas por periodo, representantes y demás slicers.
  2. Si YTD está activado, acumula desde el inicio del año hasta la fecha seleccionada.
  3. Se usa como base para comparaciones de crecimiento y medias por representante.

---

## Visual: Facturación año actual por representante (gráfico por mes)
- **Tipo:** gráfico (línea/columnas por meses)
- **Qué muestra:** Importe facturado en el año actual desglosado por representante y por mes.
- **Funcionalidad:** Permite ver la evolución mensual de la facturación por representante y detectar tendencias, estacionalidad o picos por comercial.

---

## Visual: Facturación año actual por representante (tabla/barra)
- **Tipo:** gráfico (barra) / tabla
- **Qué muestra:** Facturación acumulada en el año actual por representante.
- **Funcionalidad:** Comparación directa entre representantes para identificar top performers y representantes con menor actividad.

---

## Visual: Cantidad (unidades) año actual por representante (gráfico por mes)
- **Tipo:** gráfico (línea/columnas por meses)
- **Qué muestra:** Cantidad de unidades vendidas en el año actual por representante desglosadas por mes.
- **Funcionalidad:** Analizar el volumen físico de ventas por representante y su evolución mensual, independiente del importe facturado.

---

## Visual: Cantidad (unidades) año actual por representante (tabla/barra)
- **Tipo:** gráfico (barra) / tabla
- **Qué muestra:** Volumen total de unidades vendidas en el año actual por representante.
- **Funcionalidad:** Identificar representantes con mayor o menor volumen de producto entregado y relacionarlo con la facturación.

---

## Visual: Número de pedidos facturados por representante (tabla/barra)
- **Tipo:** gráfico (barra) / tabla
- **Qué muestra:** Número de pedidos facturados por cada representante en el periodo seleccionado.
- **Funcionalidad:** Evaluar la actividad comercial en términos de pedidos, detectar representantes con alto número de pedidos vs. promedio de importe por pedido.

---

## Visual: Nº pedidos facturados por mes y representante (serie temporal)
- **Tipo:** gráfico (línea/columnas por meses)
- **Qué muestra:** Evolución mensual del número de pedidos facturados por representante.
- **Funcionalidad:** Identificar variaciones en la frecuencia de pedidos por representante a lo largo del año.

---

## Visual: Clientes activos por representante (total)
- **Tipo:** gráfico (barra) / KPI agregado
- **Qué muestra:** Número de clientes que han registrado actividad (pedidos facturados) en el periodo, por representante.
- **Funcionalidad:** Medir la cartera activa de cada representante y detectar pérdida o crecimiento de clientes activos.

---

## Visual: Clientes activos por representante (serie por mes)
- **Tipo:** gráfico (línea/columnas por meses)
- **Qué muestra:** Evolución mensual del número de clientes activos por representante.
- **Funcionalidad:** Analizar la dinámica de activación o abandono de clientes a lo largo del tiempo.

---

## Visual: Promedio de clientes por representante (actual)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Promedio de clientes activos por representante en el periodo actual.
- **Funcionalidad:** Indicador de cobertura comercial media por representante para comparar con periodos anteriores o targets.

### Cálculo o lógica de la medida
- **Qué expresa:** Media de clientes activos atribuibles por representante en el periodo.
- **Lógica:**
  1. Cuenta clientes activos por cada representante.
  2. Calcula la media aritmética entre representantes filtrados.
  3. Si se pide año anterior, el cálculo aplica el mismo procedimiento sobre el periodo del año anterior.

---

## Visual: Promedio de clientes por representante (periodo pasado)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Promedio de clientes por representante en el periodo comparativo (por ejemplo, año anterior).
- **Funcionalidad:** Permite comparar la cobertura de clientes contra el periodo actual para medir retención o crecimiento.

---

## Visual: Promedio de pedidos por representante (actual)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Promedio de pedidos facturados por representante en el periodo actual.
- **Funcionalidad:** Indicador de actividad operativa media por representante.

### Cálculo o lógica de la medida
- **Qué expresa:** Media de pedidos por representante en el periodo seleccionado.
- **Lógica:**
  1. Cuenta pedidos facturados por representante.
  2. Calcula la media entre los representantes incluidos en el contexto de filtro.
  3. Se puede comparar con el periodo pasado aplicando el mismo cálculo sobre el periodo anterior.

---

## Visual: Promedio de pedidos por representante (año pasado)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Promedio de pedidos por representante en el año anterior.
- **Funcionalidad:** Comparativo temporal para valorar variaciones en la actividad de pedidos.

---

## Visual: Promedio de cantidad por representante (actual)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Promedio de unidades vendidas por representante en el periodo actual.
- **Funcionalidad:** Permite comparar eficiencia en volumen entre representantes y detectar cambios en mix de ventas.

### Cálculo o lógica de la medida
- **Qué expresa:** Media de unidades vendidas por representante.
- **Lógica:**
  1. Suma unidades vendidas por representante.
  2. Divide por el número de representantes considerados.
  3. Aplicable a periodos actuales o comparativos según slicers.

---

## Visual: Promedio de cantidad por representante (año anterior — KPI)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Promedio de unidades por representante en el año anterior.
- **Funcionalidad:** Punto de referencia histórico para comparar desempeño actual.

---

## Visual: Promedio de facturación por representante (actual)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Promedio de importe facturado por representante en el periodo actual.
- **Funcionalidad:** Indicador para evaluar ingresos medios por fuerza de ventas y detectar desviaciones respecto a objetivos.

---

## Visual: Promedio de facturación por representante (año pasado — KPI)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Promedio de importe facturado por representante en el año anterior.
- **Funcionalidad:** Referencia histórica para medir evolución de ingresos por representante.

---

## Visual: Distribución por tipo de factura
- **Tipo:** gráfico (pie / columnas apiladas)
- **Qué muestra:** Porcentaje o importe segregado por tipo de documento/factura (p. ej. factura normal, abono, proforma).
- **Funcionalidad:** Analizar composición de facturación y detectar impacto de tipos de factura en el total facturado.

---

## Visual: Crecimiento de facturación por representante
- **Tipo:** gráfico / KPI
- **Qué muestra:** Variación porcentual de la facturación de un representante entre el periodo actual y el periodo anterior equivalente.
- **Funcionalidad:** Medir la evolución comercial individual en términos de ingresos.

### Cálculo o lógica de la medida
- **Qué expresa:** Porcentaje de crecimiento de facturación entre dos periodos comparables.
- **Lógica:**
  1. Calcula facturación en el periodo actual.
  2. Calcula facturación en el periodo anterior equivalente (normalmente año anterior o periodo anterior del mismo alcance).
  3. Aplica la fórmula: (Actual - Anterior) / Anterior * 100.
  4. Gestiona divisiones por cero mostrando 0% o indicador neutro cuando no hay dato previo.

---

## Visual: Crecimiento en número de pedidos por representante
- **Tipo:** gráfico / KPI
- **Qué muestra:** Variación porcentual en el número de pedidos facturados comparando periodo actual con periodo anterior.
- **Funcionalidad:** Indica si la actividad comercial en términos de transacciones aumenta o disminuye.

### Cálculo o lógica de la medida
- **Qué expresa:** Porcentaje de cambio en número de pedidos.
- **Lógica:**
  1. Cuenta pedidos en periodo actual y en periodo anterior.
  2. Calcula el porcentaje de variación con la fórmula estándar de crecimiento.
  3. Normaliza resultados cuando el periodo anterior es cero.

---

## Visual: Crecimiento en cantidad vendida por representante
- **Tipo:** gráfico / KPI
- **Qué muestra:** Variación porcentual en unidades vendidas por representante entre periodos.
- **Funcionalidad:** Permite evaluar cambios en el volumen físico de ventas por comercial.

---

## Visual: Crecimiento en clientes por representante
- **Tipo:** gráfico / KPI
- **Qué muestra:** Variación porcentual del número de clientes activos por representante entre periodos.
- **Funcionalidad:** Mide la capacidad de captación/retención de clientes por representante.

---

## Visual: Crecimiento en número de clientes (índice por representante)
- **Tipo:** gráfico / KPI
- **Qué muestra:** Indicador focalizado en la evolución de clientes (incremento o descenso) por representante.
- **Funcionalidad:** Soporta decisiones comerciales sobre acciones de fidelización o captación.

---

## Visual: Mapa de indicadores por representante (tabla consolidada)
- **Tipo:** tabla / matriz de indicadores
- **Qué muestra:** Varios KPIs clave por representante (facturación año actual, nº pedidos, cantidad, clientes activos, promedios).
- **Funcionalidad:** Vista consolidada para comparar múltiples métricas por representante en un único vistazo y facilitar priorización de acciones.

---

## Visual: Detalle por representante (tabla/registro)
- **Tipo:** tabla
- **Qué muestra:** Desglose detallado por representante con métricas clave aplicadas a los filtros seleccionados.
- **Funcionalidad:** Permite exportar o revisar valores numéricos exactos y servir como base para análisis ad hoc o conciliaciones.

---