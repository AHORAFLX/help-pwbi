## Página: VENTAS

A continuación se documentan las visualizaciones presentes en la página **VENTAS** del informe. Cada visual incluye su propósito, la información que muestra y su uso práctico dentro del análisis comercial.

---

## Visual: Tipo de factura (selector de tipo de documento)
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite filtrar el informe por el tipo de documento de venta (por ejemplo, factura, abono, proforma).
- **Funcionalidad:** Filtra todas las visualizaciones de la página para mostrar métricas y series sólo para los documentos seleccionados. Es la herramienta principal para comparar resultados por tipología de facturación.

---

## Visual: Facturación año anterior (KPI comparativo)
- **Tipo:** KPI
- **Qué muestra:** Valor agregado de facturación del año anterior y su comparación respecto al periodo actual.
- **Funcionalidad:** Sirve para evaluar rendimiento histórico frente al año en curso y para calcular variaciones interanuales en conjunto con la facturación del año actual.

### Cálculo o lógica de la medida
- **Qué expresa:** Facturación total acumulada del año anterior.
- **Lógica:** Suma de importes facturados filtrada por el ejercicio anterior al seleccionado en el calendario.

---

## Visual: Facturado (importe total)
- **Tipo:** gráfico / tarjeta
- **Qué muestra:** Importe total facturado según el contexto de filtros aplicado (empresa, representante, planta, periodo).
- **Funcionalidad:** Indicador central del volumen de negocio facturado; actúa como origen para comparar con objetivos, años anteriores y para calcular tasas de crecimiento.

---

## Visual: Representante (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de comerciales o representantes de ventas disponibles para filtrar.
- **Funcionalidad:** Filtra el resto de visualizaciones para analizar desempeño por persona, asignar responsabilidad y segmentar ventas por fuerza comercial.

---

## Visual: Planta (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Selección de centros productivos o plantas logísticas.
- **Funcionalidad:** Permite segmentar la facturación y métricas operativas por planta, útil para análisis de rendimiento por ubicación.

---

## Visual: Crecimiento de facturación (indicador de tendencia)
- **Tipo:** visual (KPI/indicador)
- **Qué muestra:** Variación porcentual o absoluta de la facturación respecto al periodo anterior.
- **Funcionalidad:** Indica aceleración o desaceleración de ingresos; utilizado para priorizar acciones comerciales y evaluar eficacia de campañas o cambios de negocio.

### Cálculo o lógica de la medida
- **Qué expresa:** Tasa de crecimiento interanual de la facturación.
- **Lógica:**  
  1. Obtener facturación del periodo actual.  
  2. Obtener facturación del periodo comparable anterior (normalmente año anterior).  
  3. Calcular (Facturación actual − Facturación anterior) / Facturación anterior y presentar en porcentaje.

---

## Visual: Facturado este año (importe actual)
- **Tipo:** gráfico / tarjeta
- **Qué muestra:** Importe facturado en el año en curso, según filtros activos.
- **Funcionalidad:** Métrica principal para seguimiento de objetivos anuales; se usa conjuntamente con la facturación del año anterior y KPIs de clientes/órdenes.

---

## Visual: Clientes activos (KPI actual)
- **Tipo:** KPI
- **Qué muestra:** Número de clientes activos en el periodo actual.
- **Funcionalidad:** Permite medir la base comercial efectiva; se utiliza para calcular ratios como facturación por cliente y para comparar evolución de la cartera.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de clientes con actividad comercial en el periodo seleccionado.
- **Lógica:** Conteo distinto de clientes que registran al menos una factura/pedido dentro del periodo activo.

---

## Visual: Rentabilidad por mes (comparativa año actual vs año anterior)
- **Tipo:** gráfico (serie temporal por meses)
- **Qué muestra:** Rentabilidad mensual del año actual y del año anterior, mostrando la evolución mes a mes.
- **Funcionalidad:** Permite detectar estacionalidad y comparar la rentabilidad mes a mes entre ejercicios. El visual dispone de 1 filtro (probablemente por año o YTD) que condiciona la vista.

---

