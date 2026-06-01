## Página: CRM

## Visual: Clientes y importe ganado (por cliente)
- **Tipo:** tabla / lista
- **Qué muestra:** *Listado de clientes* con el **importe ganado** atribuido a cada cliente a partir de oportunidades cerradas como ganadas en el CRM.
- **Funcionalidad:** Permite identificar qué clientes han generado ingresos reales desde el CRM. Sirve para ordenar, filtrar y seleccionar clientes para que el resto del informe se actualice en contexto.
- **Interacción / filtros aplicados:** 0 filtros en el visual.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe total ganado por cliente en el periodo seleccionado.
- **Lógica:**  
  1. Filtra oportunidades marcadas como *ganadas*.  
  2. Suma el importe asociado a esas oportunidades por cliente.  
  3. Respeta los filtros de fecha y otros slicers del informe.

---

## Visual: Operaciones ganadas por mes
- **Tipo:** gráfico de barras o línea (series temporales)
- **Qué muestra:** Número de operaciones ganadas desglosado por *mes* del calendario.
- **Funcionalidad:** Permite analizar la evolución mensual del cierre de oportunidades. Facilita la detección de estacionalidad, picos o caídas en cierres. Se puede usar para comparar meses dentro del año seleccionado.
- **Interacción / filtros aplicados:** 2 filtros en el visual (probablemente filtros de año y/o segmento).

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de operaciones efectivamente ganadas por mes.
- **Lógica:**  
  1. Filtra oportunidades con estado *ganada*.  
  2. Agrupa por mes del calendario mostrado.  
  3. Cuenta identificadores únicos de oportunidad por cada mes.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** *Listado de empresas* disponibles en el modelo para filtrar el informe.
- **Funcionalidad:** Permite aplicar el contexto de empresa a todas las visualizaciones del informe. Útil para segmentar análisis por entidad cliente o cuenta corporativa.
- **Interacción / filtros aplicados:** 0 filtros en el visual.

---

## Visual: Comparativa — Importe ganado año actual vs año anterior
- **Tipo:** KPI / tarjeta comparativa
- **Qué muestra:** *Importe ganado* en el año actual frente al importe ganado en el año anterior.
- **Funcionalidad:** Mide el desempeño anual y la variación interanual del importe cerrado como ganado. Indica tendencia de crecimiento o decrecimiento en ingresos generados desde CRM.
- **Interacción / filtros aplicados:** 0 filtros en el visual.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe ganado en el año seleccionado y suma del importe ganado en el año precedente.
- **Lógica:**  
  1. Calcular importe ganado en el año en curso.  
  2. Calcular importe ganado en el año anterior al año en curso.  
  3. Mostrar ambos valores y, opcionalmente, su diferencia absoluta o porcentual.

---

## Visual: Indicador YTD (acumulado año a la fecha)
- **Tipo:** indicador / tarjeta
- **Qué muestra:** Estado de *Year-to-Date* (acumulado desde inicio de año hasta la fecha seleccionada).
- **Funcionalidad:** Permite ver valores acumulados en lo que va de año para medidas clave (por ejemplo importe ganado). También puede actuar como filtro booleano si está implementado como slicer.
- **Interacción / filtros aplicados:** 0 filtros en el visual.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado desde el inicio del año hasta la fecha seleccionada.
- **Lógica:**  
  1. Incluye registros cuyo periodo está dentro del año en curso y hasta la fecha de corte.  
  2. Suma la métrica objetivo respetando ese rango acumulado.

---

## Visual: Oportunidades por estado (conteo)
- **Tipo:** gráfico de barras / segmentado
- **Qué muestra:** Conteo de *oportunidades* por su **estado** (p. ej. abierto, ganado, perdido).
- **Funcionalidad:** Permite conocer la distribución del pipeline según el estado de las oportunidades. Ayuda a priorizar seguimiento y evaluar tasa de conversión por estado.
- **Interacción / filtros aplicados:** 1 filtro en el visual.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de oportunidades por estado.
- **Lógica:**  
  1. Agrupa oportunidades por estado.  
  2. Cuenta identificadores únicos de oportunidad por cada categoría de estado.  
  3. Respeta filtros aplicados (fecha, cliente, tipo, etc.).

---

## Visual: Clientes activos — periodo anterior
- **Tipo:** KPI / tarjeta o métrica
- **Qué muestra:** Cantidad de *clientes activos* en el periodo inmediatamente anterior al seleccionado (por ejemplo año o mes anterior).
- **Funcionalidad:** Permite comparar actividad histórica de clientes y evaluar retención o pérdida de clientes entre periodos.
- **Interacción / filtros aplicados:** 0 filtros en el visual.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de clientes con actividad comercial en el periodo pasado.
- **Lógica:**  
  1. Identifica clientes con transacciones o actividades registradas en el periodo anterior.  
  2. Cuenta clientes únicos.  
  3. Comparar con periodo actual para métricas de variación.

---

## Visual: Selector de tipo de oportunidad
- **Tipo:** selector (slicer) / filtro
- **Qué muestra:** *Tipos de oportunidad* disponibles (p. ej. renovación, nueva venta, cross-sell).
- **Funcionalidad:** Filtra el resto del informe por el tipo de oportunidad seleccionado, permitiendo análisis segmentado por naturaleza de la oportunidad.
- **Interacción / filtros aplicados:** 0 filtros en el visual.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** *Años* disponibles en el calendario del modelo.
- **Funcionalidad:** Permite seleccionar el año de análisis y afecta a todas las medidas temporales del informe (importes, conteos, YTD, comparativas).
- **Interacción / filtros aplicados:** 0 filtros en el visual.

