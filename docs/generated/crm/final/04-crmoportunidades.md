## Visual: Operaciones ganadas por año
- **Tipo:** gráfico (serie temporal/columna)
- **Qué muestra:** Importe total de las operaciones cerradas como ganadas desglosado por año.
- **Funcionalidad:** Permite comparar la evolución anual del valor ganado y detectar tendencias año a año. Se utiliza como referencia para evaluar el rendimiento comercial en términos de ingresos cerrados.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe asociado a oportunidades cuyo resultado final es "ganada".
- **Lógica:**
  - Filtrar oportunidades con resultado "ganada".
  - Agregar el importe de cada oportunidad por año del calendario.
  - Mostrar totales por año.

---

## Visual: Número de operaciones ganadas por año
- **Tipo:** gráfico / tarjeta (KPI por año)
- **Qué muestra:** Número de oportunidades concluidas como ganadas, agrupadas por año.
- **Funcionalidad:** Permite analizar la cantidad de cierres exitosos por ejercicio, útil para medir productividad comercial independientemente del importe.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de oportunidades con estado "ganada".
- **Lógica:**
  - Contar identificadores únicos de oportunidad con resultado "ganada".
  - Agrupar por año del calendario.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas para filtrar el informe por la organización a la que pertenece la oportunidad.
- **Funcionalidad:** Filtra todas las visualizaciones del informe para centrar el análisis en una o varias empresas específicas.

---

## Visual: Total de oportunidades (no nulas)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Conteo total de oportunidades registradas en el sistema, excluyendo registros nulos.
- **Funcionalidad:** Indicador de volumen global de oportunidades en la cartera. Se usa como denominador en ratios y para dimensionar la carga de trabajo comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Número total de oportunidades con identificador válido.
- **Lógica:**
  - Contabilizar todas las filas con identificador de oportunidad no vacío.
  - Mostrar como número entero acumulado y filtrable por otros slicers.

---

## Visual: Número de operaciones perdidas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Conteo de oportunidades cuyo resultado final es "perdida".
- **Funcionalidad:** Permite medir tasa de pérdida en volumen y detectar posibles problemas en el embudo comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de oportunidades con estado "perdida".
- **Lógica:**
  - Filtrar por resultado "perdida".
  - Contar identificadores únicos por el periodo seleccionado.

---

## Visual: Número de operaciones en negociación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número de oportunidades actualmente en la fase de negociación.
- **Funcionalidad:** Mide el pipeline activo en la fase de cierre; útil para priorizar recursos y prever cierres próximos.

---

## Visual: Importe total de operaciones ganadas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe acumulado asociado a oportunidades ganadas (valor económico cerrado).
- **Funcionalidad:** Indica el impacto económico real de las operaciones ganadas y sirve para comparar frente a objetivos y pronósticos.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe de las oportunidades con resultado positivo.
- **Lógica:**
  - Filtrar oportunidades finalizadas como ganadas.
  - Sumar el importe asociado a esas oportunidades.

---

## Visual: Acumulado año a la fecha (YTD)
- **Tipo:** selector / indicador (YTD)
- **Qué muestra:** Estado del acumulado desde el inicio del año hasta la fecha actual para las métricas relevantes (importe, número de operaciones).
- **Funcionalidad:** Permite ver el rendimiento parcial del año y comparar con periodos anteriores en formato acumulado.

---

## Visual: Importe probable total (pipeline)
- **Tipo:** KPI / gráfico
- **Qué muestra:** Suma del importe probable de todas las oportunidades abiertas —estimación del pipeline actual.
- **Funcionalidad:** Sirve para medir el potencial futuro de negocio y realizar forecast a partir del pipeline.

### Cálculo o lógica de la medida
- **Qué expresa:** Valor agregado del importe probable asignado a oportunidades activas.
- **Lógica:**
  - Filtrar oportunidades en estado abierto / activo.
  - Sumar el campo de importe probable para el conjunto filtrado.

---

## Visual: Indicador YTD (segundo control)
- **Tipo:** selector / indicador (YTD)
- **Qué muestra:** Versión adicional del control de acumulado año a la fecha, aplicada a otra métrica del informe.
- **Funcionalidad:** Proporciona una vista alternativa o comparativa del YTD para métricas distintas (por ejemplo, importe vs número).

---

## Visual: Distribución por tipo de oportunidad
- **Tipo:** gráfico (barra / donut)
- **Qué muestra:** Reparto de oportunidades por categoría o tipo (por ejemplo: nueva venta, renovación, cross-sell).
- **Funcionalidad:** Permite identificar qué tipos de oportunidad aportan más volumen o importe al pipeline y focalizar la estrategia comercial.

---

## Visual: Importe total de operaciones perdidas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma del importe asociado a oportunidades que se han perdido.
- **Funcionalidad:** Permite cuantificar el impacto económico de las pérdidas y comparar con el importe ganado para analizar eficiencia comercial.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar el informe por cliente o grupo de clientes.
- **Funcionalidad:** Filtra las visualizaciones para analizar el comportamiento por cliente específico, detectar clientes con mayor actividad o riesgo.

---

