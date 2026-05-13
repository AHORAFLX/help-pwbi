### Descripción general
La página presenta un panel de seguimiento del pipeline comercial orientado a oportunidades. Agrupa indicadores de cantidad y valor, distribución por estado y tipo, evolución temporal y filtros por empresa/cliente/periodo para analizar el rendimiento comercial y la salud del embudo de ventas.

---

## Visual: Operaciones ganadas por año
- **Tipo:** gráfico (evolución anual)
- **Qué muestra:** Evolución anual del número de oportunidades que han cambiado a estado ganado.
- **Funcionalidad:** Permite comparar años y detectar tendencias en la consecución de negocios. Se utiliza como eje temporal para identificar mejoras o retrocesos anuales.

---

## Visual: Número de operaciones ganadas por año (contador)
- **Tipo:** KPI / gráfico de series
- **Qué muestra:** Conteo anual de operaciones clasificadas como ganadas.
- **Funcionalidad:** Indicador clave para medir la productividad comercial año a año; sirve para filtrar y cruzar con otras visualizaciones de la página.

---

## Visual: Selector por empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas para filtrar el informe por entidad comercial.
- **Funcionalidad:** Filtra todas las visualizaciones de la página por la empresa seleccionada, permitiendo analizar pipeline a nivel de empresa.

---

## Visual: Total de oportunidades (conteo)
- **Tipo:** KPI
- **Qué muestra:** Número total de oportunidades registradas en el periodo seleccionado.
- **Funcionalidad:** Indicador general del tamaño del pipeline. Sirve como punto de partida para analizar tasa de conversión y carga de trabajo comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de registros de oportunidad no nulos.
- **Lógica:** Suma o conteo de identificadores de oportunidad válidos; excluye registros vacíos o nulos.

---

## Visual: Número de operaciones perdidas
- **Tipo:** KPI / gráfico
- **Qué muestra:** Conteo de oportunidades que han sido marcadas como perdidas.
- **Funcionalidad:** Permite cuantificar la pérdida de oportunidades y comparar con operaciones ganadas para calcular ratios de éxito.

---

## Visual: Número de operaciones en negociación
- **Tipo:** gráfico / KPI por estado
- **Qué muestra:** Conteo de oportunidades actualmente en la etapa de negociación.
- **Funcionalidad:** Indica el volumen de oportunidades en fase avanzada del embudo y ayuda a priorizar seguimiento comercial.

---

## Visual: Valor de operaciones ganadas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma del importe asociado a las operaciones que han sido ganadas.
- **Funcionalidad:** Mide el impacto económico de las oportunidades cerradas con éxito; útil para comparar contra objetivos de facturación.

---

## Visual: Indicador Year-to-Date (YTD) — fecha
- **Tipo:** selector / indicador de periodo
- **Qué muestra:** Contexto temporal para el cálculo YTD (año en curso hasta la fecha).
- **Funcionalidad:** Define el ámbito temporal de las medidas YTD; influye en los KPI que muestran acumulados hasta la fecha actual.

---

## Visual: Importes probables (suma)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma del importe probable de las oportunidades en el periodo y filtros activos.
- **Funcionalidad:** Estimación del valor potencial del pipeline. Se utiliza para evaluar la capacidad de cierre futura y priorizar oportunidades.

### Cálculo o lógica de la medida
- **Qué expresa:** Valor económico total esperado de las oportunidades.
- **Lógica:** Suma del importe estimado de cada oportunidad, considerando el filtro temporal y otros slicers aplicados.

---

## Visual: Indicador Year-to-Date (YTD) — acumulado
- **Tipo:** KPI
- **Qué muestra:** Acumulado de la medida seleccionada hasta la fecha del año actual.
- **Funcionalidad:** Comparación rápida entre resultados acumulados y objetivos o periodos anteriores.

---

## Visual: Distribución por tipo de oportunidad
- **Tipo:** gráfico (barra / torta)
- **Qué muestra:** Desglose del número o valor de oportunidades por tipo (p. ej. nueva venta, renovación, upsell).
- **Funcionalidad:** Permite identificar qué tipos de oportunidades aportan mayor volumen o valor para ajustar estrategia comercial.

---

## Visual: Operaciones perdidas (detalle)
- **Tipo:** gráfico / tabla resumen
- **Qué muestra:** Número o valor de oportunidades que han sido perdidas, desglosado por dimensiones relevantes.
- **Funcionalidad:** Permite analizar causas de pérdida por segmento y tomar acciones correctoras.

---

## Visual: Selector por cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar el informe a nivel de cliente.
- **Funcionalidad:** Filtra todas las visualizaciones por cliente seleccionado para análisis detallado por cuenta.

---

## Visual: Evolución por mes (nombre de mes)
- **Tipo:** gráfico de líneas / columnas
- **Qué muestra:** Evolución mensual del conteo o valor de oportunidades (eje por nombre de mes).
- **Funcionalidad:** Identificar estacionalidad y patrones mensuales en creación o cierre de oportunidades.

---

## Visual: Número de operaciones en análisis
- **Tipo:** KPI / gráfico por estado
- **Qué muestra:** Conteo de oportunidades en la etapa de análisis.
- **Funcionalidad:** Indica volumetría en fases iniciales del embudo; útil para recursos de preventa y priorización.

---

