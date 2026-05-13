## Visual: Tabla de clientes y importe ganado en CRM
- **Tipo:** tabla / matriz
- **Qué muestra:** Lista de clientes con el importe ganado asociado en el CRM, permitiendo ver el peso de cada cliente en la facturación proveniente de oportunidades cerradas como ganadas.
- **Funcionalidad:** Identificar los clientes principales por importe ganado, ordenar y filtrar para análisis de concentración de ingresos y para seleccionar clientes sobre los que profundizar el seguimiento comercial.

---

## Visual: Evolución mensual de operaciones ganadas
- **Tipo:** gráfico de series temporales (línea/columnas)
- **Qué muestra:** Número de operaciones ganadas agrupadas por mes del año.
- **Funcionalidad:** Analizar la tendencia mensual de cierres exitosos, detectar estacionalidad y comparar meses dentro del periodo seleccionado. Sirve para evaluar la eficacia comercial a lo largo del año.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de oportunidades con resultado "ganada" por mes.
- **Lógica:**  
  1. Filtrar oportunidades cuyo estado sea "ganada".  
  2. Agrupar por mes (ordenado cronológicamente).  
  3. Sumar el número de oportunidades por cada mes.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Lista de empresas disponibles en el módulo CRM.
- **Funcionalidad:** Filtrar el resto de visualizaciones del informe por la empresa seleccionada para análisis por cliente corporativo o unidad de negocio.

---

## Visual: Comparativa importe ganado — año actual vs año anterior
- **Tipo:** KPI comparativo / tarjeta con variación
- **Qué muestra:** Importe ganado en el año actual frente al importe ganado en el año anterior, con la magnitud de la diferencia (absoluta o relativa).
- **Funcionalidad:** Monitorizar la evolución anual de ingresos provenientes de oportunidades ganadas y detectar mejoras o retrocesos en performance comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Comparación año a año del importe ganado.
- **Lógica:**  
  1. Calcular el total de importe ganado para el año en curso.  
  2. Calcular el total de importe ganado para el año anterior.  
  3. Mostrar ambos valores y la diferencia (valor absoluto y/o porcentaje).

---

## Visual: Indicador YTD (Acumulado año hasta la fecha)
- **Tipo:** selector / indicador booleano (YTD)
- **Qué muestra:** Estado que indica si los valores están limitados al acumulado del año hasta la fecha.
- **Funcionalidad:** Activar o desactivar el cálculo Year-To-Date para que las demás visualizaciones muestren valores acumulados hasta la fecha actual del año o valores completos por periodo seleccionado.

### Cálculo o lógica de la medida
- **Qué expresa:** Limitación temporal de los cálculos al periodo transcurrido del año.
- **Lógica:**  
  1. Si YTD activado, incluir sólo registros con fecha hasta la fecha actual dentro del año seleccionado.  
  2. Si YTD desactivado, considerar el periodo completo definido por los filtros de fecha.

---

## Visual: Distribución de oportunidades por estado
- **Tipo:** gráfico de barras / donut
- **Qué muestra:** Número de oportunidades agrupadas por su estado (por ejemplo: abierto, en negociación, ganada, perdida).
- **Funcionalidad:** Visualizar la estructura del pipeline comercial, identificar cuellos de botella y el volumen relativo en cada estado para priorizar acciones.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de oportunidades por estado.
- **Lógica:**  
  1. Agrupar las oportunidades según su estado.  
  2. Contar registros por cada grupo.  
  3. Mostrar tanto el valor absoluto como la proporción sobre el total.

---

## Visual: Clientes activos — periodo pasado
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número de clientes considerados activos en el periodo anterior (indicador histórico).
- **Funcionalidad:** Servir como referencia para comparar con el número de clientes activos en el periodo actual y calcular crecimiento o pérdida de clientes.

---

## Visual: Distribución por tipo de oportunidad
- **Tipo:** gráfico de barras / treemap
- **Qué muestra:** Reparto de oportunidades según su tipo (por ejemplo: nuevo negocio, renovación, upsell).
- **Funcionalidad:** Identificar qué tipos de oportunidad generan más volumen o importe y focalizar recursos comerciales en las categorías más rentables.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles para filtrar el informe.
- **Funcionalidad:** Permitir seleccionar un año concreto para analizar métricas y comparar periodos anuales.

