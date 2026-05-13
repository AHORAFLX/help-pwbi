---

## Visual: Selector de Año
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite filtrar el informe por *año* del calendario.
- **Funcionalidad:** Selecciona uno o varios años para limitar el análisis temporal del resto de visualizaciones de la página.

---

## Visual: Evolución de operaciones ganadas por año (Gráfico temporal)
- **Tipo:** gráfico
- **Qué muestra:** Serie temporal del número o importe de operaciones ganadas desglosado por *año*.
- **Funcionalidad:** Analizar la tendencia anual de las oportunidades cerradas como ganadas para comparar rendimiento entre años.

### Cálculo o lógica de la medida
- **Qué expresa:** Volumen (cantidad o importe) de operaciones marcadas como ganadas en cada año.
- **Lógica:** Agregación anual de las operaciones filtradas por estado "ganada" sobre el campo de fecha seleccionado.

---

## Visual: Evolución del número de operaciones ganadas por año (Contador por año)
- **Tipo:** gráfico / KPI
- **Qué muestra:** Conteo anual de operaciones ganadas frente a operaciones perdidas.
- **Funcionalidad:** Comparar el número de oportunidades exitosas frente a las perdidas en cada año seleccionado.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de oportunidades con resultado ganado por año.
- **Lógica:** Conteo de registros de oportunidades cuyo estado corresponde a ganada, agrupado por año.

---

## Visual: Selector de Empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas para filtrar el informe por *empresa*.
- **Funcionalidad:** Filtrar todas las visualizaciones por la empresa seleccionada para analizar oportunidades por cliente corporativo.

---

## Visual: Total de oportunidades (conteo)
- **Tipo:** KPI
- **Qué muestra:** Conteo total de oportunidades registradas (registros no nulos).
- **Funcionalidad:** Indicador rápido del volumen de oportunidades disponibles en el conjunto de datos filtrado.

### Cálculo o lógica de la medida
- **Qué expresa:** Número total de oportunidades activas en el contexto actual.
- **Lógica:** Conteo de identificadores de oportunidad no nulos dentro del conjunto de datos filtrado.

---

## Visual: Número de operaciones perdidas (KPI)
- **Tipo:** KPI
- **Qué muestra:** Número total de oportunidades con resultado perdido.
- **Funcionalidad:** Medir la pérdida de oportunidades para priorizar acciones comerciales o investigar causas.

### Cálculo o lógica de la medida
- **Qué expresa:** Volumen de oportunidades con estado "perdida".
- **Lógica:** Conteo de registros filtrados por estado de oportunidad igual a perdido.

---

## Visual: Número de operaciones en negociación (KPI)
- **Tipo:** KPI
- **Qué muestra:** Conteo de oportunidades actualmente en la fase de negociación.
- **Funcionalidad:** Evaluar la carga de oportunidades en la fase final del embudo comercial y priorizar recursos de cierre.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de oportunidades en la fase de negociación.
- **Lógica:** Conteo de registros cuyo estado corresponde a negociación en el contexto seleccionado.

---

## Visual: Importe total probable (KPI)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma del *importe probable* de las oportunidades en el contexto actual.
- **Funcionalidad:** Estimar el valor potencial del pipeline sobre el periodo y filtros aplicados.

### Cálculo o lógica de la medida
- **Qué expresa:** Valor monetario agregado del importe considerado como probable.
- **Lógica:** Suma simple del campo de importe probable de todas las oportunidades visibles tras aplicar filtros.

---

## Visual: Indicador Year-to-Date (YTD)
- **Tipo:** KPI / filtro temporal
- **Qué muestra:** Indicador que delimita o muestra los valores acumulados *Year-to-Date*.
- **Funcionalidad:** Activar o mostrar métricas acumuladas desde el inicio del año hasta la fecha seleccionada para comparativas YTD.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado desde el 1 de enero hasta la fecha final seleccionada.
- **Lógica:** Agregación acumulada de medidas sobre el rango de fechas desde el inicio del año hasta la fecha actual o seleccionada.

