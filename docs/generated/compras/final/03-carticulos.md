## Visual: Relación artículo – proveedor (tabla/matriz)

- **Tipo:** gráfico (tabla/matriz)  
- **Qué muestra:** Listado de artículos con su proveedor asignado y métricas de compra asociadas (fechas de última compra, indicador de compra en el último año y cantidades compradas en periodos relevantes).  
- **Funcionalidad:** Permite identificar qué proveedor suministra cada artículo, revisar la actividad de compras por artículo y detectar artículos sin compras recientes. Sirve para filtrar y seleccionar artículos o proveedores y para priorizar acciones de abastecimiento.

### Cálculo o lógica de las columnas clave
- **Qué expresa:**
  - *Fecha de última compra:* la última fecha en la que se registró una compra del artículo.  
  - *Comprado en el último año:* indicador booleano que muestra si hubo al menos una compra en los últimos 12 meses.  
  - *Cantidades compradas (periodos):* sumatorio de unidades compradas en los distintos periodos mostrados (p. ej. año actual, año anterior, acumulados).
- **Lógica:**
  1. La fecha de última compra se obtiene tomando la máxima fecha de movimiento de compra por artículo.  
  2. El indicador de comprado en el último año evalúa si existe al menos una línea de compra con fecha >= fecha actual - 12 meses.  
  3. Las cantidades son sumatorios de unidades en el periodo filtrado por el calendario seleccionado (por ejemplo, año actual o rangos personalizados).

---

## Visual: Filtro estado de pedidos (cabecera)

- **Tipo:** selector (slicer)  
- **Qué muestra:** Estados de cabecera de pedido (p. ej. abierto, recibido, cancelado).  
- **Funcionalidad:** Filtra todas las visualizaciones de la página según el estado de los pedidos a nivel de cabecera para analizar únicamente pedidos en el estado de interés.

---

## Visual: Selector de año

- **Tipo:** selector (slicer)  
- **Qué muestra:** Años disponibles en el calendario del modelo.  
- **Funcionalidad:** Permite alternar el contexto temporal de las métricas de la página (año concreto, comparaciones año a año, etc.). Afecta a cálculos de facturación, compras y promedios.

---

## Visual: Selector de empresa

- **Tipo:** selector (slicer)  
- **Qué muestra:** Empresas o unidades legales presentes en el modelo.  
- **Funcionalidad:** Filtra la información de la página por la empresa seleccionada, útil para entornos multiempresa o multientidad.

---

## Visual: Rendimiento acumulado y clasificación por artículo

- **Tipo:** gráfico (tabla/matriz con métricas)  
- **Qué muestra:** Para cada artículo, la facturación acumulada (ventas), la contribución porcentual acumulada y la clasificación ABC basada en compras.  
- **Funcionalidad:** Identifica los artículos más relevantes por facturación y su clasificación ABC para priorizar gestión de inventario y compras.

### Cálculo o lógica de las medidas relacionadas
- **Qué expresa:**
  - *Facturación acumulada:* importe total facturado por el artículo en el periodo seleccionado.  
  - *Contribución porcentual acumulada:* porcentaje que representa la facturación del artículo respecto al total y su acumulado ordenado descendente.  
  - *Clasificación ABC compras:* agrupación de artículos en categorías A/B/C según su impacto en importe o unidades compradas.
- **Lógica:**
  1. Calcular la facturación por artículo en el periodo filtrado.  
  2. Ordenar artículos por facturación descendente y calcular la contribución acumulada porcentual.  
  3. Asignar categorías A/B/C según tramos de acumulado (por ejemplo, A = primeros ~70% de impacto, B = siguiente ~20%, C = resto), aplicable sobre importe de compras o unidades.

---

## Visual: Catálogo de artículos con familias, stock y compras

- **Tipo:** gráfico (tabla/matriz)  
- **Qué muestra:** Ficha ampliada por artículo con niveles de familia (nivel 1 y 2), si se ha comprado en el último año, fecha de última compra, cantidades compradas en distintos periodos, clave de almacén, stock actual y marca.  
- **Funcionalidad:** Proporciona una vista operativa del artículo para decisiones de compra y logística: revisar stock por almacén, histórico de compras por familia o marca y preparar reposiciones.

### Cálculo o lógica de columnas operativas
- **Qué expresa:**
  - *Stock por almacén:* cantidad disponible del artículo en el almacén indicado.  
  - *Compra en periodos:* sumatorio de unidades compradas en periodos relevantes (actual, anterior, acumulados).  
- **Lógica:**
  1. El stock por almacén se calcula como la suma de existencias registradas para la combinación artículo–almacén.  
  2. Las cantidades de compra por periodo se agregan sobre las líneas de compra filtradas por rango de fechas del calendario.  
  3. La pertenencia a familia y marca se toma de la jerarquía maestra de artículos para permitir segmentaciones.

---

## Visual: Media de importe de compra por artículo (año anterior)

- **Tipo:** KPI  
- **Qué muestra:** Media del importe de compra por artículo correspondiente al año anterior.  
- **Funcionalidad:** Indica el coste medio histórico por artículo para detectar variaciones de precio respecto al periodo actual y valorar negociaciones con proveedores.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio del importe de las compras por unidad o por línea del artículo en el año anterior.  
- **Lógica:**
  1. Agregar el importe total de compras del artículo en el año anterior.  
  2. Dividir por la métrica de referencia (p. ej. unidades compradas o número de facturas) según la definición deseada; normalmente importe total / unidades totales = precio medio ponderado.

