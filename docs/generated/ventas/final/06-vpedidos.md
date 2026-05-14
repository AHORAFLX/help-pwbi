## Visual: Número de pedidos retrasados (año anterior)
- **Tipo:** KPI
- **Qué muestra:** *Conteo de pedidos que resultaron con retraso en el año anterior.*
- **Funcionalidad:** Sirve para comparar el volumen de pedidos con incidencias de entrega entre el año anterior y el periodo actual o seleccionado. Permite identificar tendencias en cumplimiento logístico año a año.

### Cálculo o lógica de la medida
- **Qué expresa:** Número total de pedidos con retraso en el periodo correspondiente al año precedente.
- **Lógica:** 
  1. Filtrar pedidos cuya fecha de compromiso pertenezca al año anterior.
  2. Contar pedidos que cumplen la condición de retraso (fecha de entrega real > fecha comprometida o indicador de retraso activo).
  3. Devolver el total agregado.

---

## Visual: Selector de mes
- **Tipo:** Selector (slicer)
- **Qué muestra:** *Listado de meses del calendario por nombre (enero, febrero, ...).*
- **Funcionalidad:** Permite filtrar todas las visualizaciones de la página por mes. Al seleccionar uno o varios meses, las métricas y gráficos se recalculan para el periodo elegido.

---

## Visual: Selector de año
- **Tipo:** Selector (slicer)
- **Qué muestra:** *Listado de años disponibles en el modelo.*
- **Funcionalidad:** Filtra el resto de visualizaciones por año. Útil para comparar periodos anuales y revisar métricas históricas.

---

## Visual: Número de pedidos retrasados (periodo actual)
- **Tipo:** KPI
- **Qué muestra:** *Conteo de pedidos con retraso en el periodo actualmente seleccionado.*
- **Funcionalidad:** Indica la magnitud del problema de entregas para el periodo en curso o seleccionado mediante los selectores de fecha.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de pedidos en estado de retraso dentro del contexto temporal activo.
- **Lógica:** 
  1. Aplicar los filtros de calendario activos.
  2. Contar pedidos cuya condición de retraso sea verdadera.
  3. Mostrar el total resultante.

---

## Visual: Selector de provincia
- **Tipo:** Selector (slicer)
- **Qué muestra:** *Listado de provincias geográficas asociadas a pedidos o clientes.*
- **Funcionalidad:** Filtra las visualizaciones por zona geográfica, permitiendo analizar retrasos, volúmenes y facturación por provincia.

---

## Visual: Tabla detallada de pedidos
- **Tipo:** Tabla / tabla expandida
- **Qué muestra:** *Listado de pedidos con columnas de fecha de pedido, cliente, planta, importe por línea, descripción del pedido, representante y días de retraso por línea. Incluye identificación de pedido y serie.*
- **Funcionalidad:** Permite explorar el detalle de cada pedido y sus líneas, identificar qué pedidos y líneas presentan retraso, revisar importes y responsables comerciales o plantas implicadas. Facilita la trazabilidad y análisis de excepciones.

### Columnas principales incluidas (interpretadas)
- Fecha del pedido
- Cliente
- Planta
- Importe por línea
- Descripción del pedido
- Representante
- Días de retraso por línea
- Identificador y serie del pedido

---

## Visual: Pedidos totales (último periodo)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** *Número total de pedidos en el último periodo definido (por ejemplo, último mes o último año según contexto del informe).*
- **Funcionalidad:** Proporciona una visión rápida del volumen reciente de pedidos para comparar con periodos anteriores.

### Cálculo o lógica de la medida
- **Qué expresa:** Volumen agregado de pedidos en el periodo inmediato anterior o más reciente.
- **Lógica:** 
  1. Determinar el periodo “último” según la lógica del modelo (último mes, última semana, último año).
  2. Contar todos los pedidos cuya fecha cae en ese periodo.
  3. Mostrar el resultado como KPI.

---

## Visual: Importe facturado
- **Tipo:** KPI / tarjeta
- **Qué muestra:** *Importe total facturado en el periodo seleccionado.*
- **Funcionalidad:** Indica la facturación asociada a pedidos en el contexto temporal y de filtros actuales; sirve para relacionar retrasos con impacto económico.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes facturados para los pedidos incluidos por los filtros activos.
- **Lógica:** 
  1. Filtrar pedidos facturados en el periodo.
  2. Sumar el importe neto de las líneas o facturas asociadas.
  3. Presentar el total.

---

## Visual: Media de días de preparación de pedidos
- **Tipo:** KPI / tarjeta
- **Qué muestra:** *Promedio de días necesarios para preparar pedidos antes del envío.*
- **Funcionalidad:** Permite monitorizar la eficiencia del proceso de preparación. Un valor alto indica cuellos de botella en almacén o preparación de pedidos.

