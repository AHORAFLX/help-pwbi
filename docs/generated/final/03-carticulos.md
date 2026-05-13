### Visual: Relación proveedor – artículo y histórico de compras
- **Tipo:** tabla / matriz
- **Qué muestra:** Listado de artículos asociados a cada proveedor con datos de última compra, indicador de compra en el último año y sumatorios de unidades compradas en distintos periodos.
- **Funcionalidad:** Permite identificar qué artículos suministra cada proveedor, cuándo fue la última recepción y el volumen comprado en los periodos comparados. Se utiliza para auditar proveedores activos, priorizar negociaciones y detectar artículos sin compras recientes.

---

### Visual: Estado de cabecera de compras
- **Tipo:** selector / gráfico de estado (filtro por estado)
- **Qué muestra:** Distribución o lista de pedidos de compra agrupados por estado de cabecera (por ejemplo: pendiente, recepcionado, anulado).
- **Funcionalidad:** Filtra el resto del informe por el estado de los pedidos, facilitando el análisis de pedidos abiertos, pedidos completados o incidencias en el flujo de compras.

---

### Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario del modelo.
- **Funcionalidad:** Filtra todo el informe por año seleccionado para comparar periodos anuales o centrarse en un ejercicio concreto.

---

### Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o sociedades disponibles en el modelo.
- **Funcionalidad:** Permite segmentar los datos por empresa para análisis por compañía o centro de responsabilidad.

---

### Visual: Rendimiento por artículo — facturación acumulada y clasificación ABC (compras)
- **Tipo:** gráfico combinado (barras / líneas / scatter) o tabla con indicadores
- **Qué muestra:** Facturación acumulada por artículo, porcentaje de la facturación acumulada relativo al total de compras y clasificación ABC según el criterio de compras.
- **Funcionalidad:** Prioriza artículos según su contribución a la facturación acumulada y su clasificación ABC en compras, orientando estrategia de aprovisionamiento y gestión de inventario.

### Cálculo o lógica de la medida
- **Qué expresa:** Porcentaje de facturación acumulada y clasificación ABC de artículos sobre el total de compras.
- **Lógica:**
  1. Ordenar artículos por facturación descendente.
  2. Calcular facturación acumulada por artículo.
  3. Dividir la facturación acumulada de cada artículo entre la facturación acumulada total para obtener el % acumulado.
  4. Asignar clasificación A/B/C según tramos percentiles (por ejemplo, A: top 80% acumulado, B: siguiente 15%, C: resto).

---

### Visual: Detalle de artículo — familia, compras, stock y atributos
- **Tipo:** tabla / matriz detallada
- **Qué muestra:** Información por artículo incluyendo familia (nivel 1 y 2), indicador de compra en el último año, fecha de última compra, sumatorio de unidades compradas en distintos periodos, almacén asociado, stock actual y marca.
- **Funcionalidad:** Proporciona la vista operativa del artículo para decisiones de reaprovisionamiento: comprobar últimas compras, niveles de stock por almacén y segmentación por familia o marca.

---

### Visual: Media de compra (valor) — año anterior
- **Tipo:** tarjeta KPI / indicador
- **Qué muestra:** Media del importe de compra por artículo correspondiente al ejercicio anterior.
- **Funcionalidad:** Permite comparar la evolución del precio medio de compra entre ejercicios y detectar variaciones de coste que afecten a márgenes o presupuesto.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe medio de compra por artículo en el año anterior.
- **Lógica:**
  1. Filtrar las líneas de compra al año anterior.
  2. Sumar importes de compra por artículo.
  3. Dividir el importe total por el número de unidades o por la cantidad de facturas, según la definición de media adoptada.

---

### Visual: Selector de artículo (lista)
- **Tipo:** selector / slicer
- **Qué muestra:** Listado de artículos disponibles.
- **Funcionalidad:** Filtrar todas las visualizaciones del informe para centrarse en uno o varios artículos concretos.

---