## Visual: Evolución mensual por nombre de mes
- **Tipo:** gráfico (línea / columna por mes)
- **Qué muestra:** Series temporales desglosadas por mes (nombre del mes) para métricas seleccionadas como importe o número de operaciones.
- **Funcionalidad:** Analiza estacionalidad y patrones mensuales; útil para comparar meses equivalentes entre años.

---

## Visual: Número de operaciones en análisis
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Conteo de oportunidades en fase de análisis.
- **Funcionalidad:** Indica cuántas oportunidades están en evaluación técnica o comercial antes de avanzar a fases posteriores.

---

## Visual: Porcentaje de operaciones ganadas
- **Tipo:** KPI / tarjeta (porcentaje)
- **Qué muestra:** Proporción de oportunidades que se han cerrado como ganadas respecto al total considerado.
- **Funcionalidad:** Métrica de eficiencia comercial que permite medir la tasa de éxito global o por segmentación.

### Cálculo o lógica de la medida
- **Qué expresa:** Ratio de operaciones ganadas sobre el total de operaciones (en volumen).
- **Lógica:**
  1. Contar oportunidades con resultado "ganada".
  2. Contar el total de oportunidades consideradas en el filtro actual.
  3. Dividir ganadas entre total y presentar en porcentaje.

---

## Visual: Número de operaciones en fase de presupuesto
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Conteo de oportunidades que se encuentran en la fase de elaboración o envío de presupuesto.
- **Funcionalidad:** Permite priorizar seguimientos comerciales para convertir presupuestos en pedidos.

---

## Visual: Número de operaciones en cualificación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Conteo de oportunidades en fase de cualificación (validación de interés, requisitos, viabilidad).
- **Funcionalidad:** Indica la entrada del funnel comercial y ayuda a dimensionar recursos para cualificación de leads.

---

## Visual: Número de operaciones ganadas (tarjeta)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Conteo general de operaciones ganadas en el periodo/filtro activo.
- **Funcionalidad:** Métrica rápida para monitorear cierres exitosos en el horizonte temporal seleccionado.

---

## Visual: Operaciones en fase de análisis (valor)
- **Tipo:** gráfico / KPI
- **Qué muestra:** Importe o número (según configuración) de oportunidades que están en la fase de análisis.
- **Funcionalidad:** Permite ver el potencial económico que está siendo evaluado antes de avanzar a negociación o presupuesto.

---

## Visual: Número de operaciones en fase de presupuesto (tarjeta)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Recuento de oportunidades clasificadas en la fase de presupuesto.
- **Funcionalidad:** Complementa la visión de pipeline por fases; útil para seguimiento operativo.

---

## Visual: Importe probable por tipo de oportunidad (estado específico)
- **Tipo:** gráfico (barra apilada / distribuido por tipo)
- **Qué muestra:** Suma del importe probable filtrada por un estado concreto (por ejemplo, oportunidades en fase 4) y desglosada por tipo de oportunidad.
- **Funcionalidad:** Identifica qué tipos de oportunidades contribuyen más al importe probable en una fase concreta del embudo, ayudando a priorizar acciones comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe probable condicionada a un estado de oportunidad y agrupada por tipo.
- **Lógica:**
  - Filtrar por el estado de oportunidad objetivo (p.ej. fase 4).
  - Agrupar por tipo de oportunidad.
  - Sumar el importe probable por cada tipo.

---

## Visual: Número de operaciones en cualificación (tarjeta)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Recuento de oportunidades en la fase de cualificación (segunda instancia).
- **Funcionalidad:** Permite comparar y validar la consistencia del funnel en distintas secciones del informe.

---

## Visual: Porcentaje de operaciones perdidas
- **Tipo:** KPI / tarjeta (porcentaje)
- **Qué muestra:** Proporción de oportunidades que han terminado en pérdida respecto al total.
- **Funcionalidad:** Indicador de riesgo y eficacia comercial; se usa para analizar puntos de fuga del embudo.

### Cálculo o lógica de la medida
- **Qué expresa:** Ratio de operaciones perdidas sobre el total de operaciones.
- **Lógica:**
  1. Contar oportunidades con resultado "perdida".
  2. Contar el total de oportunidades en el contexto actual.
  3. Dividir perdidas entre total y presentar como porcentaje.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años del calendario para filtrar el informe por ejercicio.
- **Funcionalidad:** Permite seleccionar periodos anuales para comparar rendimientos entre ejercicios o aislar un año concreto.

---

## Visual: Días medios hasta cerrar una operación ganada
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Media de días transcurridos desde la creación de la oportunidad hasta su cierre como ganada.
- **Funcionalidad:** Indica la velocidad del ciclo de ventas y ayuda a identificar oportunidades para acortar el tiempo de cierre.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de duración (en días) del proceso comercial para oportunidades ganadas.
- **Lógica:**
  - Filtrar oportunidades finalizadas como ganadas.
  - Calcular la diferencia en días entre fecha de creación y fecha de cierre para cada oportunidad.
  - Obtener la media de esas diferencias.

---

## Visual: Operaciones en negociación (valor)
- **Tipo:** gráfico / KPI
- **Qué muestra:** Importe o número de oportunidades actuales en fase de negociación.
- **Funcionalidad:** Permite valorar el volumen económico en negociación y estimar posibles cierres a corto plazo.