## Visual: Porcentaje de operaciones ganadas
- **Tipo:** KPI porcentual
- **Qué muestra:** Porcentaje de oportunidades que han resultado ganadas respecto al total.
- **Funcionalidad:** Indicador de eficacia comercial global; utilizado para seguimiento de la tasa de conversión.

### Cálculo o lógica de la medida
- **Qué expresa:** Proporción de oportunidades cerradas con éxito sobre el total de oportunidades evaluadas.
- **Lógica:**
  1. Contar las operaciones cuyo estado final es ganado.
  2. Contar el total de operaciones consideradas (mismo contexto/tipo).
  3. Dividir operaciones ganadas entre total y multiplicar por 100 para obtener el porcentaje.

---

## Visual: Operaciones en presupuesto
- **Tipo:** KPI / gráfico por estado
- **Qué muestra:** Conteo de oportunidades en la etapa de presupuesto (presupuesto emitido).
- **Funcionalidad:** Permite conocer la demanda de propuestas en curso y estimar cierres a corto plazo.

---

## Visual: Operaciones en cualificación
- **Tipo:** KPI / gráfico por estado
- **Qué muestra:** Conteo de oportunidades en la etapa de cualificación.
- **Funcionalidad:** Mide la entrada al embudo y la calidad inicial de leads; útil para marketing y generación de demanda.

---

## Visual: Número de operaciones ganadas (contador)
- **Tipo:** KPI
- **Qué muestra:** Conteo total de operaciones ganadas en el contexto seleccionado.
- **Funcionalidad:** Indicador directo del número de cierres exitosos; se utiliza como objetivo y referencia.

---

## Visual: Operaciones en análisis (detalle)
- **Tipo:** gráfico / tabla
- **Qué muestra:** Desglose de las oportunidades en análisis por variables como cliente, empresa o mes.
- **Funcionalidad:** Identificar dónde se concentra la actividad inicial y detectar oportunidades con mayor probabilidad de avanzar.

---

## Visual: Número de operaciones en presupuesto (contador)
- **Tipo:** KPI
- **Qué muestra:** Conteo total de oportunidades actualmente en la etapa de presupuesto.
- **Funcionalidad:** Indicador del volumen de propuestas abiertas que podrían convertirse en ventas.

---

## Visual: Distribución por tipo y valor en estado 4 (probable)
- **Tipo:** gráfico combinado (tipo vs. importe probable)
- **Qué muestra:** Comparativa del importe probable asociado a cada tipo de oportunidad en un estado específico (estado avanzado).
- **Funcionalidad:** Permite priorizar tipos de oportunidad con mayor impacto económico en etapas avanzadas del proceso.

---

## Visual: Número de operaciones en cualificación (contador)
- **Tipo:** KPI
- **Qué muestra:** Conteo total de oportunidades en la etapa de cualificación.
- **Funcionalidad:** Métrica de entrada al funnel que sirve para dimensionar esfuerzos iniciales de ventas.

---

## Visual: Porcentaje de operaciones perdidas
- **Tipo:** KPI porcentual
- **Qué muestra:** Porcentaje de oportunidades que han sido perdidas respecto al total.
- **Funcionalidad:** Indicador de eficiencia y puntos de fuga en el proceso comercial; complementa la tasa de operaciones ganadas.

### Cálculo o lógica de la medida
- **Qué expresa:** Proporción de oportunidades que finalizan en pérdida.
- **Lógica:**
  1. Contar operaciones con estado perdido.
  2. Contar total de operaciones en el mismo contexto.
  3. Dividir y convertir a porcentaje.

---

## Visual: Selector por año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles para filtrar la vista temporal del informe.
- **Funcionalidad:** Permite acotar análisis a un año concreto y comparar periodos.

---

## Visual: Media de días para ganar una operación
- **Tipo:** KPI / métrica temporal
- **Qué muestra:** Tiempo medio (en días) entre la creación de la oportunidad y su cierre como ganada.
- **Funcionalidad:** Mide la velocidad de cierre; ayuda a evaluar eficiencia del proceso comercial y tiempos de ciclo.

### Cálculo o lógica de la medida
- **Qué expresa:** Tiempo medio de ciclo de ventas para oportunidades ganadas.
- **Lógica:**
  1. Para cada oportunidad ganada, calcular la diferencia en días entre fecha de creación y fecha de cierre.
  2. Calcular la media de esas diferencias en el contexto seleccionado.

---

## Visual: Operaciones en negociación (detalle)
- **Tipo:** gráfico / tabla por estado
- **Qué muestra:** Detalle de oportunidades en negociación, por cliente/empresa/mes.
- **Funcionalidad:** Facilita el seguimiento de oportunidades en fase avanzada y la priorización de recursos comerciales.

---

## Visual: Indicador YTD (segunda instancia)
- **Tipo:** KPI YTD
- **Qué muestra:** Segunda métrica acumulada hasta la fecha del año, usada para comparar con la primera si procede.
- **Funcionalidad:** Complemento para comparar distintos KPI en periodo YTD (por ejemplo, valor vs. número de operaciones).

---

Cada visual no incluye filtros propios aplicados en la configuración listada; el filtrado se realiza mediante los selectores de empresa, cliente, año y otros slicers de la página. Todas las visualizaciones responden a los slicers globales para garantizar un análisis coherente del pipeline.