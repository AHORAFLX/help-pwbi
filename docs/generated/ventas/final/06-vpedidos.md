## Visual: Pedidos retrasados — año anterior
- **Tipo:** KPI
- **Qué muestra:** Cuenta de pedidos que estuvieron retrasados durante el año anterior.
- **Funcionalidad:** Permite comparar el volumen de pedidos con retraso del año pasado frente a periodos actuales o segmentaciones aplicadas en la página. Actúa como referencia histórica para evaluar la evolución de la puntualidad en la entrega.

### Cálculo o lógica de la medida
- **Qué expresa:** Número total de pedidos considerados "retrasados" dentro del periodo del año anterior.
- **Lógica:** 
  1. Filtrar pedidos por fecha dentro del rango del año anterior.
  2. Aplicar la condición que clasifica un pedido como retrasado (p. ej. fecha real de entrega > fecha compromiso).
  3. Contar los pedidos que cumplen la condición.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de meses para filtrar la información del informe por mes natural.
- **Funcionalidad:** Al seleccionar uno o varios meses, actualiza todas las visualizaciones de la página para mostrar datos sólo del/los mes(es) elegido(s). Es la principal palanca temporal para análisis mensuales.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles en el calendario del modelo.
- **Funcionalidad:** Filtra el informe por año natural. Se utiliza para comparar años completos o para activar cálculos temporales (año actual, año pasado, YTD).

---

## Visual: Pedidos retrasados — periodo actual
- **Tipo:** KPI
- **Qué muestra:** Número de pedidos retrasados en el periodo actualmente seleccionado (mes/año/filtros aplicados).
- **Funcionalidad:** Indicador operativo para monitorizar la puntualidad en el periodo en curso y detectar aumentos o mejoras en los retrasos.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de pedidos con estado de retraso dentro del contexto actual de filtros.
- **Lógica:** 
  1. Aplicar filtros de página (fecha, cliente, planta, etc.).
  2. Identificar pedidos con condición de retraso.
  3. Contar los pedidos resultantes.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de provincias de envío o facturación.
- **Funcionalidad:** Permite segmentar el análisis por ámbito geográfico (provincia). Al aplicar una provincia, las métricas (retrasos, facturación, número de pedidos) se recalculan para esa región.

---

## Visual: Detalle de pedidos (tabla con fecha, cliente, planta, importe, representante, días de retraso)
- **Tipo:** tabla / listado detallado
- **Qué muestra:** Lista de líneas de pedido con columnas clave: identificador/serie de pedido, fecha del pedido, cliente, planta, importe por línea, descripción del pedido, representante y días de retraso por línea.
- **Funcionalidad:** Herramienta de análisis transaccional para revisar casos concretos de pedidos y sus líneas. Permite ordenar, filtrar y exportar registros para investigarlos en detalle. Indica qué pedidos y líneas generan retrasos y su impacto económico.

### Detalle funcional
- **Filtros aplicados:** Este visual tiene 2 filtros específicos activos a nivel visual (se usan para acotar la tabla según criterios operativos).
- **Interacciones habituales:** Seleccionar una fila para cruzar con otras visualizaciones, ordenar por días de retraso o por importe, exportar a CSV para auditoría.

---

## Visual: Pedidos totales — último periodo
- **Tipo:** KPI
- **Qué muestra:** Total de pedidos en el último periodo comparativo (p. ej. mes anterior o último periodo completo según configuración).
- **Funcionalidad:** Permite medir la actividad comercial reciente y compararla con periodos anteriores o con objetivos.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de pedidos contabilizados en el periodo "último" definido en el modelo.
- **Lógica:** 
  1. Determinar el periodo "último" según la lógica temporal del informe (p. ej. mes anterior).
  2. Contar pedidos cuya fecha cae en ese periodo.

---

## Visual: Importe facturado
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total facturado en el contexto de filtros aplicados.
- **Funcionalidad:** Indicador económico principal para seguimiento de facturación. Sirve para medir ingresos realizados y comparar con objetivos o periodos anteriores.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes asociados a facturas o a líneas facturadas dentro del contexto seleccionado.
- **Lógica:** 
  1. Filtrar registros marcados como facturados.
  2. Sumar el importe de factura o importe de línea correspondiente.

