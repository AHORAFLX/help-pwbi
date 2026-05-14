## Visual: Clientes — Importe ganado por cliente
- **Tipo:** tabla / gráfico de barras (lista por cliente)
- **Qué muestra:** Importe total de oportunidades ganadas por cada cliente.
- **Funcionalidad:** Permite identificar los clientes con mayor facturación procedente del CRM. Al seleccionar un cliente actúa como filtro en el resto de la página para profundizar en sus operaciones ganadas.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe asociado a oportunidades con resultado “ganada”.
- **Lógica:** 
  1. Filtrar oportunidades con estado = Ganada.  
  2. Sumar el importe de las oportunidades resultantes.  
  3. Agrupar por cliente para mostrar el importe por cliente.

---

## Visual: Evolución mensual de operaciones ganadas
- **Tipo:** gráfico de columnas o líneas
- **Qué muestra:** Número de operaciones ganadas por mes (eje X = mes, eje Y = nº de operaciones).
- **Funcionalidad:** Permite analizar la estacionalidad y la tendencia mensual de cierres ganados. Los filtros aplicados (2 filtros presentes) permiten segmentar por dimensiones adicionales (por ejemplo, año y/o equipo).

### Cálculo o lógica de la medida
- **Qué expresa:** Recuento de operaciones cerradas como ganadas en cada mes.
- **Lógica:** 
  1. Filtrar oportunidades con estado = Ganada.  
  2. Agrupar por mes del calendario.  
  3. Contar las oportunidades por mes (excluyendo identificadores nulos).

---

## Visual: Selector de empresa
- **Tipo:** selector / filtro (lista)
- **Qué muestra:** Listado de empresas disponibles para filtrar el informe.
- **Funcionalidad:** Actúa como filtro global por empresa; al seleccionar una o varias empresas se actualizan las demás visualizaciones de la página para trabajar sobre el subconjunto seleccionado.

---

## Visual: Comparativa anual — Importe ganado año actual vs año anterior
- **Tipo:** KPI múltiple / gráfico comparativo
- **Qué muestra:** Importe ganado en el año actual y en el año anterior, mostrando la comparación entre ambos periodos.
- **Funcionalidad:** Permite evaluar la evolución interanual de ingresos ganados desde el CRM y detectar variaciones de desempeño entre años.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe ganado en el año seleccionado y en el año inmediatamente anterior.
- **Lógica:** 
  1. Filtrar oportunidades con estado = Ganada.  
  2. Aplicar filtro de año para obtener importe del año actual.  
  3. Aplicar filtro año-1 para obtener importe del año anterior.  
  4. Presentar ambos totales y calcular variación porcentual si procede.

---

## Visual: Indicador YTD (acumulado del año hasta la fecha)
- **Tipo:** KPI / indicador
- **Qué muestra:** Valor acumulado desde el inicio del año hasta la fecha actual (Year To Date) para la métrica aplicable (por ejemplo, importe ganado).
- **Funcionalidad:** Permite ver el progreso acumulado en el año en curso y compararlo con objetivos o con el mismo periodo de años anteriores.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado desde el 1 de enero hasta la fecha de corte para la métrica seleccionada.
- **Lógica:** 
  1. Restringir el rango de fechas desde inicio de año hasta la fecha actual.  
  2. Agregar la métrica (por ejemplo, importe ganado) sobre ese rango.

---

## Visual: Estado de oportunidades — Conteo por estado
- **Tipo:** gráfico de barras / pastel
- **Qué muestra:** Número de oportunidades por estado (ej. Abierta, Ganada, Perdida, En negociación).
- **Funcionalidad:** Permite valorar la distribución del pipeline por estado y priorizar seguimiento según volumen. Cuenta con 1 filtro aplicado para segmentación adicional.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de oportunidades no nulas por estado.
- **Lógica:** 
  1. Agrupar oportunidades por estado.  
  2. Contar identificadores de oportunidad no nulos por cada estado.

---

## Visual: Clientes activos (periodo pasado)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número de clientes que estuvieron activos en el periodo pasado (definición operativa de “pasado” según el filtro de periodo).
- **Funcionalidad:** Permite comparar la base de clientes activos del periodo anterior respecto al actual y analizar retención o pérdida de clientes.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de clientes con actividad registrada en el periodo anterior.
- **Lógica:** 
  1. Definir periodo pasado (por ejemplo, año anterior o mes anterior según contexto).  
  2. Identificar clientes con al menos una venta u operación en ese periodo.  
  3. Contar clientes distintos.

---