### Visual: Media de compra (valor) — año actual
- **Tipo:** tarjeta KPI / indicador
- **Qué muestra:** Media del importe de compra por artículo en el año en curso.
- **Funcionalidad:** Comparación directa con la media del año anterior para entender tendencias de coste y variaciones por artículo.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe medio de compra por artículo en el año actual.
- **Lógica:**
  1. Filtrar las líneas de compra al año en curso.
  2. Agregar importe de compra por artículo.
  3. Dividir por el contador elegido (unidades o eventos de compra) para obtener la media.

---

### Visual: Indicador YTD (Año a la Fecha)
- **Tipo:** selector / conmutador lógico (YTD)
- **Qué muestra:** Estado o filtro que aplica la lógica acumulada año a la fecha sobre las medidas temporales.
- **Funcionalidad:** Permite alternar entre análisis total anual y análisis acumulado hasta la fecha actual del ejercicio, afectando métricas como facturación o compras acumuladas.

---

### Visual: Selector de mes por nombre
- **Tipo:** selector (slicer)
- **Qué muestra:** Meses por nombre (enero, febrero, ...).
- **Funcionalidad:** Filtrar datos por mes para realizar análisis estacionales o comparar meses concretos.

---

### Visual: Selector de almacén
- **Tipo:** selector (slicer)
- **Qué muestra:** Almacenes o ubicaciones de stock.
- **Funcionalidad:** Filtrar datos de stock y compras por almacén para análisis logístico y control de inventario por ubicación.

---

### Visual: Estado de línea de compra
- **Tipo:** selector / gráfico de estado
- **Qué muestra:** Distribución de líneas de compra por estado operativo (por ejemplo: pendiente, parcial, recepcionado, cancelado).
- **Funcionalidad:** Filtra y segmenta las líneas según su progreso operativo, útil para seguimiento de recepción y control de incidencias en pedidos.

---

### Visual: Media de compra (unidades) — año anterior
- **Tipo:** tarjeta KPI / indicador
- **Qué muestra:** Media de unidades compradas por artículo en el año anterior.
- **Funcionalidad:** Monitoriza la variación en la demanda/compras en unidades entre ejercicios para ajustar planificación de compras y previsiones.

### Cálculo o lógica de la medida
- **Qué expresa:** Número medio de unidades adquiridas por artículo en el año anterior.
- **Lógica:**
  1. Filtrar las compras al periodo del año anterior.
  2. Sumar unidades compradas por artículo.
  3. Dividir por el número de eventos o artículos para obtener la media.

---

### Visual: Selector de proveedor
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores.
- **Funcionalidad:** Filtrar todas las visualizaciones por proveedor para analizar rendimiento, historial de compras y dependencia por proveedor.

---

### Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados (por ejemplo, responsables de compra).
- **Funcionalidad:** Filtrar por responsable para evaluar rendimiento de compras, trazabilidad de pedidos o actividad por comprador.

---

### Visual: Facturación por compras — artículo en año actual
- **Tipo:** tabla / gráfico (detalle por artículo)
- **Qué muestra:** Facturación asociada a compras por artículo durante el año actual.
- **Funcionalidad:** Analizar el gasto real en compras por artículo en el ejercicio vigente y comparar con otros indicadores (unidades, medias).

---

### Visual: Media de compra (unidades) — año actual
- **Tipo:** tarjeta KPI / indicador
- **Qué muestra:** Media de unidades compradas por artículo en el año en curso.
- **Funcionalidad:** Seguimiento en tiempo real de la cantidad media adquirida por artículo para ajustar reposiciones y detectar cambios de demanda.

### Cálculo o lógica de la medida
- **Qué expresa:** Número medio de unidades adquiridas por artículo en el año actual.
- **Lógica:**
  1. Filtrar compras al año en curso.
  2. Agregar unidades por artículo.
  3. Calcular media según el divisor definido (unidades, eventos o artículos).

---

### Visual: Unidades compradas — artículo (actual)
- **Tipo:** tabla / matriz
- **Qué muestra:** Unidades compradas por artículo en el periodo actual (unidad temporal filtrada por el selector correspondiente).
- **Funcionalidad:** Proporciona el volumen físico comprado por artículo para la planificación de inventario y contrastar con ventas o consumo.

---