### Cálculo o lógica de la medida
- **Qué expresa:** Tiempo medio (en días) desde inicio de preparación hasta que el pedido está listo para envío.
- **Lógica:** 
  1. Para cada pedido, calcular días de preparación (fecha fin preparación − fecha inicio).
  2. Agregar por media aritmética en el contexto filtrado.
  3. Mostrar la media resultante.

---

## Visual: Selector de empresa
- **Tipo:** Selector (slicer)
- **Qué muestra:** *Lista de empresas o entidades comerciales del grupo.*
- **Funcionalidad:** Filtra los datos por empresa, útil cuando el modelo contiene múltiples empresas o unidades de negocio.

---

## Visual: Selector de tipo de factura
- **Tipo:** Selector (slicer)
- **Qué muestra:** *Tipos de factura disponibles (por ejemplo, proforma, crédito, normal).*
- **Funcionalidad:** Permite segmentar métricas y tablas por tipo de documento fiscal, facilitando análisis de facturación y control administrativo.

---

## Visual: Selector de cliente (slicer global)
- **Tipo:** Selector (slicer)
- **Qué muestra:** *Listado de clientes.*
- **Funcionalidad:** Filtra el resto de visualizaciones por cliente, para analizar pedidos, retrasos y facturación por cliente concreto.

---

## Visual: Pedidos totales (periodo pasado)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** *Número total de pedidos en el periodo equivalente al comparativo (p. ej. periodo pasado o mismo periodo del año anterior).*
- **Funcionalidad:** Facilita comparativas temporales (actual vs pasado) para detectar variaciones en volumen de pedidos.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de pedidos en el periodo histórico seleccionado para comparación.
- **Lógica:** 
  1. Determinar el periodo de referencia pasado (mes anterior, mismo periodo año anterior, etc.).
  2. Contar pedidos con fecha dentro del periodo de comparación.
  3. Devolver el resultado agregado.

---

## Visual: Selector YTD (Año hasta la fecha)
- **Tipo:** Selector / indicador temporal
- **Qué muestra:** *Opción para aplicar el filtro "Año hasta la fecha" (YTD) sobre las fechas.*
- **Funcionalidad:** Activa el contexto temporal acumulado desde el inicio del año hasta la fecha seleccionada, útil para métricas acumuladas y comparativas YTD.

---

## Visual: Cliente vs. número de pedidos retrasados
- **Tipo:** Gráfico (barra / columna)
- **Qué muestra:** *Número de pedidos retrasados segmentado por cliente.*
- **Funcionalidad:** Permite identificar clientes con mayor incidencia de retrasos, priorizar investigaciones y acciones comerciales o logísticas.

### Cálculo o lógica de la medida
- **Qué expresa:** Para cada cliente, el total de pedidos con retraso en el contexto filtrado.
- **Lógica:** 
  1. Agrupar pedidos por cliente.
  2. Contar los pedidos considerados retrasados en cada grupo.
  3. Ordenar o destacar clientes con mayor número de incidencias.

---

## Visual: Cliente vs. número total de pedidos
- **Tipo:** Gráfico (barra / columna)
- **Qué muestra:** *Número total de pedidos por cliente.*
- **Funcionalidad:** Muestra el peso de cada cliente en el volumen de pedidos; se usa junto al gráfico de retrasos para calcular tasas de retraso por cliente.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de pedidos por cliente en el contexto activo.
- **Lógica:** 
  1. Agrupar pedidos por cliente.
  2. Contar pedidos por grupo.
  3. Mostrar valores absolutos y permitir comparativa con pedidos retrasados.

---

## Visual: Selector de representante comercial
- **Tipo:** Selector (slicer)
- **Qué muestra:** *Listado de representantes o comerciales.*
- **Funcionalidad:** Filtra los datos por responsable comercial, facilitando análisis de desempeño y relación entre gestión comercial y cumplimiento de pedidos.

---

## Visual: Media de días de preparación por línea
- **Tipo:** KPI / tarjeta
- **Qué muestra:** *Promedio de días de preparación calculado a nivel de línea de pedido.*
- **Funcionalidad:** Complementa la media por pedido, permitiendo identificar si determinadas líneas o productos incrementan el tiempo de preparación.

### Cálculo o lógica de la medida
- **Qué expresa:** Tiempo medio de preparación medido por línea de pedido.
- **Lógica:** 
  1. Para cada línea, calcular días de preparación.
  2. Realizar media aritmética sobre todas las líneas en el contexto filtrado.
  3. Presentar el valor promedio.

---

## Visual: Selector de planta
- **Tipo:** Selector (slicer)
- **Qué muestra:** *Listado de plantas o centros productivos/logísticos.*
- **Funcionalidad:** Filtra las visualizaciones por planta para analizar desempeño operativo (preparación, retrasos, volumen) por centro.

---