## Visual: Empresa (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empresas o unidades legales para filtrar el conjunto de datos.
- **Funcionalidad:** Filtra todas las métricas por entidad jurídica, útil en grupos con varias empresas para comparar resultados consolidados o por filial.

---

## Visual: Facturación por mes (serie temporal)
- **Tipo:** gráfico (serie temporal por meses)
- **Qué muestra:** Facturación mensual del año actual frente al año anterior, con eje temporal según nombre de mes.
- **Funcionalidad:** Análisis de tendencia de ventas a lo largo del año; dispone de 1 filtro aplicado (por ejemplo, selección de año o YTD).

---

## Visual: Clientes nuevos este año
- **Tipo:** visual (tarjeta / KPI)
- **Qué muestra:** Número de clientes incorporados como nuevos en el año actual.
- **Funcionalidad:** Indicador de adquisición de clientes; se utiliza para medir efectividad de captación y calcular tasas de crecimiento de cartera.

---

## Visual: YTD (filtro de acumulado)
- **Tipo:** selector (slicer)
- **Qué muestra:** Alternativa para mostrar datos acumulados año a la fecha (Year To Date) frente a periodos no acumulados.
- **Funcionalidad:** Activa o desactiva la vista acumulada; condiciona cálculos y series para mostrar resultados acumulados hasta la fecha actual del ejercicio.

---

## Visual: Año (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Selector de ejercicio fiscal o calendario.
- **Funcionalidad:** Permite cambiar el año de análisis para comparar ejercicios completos o focalizar un año concreto.

---

## Visual: Cliente (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar el resto de visualizaciones a nivel cliente.
- **Funcionalidad:** Facilita análisis por cliente, detalle de facturación, rentabilidad y comportamiento a lo largo del tiempo.

---

## Visual: Mes (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de mes para filtrar periodos concretos.
- **Funcionalidad:** Permite focalizar el análisis en meses específicos; interactúa con series temporales y KPIs mensuales.

---

## Visual: Pedidos totales último periodo
- **Tipo:** visual (tarjeta / KPI)
- **Qué muestra:** Importe o número total de pedidos del último periodo disponible.
- **Funcionalidad:** Sirve para seguimiento operativo de actividad reciente; tiene 1 filtro aplicado que restringe el cálculo al último periodo seleccionado.

---

## Visual: Tabla de clientes con facturación del año actual
- **Tipo:** gráfico (tabla/matriz)
- **Qué muestra:** Listado de clientes con su facturación correspondiente al año actual.
- **Funcionalidad:** Permite identificar principales clientes, segmentar por volumen y ordenar para acciones comerciales o análisis de riesgo.

---

## Visual: Provincia (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Selección por provincia para análisis geográfico.
- **Funcionalidad:** Filtra resultados por ubicación geográfica; útil para análisis regional y planificación logística o comercial.

---

## Visual: Número de facturas este año
- **Tipo:** visual (tarjeta / KPI)
- **Qué muestra:** Conteo de facturas emitidas en el año en curso.
- **Funcionalidad:** Indicador de actividad comercial y volumen transaccional; tiene 1 filtro aplicado que puede limitar el cálculo a un subconjunto (por ejemplo, tipo de factura o periodo).

---

## Visual: Crecimiento de clientes escalado (indicador)
- **Tipo:** visual (KPI/indicador)
- **Qué muestra:** Variación en la base de clientes expresada en porcentaje o escala adaptada (crecimiento por segmento).
- **Funcionalidad:** Señala tendencias en adquisición o pérdida de clientes por segmentos; se utiliza para priorizar esfuerzos comerciales y de retención.

---

## Visual: Clientes activos pasado (KPI histórico)
- **Tipo:** KPI
- **Qué muestra:** Número de clientes activos en el periodo pasado (habitualmente año anterior o periodo comparable).
- **Funcionalidad:** Permite comparar la base de clientes entre el periodo pasado y el actual; dispone de 1 filtro que define el periodo histórico usado para la comparación.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de clientes con actividad en el periodo de comparación (pasado).
- **Lógica:** Conteo distinto de clientes con registros de ventas en el periodo anterior definido por el selector de año o ventana temporal.

---