---

## Visual: Indicador YTD (segunda instancia)
- **Tipo:** selector / indicador booleano (YTD)
- **Qué muestra:** Misma funcionalidad de Year-To-Date aplicada localmente en el área donde está ubicado.
- **Funcionalidad:** Permite activar/desactivar el modo acumulado año hasta la fecha desde otro control del informe; incide sobre los cálculos de las visualizaciones locales.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer) / lista desplegable
- **Qué muestra:** Lista de clientes para filtrar el informe por cliente individual.
- **Funcionalidad:** Focalizar el análisis en un cliente concreto para revisar su historial de oportunidades, importe ganado y actividad comercial.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de meses para filtrar temporalmente las visualizaciones por mes.
- **Funcionalidad:** Permitir análisis mensual puntual y comparar meses específicos dentro del periodo fiscal o año seleccionado.

---

## Visual: Clientes activos — periodo actual
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número de clientes activos en el periodo actual (indicador de situación).
- **Funcionalidad:** Comparar con el indicador de periodo pasado para medir crecimiento o pérdida y servir como métrica clave de retención.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de clientes con actividad en el periodo vigente.
- **Lógica:**  
  1. Definir criterio de "activo" (p. ej., facturación o interacción registrada en el periodo).  
  2. Contar clientes que cumplen dicho criterio en el periodo actual.

---

## Visual: Comparativa importe de oferta vs importe ganado
- **Tipo:** gráfico comparativo (barras dobles / columnas apiladas)
- **Qué muestra:** Comparación entre el importe ofertado inicialmente y el importe finalmente ganado en oportunidades cerradas.
- **Funcionalidad:** Evaluar la tasa de conversión económica de ofertas a ventas efectivas, detectar desviaciones entre presupuesto/oferta y cierre real.

### Cálculo o lógica de la medida
- **Qué expresa:** Relación entre cantidad ofertada y cantidad materializada en ventas.
- **Lógica:**  
  1. Sumar importes de las ofertas registradas en el periodo.  
  2. Sumar importes de las oportunidades cerradas como ganadas en el mismo periodo.  
  3. Comparar ambos valores y calcular ratio de conversión (ganado / ofertado).

---

## Visual: Crecimiento de clientes
- **Tipo:** gráfico / KPI de variación
- **Qué muestra:** Evolución del número de clientes en términos absolutos o porcentuales respecto a periodos anteriores.
- **Funcionalidad:** Monitorizar la captación y retención de clientes; sirve para medir efectividad de acciones comerciales y el impacto en la base de clientes.

### Cálculo o lógica de la medida
- **Qué expresa:** Incremento o decremento del número de clientes entre dos periodos.
- **Lógica:**  
  1. Calcular número de clientes en el periodo actual.  
  2. Calcular número de clientes en el periodo de comparación (p. ej., año anterior o periodo inmediato anterior).  
  3. Mostrar diferencia absoluta y porcentaje de variación.

---

## Visual: Importe ganado por tipo de oportunidad
- **Tipo:** gráfico de barras
- **Qué muestra:** Importe total ganado desglosado por tipo de oportunidad.
- **Funcionalidad:** Priorizar tipos de oportunidad más rentables y orientar la estrategia comercial hacia formatos de venta con mayor impacto económico.

---

## Visual: Importes probables y pipeline >50% de probabilidad
- **Tipo:** KPI / conjunto de indicadores
- **Qué muestra:**  
  - Importe probable de oportunidades no ganadas o perdidas (valor en riesgo / potencial).  
  - Importe de oportunidades con probabilidad superior al 50% (pipeline de alta probabilidad).
- **Funcionalidad:** Evaluar la salud del pipeline y la probabilidad de materialización de ingresos. Ayuda a estimar ventas futuras y a priorizar seguimiento sobre oportunidades con mayor probabilidad.

### Cálculo o lógica de la medida
- **Qué expresa:** Estimación del valor del pipeline y segmentación por probabilidad de cierre.
- **Lógica:**  
  1. Sumar importes de oportunidades aún no ganadas ni perdidas (estado abierto) y etiquetarlas como "probables".  
  2. Filtrar dichas oportunidades por probabilidad de cierre > 50% y sumar su importe.  
  3. Presentar ambos valores para medir riesgo y calidad del pipeline.