## Visual: Tipos de oportunidad — Distribución por tipo
- **Tipo:** gráfico de barras / torta
- **Qué muestra:** Distribución de oportunidades según su tipo (por ejemplo: nueva venta, renovación, ampliación).
- **Funcionalidad:** Facilita entender qué tipos de oportunidad predominan en el pipeline y focalizar recursos comerciales según la naturaleza de las oportunidades.

---

## Visual: Selector de año
- **Tipo:** selector / slicer
- **Qué muestra:** Lista de años disponibles en el calendario para filtrar el informe.
- **Funcionalidad:** Permite alternar el análisis entre años concretos y actualizar todas las visualizaciones en consecuencia.

---

## Visual: Selector de cliente (lista)
- **Tipo:** selector / lista
- **Qué muestra:** Listado de clientes para filtrar de forma individual o múltiple.
- **Funcionalidad:** Actúa como filtro adicional para profundizar en métricas y gráficos relativos a los clientes seleccionados.

---

## Visual: Selector de mes (nombre de mes)
- **Tipo:** selector / eje temporal
- **Qué muestra:** Meses del año (por nombre) para uso como eje temporal o como filtro.
- **Funcionalidad:** Permite segmentar las visualizaciones por mes calendario y facilita la lectura de tendencias mensuales.

---

## Visual: Clientes activos (periodo actual)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número de clientes activos en el periodo actual (definición operativa de “actual” según el filtro de periodo).
- **Funcionalidad:** Permite comparar la base de clientes activos del periodo actual con periodos anteriores y calcular variaciones.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de clientes con actividad en el periodo actual.
- **Lógica:** 
  1. Definir periodo actual (mes o año en curso).  
  2. Identificar clientes con al menos una venta u operación en ese periodo.  
  3. Contar clientes distintos.

---

## Visual: Importe de ofertas vs importe ganado
- **Tipo:** gráfico de columnas apiladas o barras comparativas
- **Qué muestra:** Comparación entre importe total de ofertas registradas y el importe efectivamente ganado.
- **Funcionalidad:** Permite visualizar la conversión económica del pipeline: cuánto de las ofertas se materializa en ingresos ganados.

### Cálculo o lógica de la medida
- **Qué expresa:** Totales para dos categorías: importe ofertado y importe convertido en ganancia.
- **Lógica:** 
  1. Sumar importes de todas las ofertas registradas (estado = Oferta).  
  2. Sumar importes de oportunidades con estado = Ganada.  
  3. Presentar ambos valores lado a lado para comparar.

---

## Visual: Crecimiento de clientes
- **Tipo:** KPI / gráfico de línea
- **Qué muestra:** Evolución del número de clientes en el tiempo y la tasa de crecimiento entre periodos.
- **Funcionalidad:** Permite medir la captación neta de clientes y evaluar el ritmo de crecimiento comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Variación del número de clientes entre periodos y/o tasa de crecimiento acumulada.
- **Lógica:** 
  1. Calcular número de clientes en periodo actual y en periodo anterior.  
  2. Obtener diferencia absoluta y porcentaje de crecimiento.

---

## Visual: Tipo de oportunidad vs importe ganado
- **Tipo:** gráfico de columnas (importe por tipo)
- **Qué muestra:** Importe ganado segmentado por tipo de oportunidad.
- **Funcionalidad:** Identifica qué tipos de oportunidad generan mayor importe ganado, ayudando a priorizar estrategias comerciales por tipo.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importe ganado por cada tipo de oportunidad.
- **Lógica:** 
  1. Filtrar oportunidades con estado = Ganada.  
  2. Agrupar por tipo de oportunidad.  
  3. Sumar importe por cada grupo.

---

## Visual: Importe probable de oportunidades no ganadas/perdidas y importe con probabilidad >50%
- **Tipo:** gráfico de embudo / columnas comparativas
- **Qué muestra:** 
  - Importe asociado a oportunidades que no están ganadas ni perdidas (probable pipeline).  
  - Importe acumulado de oportunidades cuya probabilidad de cierre es superior al 50%.
- **Funcionalidad:** Permite valorar el tamaño del pipeline potencial y la parte del mismo con alta probabilidad de convertirse en ingresos.

### Cálculo o lógica de la medida
- **Qué expresa:** 
  - Importe probable: suma de importes de oportunidades abiertas (ni ganadas ni perdidas).  
  - Importe >50%: suma de importes de oportunidades con probabilidad de cierre > 50%.
- **Lógica:** 
  1. Filtrar oportunidades con estado distinto de Ganada y Perdida para calcular el importe probable.  
  2. Filtrar oportunidades con probabilidad > 50% para calcular el importe de alta probabilidad.  
  3. Sumar importes en cada caso y presentar ambos valores para análisis del pipeline ponderado.

---