---

## Visual: Media de días de preparación de pedidos (por pedido)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Media aritmética de los días que se tardan en preparar un pedido desde su registro hasta su preparación lista.
- **Funcionalidad:** Indicador operativo para controlar la eficiencia en la preparación de pedidos y detectar variaciones por planta, representante o cliente.

### Cálculo o lógica de la medida
- **Qué expresa:** Tiempo medio (en días) de preparación por pedido.
- **Lógica:** 
  1. Para cada pedido calcular la diferencia en días entre fechas relevantes (registro -> preparado).
  2. Calcular la media de esas diferencias en el conjunto filtrado.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empresas del grupo o unidades jurídicas disponibles en el modelo.
- **Funcionalidad:** Permite aislar datos por empresa para análisis por unidad legal o filial.

---

## Visual: Selector de tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de factura (p. ej. factura normal, rectificativa, proforma) según el catálogo del modelo.
- **Funcionalidad:** Filtra el análisis por naturaleza de la factura, útil para separar facturación real de documentos informativos o de ajuste.

---

## Visual: Selector de cliente (slicer global)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar el informe.
- **Funcionalidad:** Permite focalizar el análisis en uno o varios clientes y recalcular métricas de pedidos, retrasos y facturación específicamente para ellos.

---

## Visual: Pedidos totales — periodo anterior
- **Tipo:** KPI
- **Qué muestra:** Total de pedidos en el periodo anterior al actualmente comparado (por ejemplo, año anterior o mes anterior).
- **Funcionalidad:** Sirve como referencia histórica para comparar actividad comercial y tendencias.

### Cálculo o lógica de la medida
- **Qué expresa:** Número total de pedidos en el periodo previo definido en la comparación.
- **Lógica:** 
  1. Identificar el periodo anterior correspondiente al actual.
  2. Contar pedidos con fecha en ese periodo.

---

## Visual: Acumulado año (YTD)
- **Tipo:** selector / indicador temporal
- **Qué muestra:** Estado de acumulado del año (YTD) o filtro que activa cálculos acumulados desde inicio de año hasta la fecha seleccionada.
- **Funcionalidad:** Al activarlo, varias métricas pasan a mostrarse como acumulado del año, facilitando comparativas YTD frente a objetivos o al año anterior.

---

## Visual: Retrasos por cliente (clientes vs pedidos retrasados)
- **Tipo:** gráfico (barra)
- **Qué muestra:** Número de pedidos con retraso desglosado por cliente.
- **Funcionalidad:** Identifica clientes con mayor incidencia de pedidos retrasados, permitiendo priorizar acciones comerciales u operativas para reducir incidencias.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de pedidos retrasados agrupado por cliente.
- **Lógica:** 
  1. Aplicar contexto de página.
  2. Filtrar pedidos retrasados.
  3. Agrupar por cliente y contar para cada grupo.

---

## Visual: Volumen de pedidos por cliente (número de pedidos por cliente)
- **Tipo:** gráfico (barra)
- **Qué muestra:** Número total de pedidos desglosado por cliente.
- **Funcionalidad:** Permite comparar la actividad por cliente, detectar clientes con alto volumen de pedidos y cruzar con la métrica de retrasos para evaluar impacto relativo.

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales.
- **Funcionalidad:** Filtra el informe por representante para analizar su cartera, número de pedidos, retrasos y facturación atribuida.

---

## Visual: Media de días de preparación por línea
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Tiempo medio en días para preparar una línea de pedido.
- **Funcionalidad:** Complementa la media por pedido mostrando eficiencia a nivel de línea; útil cuando las líneas tienen tiempos de preparación heterogéneos.

### Cálculo o lógica de la medida
- **Qué expresa:** Media de días de preparación calculada sobre cada línea de pedido.
- **Lógica:** 
  1. Para cada línea calcular diferencia de fechas (registro -> preparada).
  2. Calcular la media de esas diferencias en el conjunto filtrado.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de plantas o centros productivos.
- **Funcionalidad:** Permite segmentar los análisis por centro logístico/producción para evaluar desempeño operativo y retrasos por ubicación.