---

## Visual: Selector de artículo

- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de nombres de artículos disponibles en el catálogo.  
- **Funcionalidad:** Filtra la página para centrar el análisis en un artículo concreto o en un grupo de artículos seleccionados.

---

## Visual: Media de importe de compra por artículo (año actual)

- **Tipo:** KPI  
- **Qué muestra:** Media del importe de compra por artículo correspondiente al año en curso.  
- **Funcionalidad:** Permite comparar el coste medio actual con el histórico y detectar desviaciones o tendencias de precio.

### Cálculo o lógica de la medida
- **Qué expresa:** Precio medio de compra del artículo en el periodo actual.  
- **Lógica:**
  1. Sumar el importe de compras del artículo en el periodo actual.  
  2. Dividir por las unidades totales compradas en el mismo periodo para obtener un precio medio ponderado.

---

## Visual: Indicador acumulado año a fecha (YTD)

- **Tipo:** selector / indicador (slicer o KPI contextual)  
- **Qué muestra:** Contexto o flag que activa el cálculo acumulado año a fecha sobre las métricas temporales.  
- **Funcionalidad:** Permite alternar entre ver valores totales del periodo seleccionado o acumulados desde inicio de año hasta la fecha seleccionada (YTD), afectando a ventas, compras y promedios.

---

## Visual: Selector de mes (nombre)

- **Tipo:** selector (slicer)  
- **Qué muestra:** Nombres de los meses disponibles en el calendario.  
- **Funcionalidad:** Filtra la información por mes natural, útil para análisis estacional o comparaciones mensuales.

---

## Visual: Selector de almacén

- **Tipo:** selector (slicer)  
- **Qué muestra:** Almacenes físicos o ubicaciones logísticas del modelo.  
- **Funcionalidad:** Filtra stock, movimientos y compras por almacén para análisis por ubicación y toma de decisiones sobre reposición.

---

## Visual: Filtro estado de línea de compra

- **Tipo:** selector (slicer)  
- **Qué muestra:** Estados a nivel de línea de compra (p. ej. pendiente, en tránsito, recibida, anulada).  
- **Funcionalidad:** Permite aislar líneas con estados específicos y analizar situaciones operativas o discrepancias de recepción.

---

## Visual: Media de unidades compradas por artículo (año anterior)

- **Tipo:** KPI  
- **Qué muestra:** Promedio de unidades adquiridas por evento de compra para cada artículo en el año anterior.  
- **Funcionalidad:** Ayuda a evaluar el tamaño medio de pedido por artículo y detectar cambios en cantidad solicitada respecto a periodos previos.

### Cálculo o lógica de la medida
- **Qué expresa:** Número medio de unidades compradas por compra o por línea en el período anterior.  
- **Lógica:**
  1. Sumar unidades compradas del artículo en el año anterior.  
  2. Dividir por el número de eventos de compra relevantes (facturas o líneas) para obtener la media.

---

## Visual: Selector de proveedor

- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de proveedores.  
- **Funcionalidad:** Filtra datos de compras y artículos por proveedor para analizar rendimiento, histórico y negociación con cada proveedor.

---

## Visual: Selector de empleado

- **Tipo:** selector (slicer)  
- **Qué muestra:** Empleados implicados en procesos de compra/venta (p. ej. compradores, responsables).  
- **Funcionalidad:** Filtra por responsable para medir rendimiento por persona o equipo, y analizar decisiones de compra asignadas.

---

## Visual: Facturación de compras año actual por artículo (gráfico)

- **Tipo:** gráfico (barra o columna)  
- **Qué muestra:** Importe facturado en compras durante el año actual por artículo.  
- **Funcionalidad:** Visualiza qué artículos concentran mayor gasto en compras durante el año en curso, útil para priorizar renegociaciones o control presupuestario.

### Cálculo o lógica de la métrica
- **Qué expresa:** Suma del importe facturado en compras por artículo dentro del año actual.  
- **Lógica:**
  1. Filtrar líneas de compra por el año en curso.  
  2. Agregar el importe facturado por artículo en ese periodo.

---

## Visual: Media de unidades compras por artículo (año actual)

- **Tipo:** KPI  
- **Qué muestra:** Promedio de unidades compradas por evento de compra para cada artículo en el año actual.  
- **Funcionalidad:** Facilita la comparación del tamaño de pedido actual frente al histórico y la detección de cambios en política de compras.

### Cálculo o lógica de la medida
- **Qué expresa:** Número medio de unidades adquiridas por compra o línea en el periodo actual.  
- **Lógica:**
  1. Sumar unidades compradas en el año actual.  
  2. Dividir por el número de eventos de compra contabilizados en ese periodo.

---

## Visual: Unidades compradas año actual por artículo (gráfico)

- **Tipo:** gráfico (barra/columna o tabla)  
- **Qué muestra:** Volumen de unidades compradas por artículo en el año actual.  
- **Funcionalidad:** Permite identificar artículos con mayor consumo de unidades en el periodo, apoyar planificación de stock y negociación de volumen con proveedores.

### Cálculo o lógica de la métrica
- **Qué expresa:** Total de unidades compradas por artículo durante el año actual.  
- **Lógica:**
  1. Agregar las cantidades de todas las líneas de compra filtradas por el año en curso para cada artículo.

---