---

## Visual: Indicador YTD (duplicado o filtro adicional)
- **Tipo:** indicador / filtro
- **Qué muestra:** Segunda instancia del control YTD para el informe (puede ser un indicador visual o un slicer de tipo YTD).
- **Funcionalidad:** Refuerza la posibilidad de activar/desactivar la vista acumulada año a la fecha desde diferentes zonas del informe.
- **Interacción / filtros aplicados:** 0 filtros en el visual.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer) / búsqueda
- **Qué muestra:** Lista de *clientes* para filtrar el contenido del informe.
- **Funcionalidad:** Permite seleccionar uno o varios clientes para centrar el análisis en cuentas concretas; actualiza tablas y gráficos relacionados.
- **Interacción / filtros aplicados:** 0 filtros en el visual.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer) / eje temporal
- **Qué muestra:** *Meses* del año (nombre del mes) para filtrar o segmentar las visualizaciones temporales.
- **Funcionalidad:** Permite ver datos por mes específico o comparar meses dentro del periodo seleccionado.
- **Interacción / filtros aplicados:** 0 filtros en el visual.

---

## Visual: Clientes activos — periodo actual
- **Tipo:** KPI / tarjeta o métrica
- **Qué muestra:** Número de *clientes activos* en el periodo actual seleccionado.
- **Funcionalidad:** Mide la actividad de la base de clientes en el periodo en curso y sirve para comparar con el periodo anterior y calcular crecimiento o pérdida.
- **Interacción / filtros aplicados:** 0 filtros en el visual.

### Cálculo o lógica de la medida
- **Qué expresa:** Clientes con actividad en el periodo actual.
- **Lógica:**  
  1. Identifica clientes con transacciones o interacciones en el periodo actual.  
  2. Cuenta clientes únicos.  
  3. Se usa junto con la métrica del periodo anterior para obtener crecimiento.

---

## Visual: Importe ofertado vs importe ganado
- **Tipo:** gráfico de columnas apiladas o barras comparativas
- **Qué muestra:** Comparación entre el *importe total de ofertas* y el *importe total efectivamente ganado* en el CRM.
- **Funcionalidad:** Visualiza el grado de conversión del pipeline en ventas reales; ayuda a calcular ratios de conversión económico y a evaluar eficiencia comercial.
- **Interacción / filtros aplicados:** 0 filtros en el visual.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes ofertados frente a suma de importes ganados.
- **Lógica:**  
  1. Sumar importes de todas las ofertas registradas en el periodo.  
  2. Sumar importes de oportunidades marcadas como ganadas en el mismo periodo.  
  3. Presentar ambos valores lado a lado para su comparación.

---

## Visual: Crecimiento de clientes
- **Tipo:** KPI / tarjeta con variación
- **Qué muestra:** Variación en el número de clientes entre dos periodos (crecimiento absoluto y/o porcentual).
- **Funcionalidad:** Indica la evolución de la base de clientes y sirve para evaluar campañas de adquisición o retención.
- **Interacción / filtros aplicados:** 0 filtros en el visual.

### Cálculo o lógica de la medida
- **Qué expresa:** Diferencia y/o porcentaje de cambio entre clientes en periodo actual y periodo anterior.
- **Lógica:**  
  1. Contar clientes en periodo actual.  
  2. Contar clientes en periodo anterior.  
  3. Calcular diferencia absoluta y porcentaje relativo respecto al periodo anterior.

---

## Visual: Importe ganado por tipo de oportunidad
- **Tipo:** gráfico de barras o donut
- **Qué muestra:** Distribución del *importe ganado* segmentado por *tipo de oportunidad*.
- **Funcionalidad:** Permite identificar qué tipos de oportunidad aportan más valor económico y priorizar recursos comerciales.
- **Interacción / filtros aplicados:** 1 filtro en el visual.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe total ganado por cada categoría de tipo de oportunidad.
- **Lógica:**  
  1. Filtrar oportunidades ganadas.  
  2. Agrupar por tipo de oportunidad.  
  3. Sumar importes por cada tipo.

---

## Visual: Importes probables no ganados y oportunidades >50% probabilidad
- **Tipo:** gráfico de embudo / tarjeta comparativa / panel de pipeline
- **Qué muestra:**  
  - *Importe probable* de oportunidades no ganadas (pipeline en riesgo o pendiente).  
  - *Importe de oportunidades con probabilidad >50%* (potencial alto de cierre).
- **Funcionalidad:** Permite evaluar la calidad del pipeline: cuánto importe está pendiente y cuánto de ese pendiente tiene una probabilidad alta de convertirse en venta. Ayuda en priorización y forecast.
- **Interacción / filtros aplicados:** 0 filtros en el visual.

### Cálculo o lógica de la medida
- **Qué expresa:**  
  - *Importe probable no ganado:* valor acumulado de oportunidades aún abiertas/no ganadas ponderadas por su probabilidad de cierre.  
  - *Importe >50%:* suma de importes de oportunidades cuya probabilidad de cierre supera el 50%.
- **Lógica:**  
  1. Para importe probable: multiplicar el importe de cada oportunidad abierta por su probabilidad asignada y sumar los resultados.  
  2. Para importe >50%: filtrar oportunidades con probabilidad superior al 50% y sumar sus importes.  
  3. Presentar ambos valores para comparar pipeline ponderado vs pipeline de alta probabilidad.

---