---

## Visual: Distribución por tipo de oportunidad
- **Tipo:** gráfico / selector
- **Qué muestra:** Desglose de las oportunidades por *tipo de oportunidad* (por ejemplo: nuevo negocio, ampliación, retención).
- **Funcionalidad:** Analizar qué tipos de oportunidades predominan en el pipeline y segmentar resultados por tipología.

---

## Visual: Número de operaciones perdidas (detalle por segmento)
- **Tipo:** gráfico
- **Qué muestra:** Desglose del número de operaciones perdidas por la dimensión que actúe de eje (p. ej. mes, tipo).
- **Funcionalidad:** Identificar segmentos o periodos con mayor tasa de pérdidas para detectar patrones.

---

## Visual: Selector de Cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar el análisis por *cliente* final.
- **Funcionalidad:** Filtrar todas las visualizaciones por cliente y analizar oportunidades asociadas por cliente.

---

## Visual: Selector de Mes (Nombre del mes)
- **Tipo:** selector / eje temporal
- **Qué muestra:** Nombres de mes para ordenar o filtrar series temporales por mes.
- **Funcionalidad:** Permite seleccionar meses concretos para ver la evolución mensual o establecer el eje temporal de las gráficas.

---

## Visual: Número de operaciones en análisis (KPI)
- **Tipo:** KPI
- **Qué muestra:** Conteo de oportunidades en fase de análisis.
- **Funcionalidad:** Evaluar cuántas oportunidades se encuentran en fase inicial de evaluación para priorización comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Volumen de oportunidades en fase de análisis.
- **Lógica:** Conteo de registros con fase igual a análisis en el contexto activo.

---

## Visual: Porcentaje de operaciones ganadas (KPI porcentual)
- **Tipo:** KPI
- **Qué muestra:** Proporción de oportunidades ganadas respecto al total de oportunidades consideradas.
- **Funcionalidad:** Medir la eficacia del proceso comercial en términos de tasa de cierre exitoso.

### Cálculo o lógica de la medida
- **Qué expresa:** Tasa de éxito comercial (ganadas / total).
- **Lógica:**
  1. Calcular el número de operaciones ganadas en el contexto.
  2. Calcular el número total de operaciones no nulas en el mismo contexto.
  3. Dividir operaciones ganadas entre el total y presentar como porcentaje.

---

## Visual: Operaciones en fase de presupuesto (KPI)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Cantidad de oportunidades en la fase de generación de presupuesto.
- **Funcionalidad:** Controlar el volumen en fase de oferta para gestionar recursos de preparación de propuestas.

---

## Visual: Operaciones en fase de cualificación (KPI)
- **Tipo:** KPI
- **Qué muestra:** Conteo de oportunidades en la etapa de cualificación.
- **Funcionalidad:** Medir la entrada al embudo cualificado y dimensionar el trabajo de prospección.

---

## Visual: Número de operaciones ganadas (desglose)
- **Tipo:** gráfico / tarjeta
- **Qué muestra:** Conteo de operaciones cerradas como ganadas, posiblemente desagregado por dimensión (mes, empresa, tipo).
- **Funcionalidad:** Ver detalle de cierres exitosos para analizar cuándo y en qué segmentos se cierran más ventas.

---

## Visual: Operaciones en fase de análisis (detalle)
- **Tipo:** gráfico
- **Qué muestra:** Desglose de operaciones en fase de análisis por la dimensión elegida.
- **Funcionalidad:** Identificar subgrupos o periodos con mayor actividad inicial para planificar seguimientos.

---

## Visual: Número de operaciones en presupuesto (desglose)
- **Tipo:** gráfico
- **Qué muestra:** Conteo por segmento de las oportunidades que están generando presupuesto.
- **Funcionalidad:** Priorizar los segmentos que requieren más recursos para cierre de oferta.

---

## Visual: Distribución de importe probable por tipo de oportunidad
- **Tipo:** gráfico (barras / columnas apiladas)
- **Qué muestra:** Suma del importe probable por *tipo de oportunidad*, con énfasis en el importe asociado a una fase concreta (estado 4).
- **Funcionalidad:** Dimensionar el valor económico del pipeline por tipo y detectar qué tipologías concentran más valor en la fase especificada.

### Cálculo o lógica de la medida
- **Qué expresa:** Valor monetario probable en la fase especificada, agrupado por tipo de oportunidad.
- **Lógica:**
  1. Filtrar oportunidades en la fase indicada (estado 4).
  2. Sumar el importe probable por tipo de oportunidad.
  3. Mostrar cada tipo como serie o segmento en el gráfico.

---

## Visual: Número de operaciones en cualificación (desglose)
- **Tipo:** gráfico
- **Qué muestra:** Conteo de oportunidades en cualificación por la dimensión seleccionada.
- **Funcionalidad:** Analizar la distribución de la cualificación para detectar cuellos de botella en la etapa inicial.

---

## Visual: Porcentaje de operaciones perdidas (KPI porcentual)
- **Tipo:** KPI
- **Qué muestra:** Proporción de oportunidades perdidas respecto al total.
- **Funcionalidad:** Medir el ratio de rechazo/pérdida en el pipeline para evaluar riesgo y eficacia de propuestas.

### Cálculo o lógica de la medida
- **Qué expresa:** Tasa de pérdidas (perdidas / total).
- **Lógica:**
  1. Contar las operaciones con resultado perdido.
  2. Calcular el total de operaciones en el contexto.
  3. Dividir pérdidas entre total y presentar como porcentaje.

---

## Visual: Selector de Año (repetido como control de contexto)
- **Tipo:** selector (slicer)
- **Qué muestra:** Control adicional del *año* para sincronizar visualizaciones.
- **Funcionalidad:** Permite cambiar el contexto temporal de forma independiente o sincronizada con otros selectores de la página.

---

## Visual: Media de días hasta ganar una oportunidad (KPI tiempo)
- **Tipo:** KPI
- **Qué muestra:** Promedio de días transcurridos desde la creación de la oportunidad hasta su cierre en estado ganado.
- **Funcionalidad:** Medir la rapidez del ciclo de ventas y detectar variaciones en el tiempo medio de cierre.

### Cálculo o lógica de la medida
- **Qué expresa:** Tiempo medio de ciclo para oportunidades ganadas.
- **Lógica:**
  1. Para cada oportunidad ganada, calcular la diferencia en días entre fecha de creación y fecha de cierre.
  2. Calcular la media aritmética de esas diferencias en el contexto seleccionado.

---

## Visual: Operaciones en negociación (detalle)
- **Tipo:** gráfico
- **Qué muestra:** Desglose de las oportunidades en fase de negociación por dimensión (mes, cliente, empresa).
- **Funcionalidad:** Identificar dónde se concentran las negociaciones activas para priorizar seguimiento comercial.

---

## Visual: Resumen por tipo de oportunidad (lista / leyenda)
- **Tipo:** gráfico / leyenda
- **Qué muestra:** Resumen de las oportunidades por *tipo de oportunidad* y su valoración en la fase mostrada.
- **Funcionalidad:** Facilitar la segmentación del pipeline por tipología para decisiones estratégicas.

---

## Visual: Número de operaciones en análisis (KPI resumen)
- **Tipo:** KPI
- **Qué muestra:** Recuento compacto de operaciones en la fase de análisis.
- **Funcionalidad:** Indicador rápido para seguimiento operativo diario.

---

## Visual: Número de operaciones en presupuesto (KPI resumen)
- **Tipo:** KPI
- **Qué muestra:** Recuento compacto de operaciones en fase de presupuesto.
- **Funcionalidad:** Control operativo del número de propuestas en preparación.

---