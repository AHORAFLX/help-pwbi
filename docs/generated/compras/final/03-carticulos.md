## Visual: Listado de artículos por proveedor
- **Tipo:** gráfico (tabla/matriz)
- **Qué muestra:** Relación entre proveedores y artículos, permitiendo ver qué proveedor está asociado a cada artículo y metadatos clave del artículo (como código y fecha de última compra).
- **Funcionalidad:** Navegar y localizar artículos por proveedor; sirve como base para filtrar el resto de visualizaciones por proveedor o por artículo seleccionado.

---

## Visual: Filtro — Estado de la compra (cabecera)
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados posibles de la orden de compra en su cabecera (por ejemplo: pendiente, recepcionada, anulada).
- **Funcionalidad:** Permite acotar el análisis a compras con un determinado estado a nivel de cabecera, afectando tablas y cálculos de compras del informe.

---

## Visual: Filtro — Año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario fiscal/temporal del modelo.
- **Funcionalidad:** Cambia el periodo temporal para todas las visualizaciones de la página; permite comparar años o seleccionar un año concreto para análisis.

---

## Visual: Filtro — Empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresa o razón social seleccionable dentro del grupo o dataset.
- **Funcionalidad:** Limita los datos a la empresa escogida, útil en entornos multiempresa para aislar compras, stock y facturación por entidad.

---

## Visual: Análisis ABC por artículo (facturación acumulada)
- **Tipo:** gráfico
- **Qué muestra:** Clasificación acumulada de facturación por artículo, mostrando el porcentaje acumulado de facturación y la clasificación ABC resultante.
- **Funcionalidad:** Identificar artículos estratégicos (A/B/C) según su contribución acumulada a la facturación; prioritizar gestión de compras y stock en artículos "A".

### Cálculo o lógica de la medida
- **Qué expresa:** El porcentaje acumulado de facturación por artículo y la asignación a la categoría A/B/C.
- **Lógica:** 
  1. Ordenar artículos por facturación descendente.
  2. Calcular facturación acumulada sobre el total.
  3. Derivar el porcentaje acumulado y asignar categorías según umbrales predefinidos (por ejemplo: A = top 70%, B = siguiente 20%, C = restante 10%).

---

## Visual: Detalle de artículo — familias, compras y stock
- **Tipo:** gráfico (tabla/matriz)
- **Qué muestra:** Información por artículo incluyendo familia a dos niveles, cantidad comprada en periodos comparativos, fecha de última compra, ubicación de almacén, stock actual y marca.
- **Funcionalidad:** Proporciona una vista operativa del artículo para decisiones de reposición, análisis de consumo por familia y control de inventario por almacén.

---

## Visual: Media de importe de compra por artículo — año anterior
- **Tipo:** KPI
- **Qué muestra:** Media del importe facturado por artículo en el año anterior.
- **Funcionalidad:** Permite comparar el coste medio histórico por artículo frente al año actual para detectar variaciones en precio o mix de compra.

### Cálculo o lógica de la medida
- **Qué expresa:** El valor medio pagado por artículo en compras realizadas durante el año anterior.
- **Lógica:** 
  1. Filtrar las líneas de compra al año anterior.
  2. Sumar importes de compra por artículo.
  3. Dividir por el número de registros o por unidades (según la definición del negocio) para obtener la media.

---

## Visual: Selector de artículo (nombre)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista desplegable de artículos por su nombre descriptivo.
- **Funcionalidad:** Elegir uno o varios artículos para filtrar el resto de las visualizaciones y focalizar el análisis.

---

## Visual: Media de importe de compra por artículo — año actual
- **Tipo:** KPI
- **Qué muestra:** Media del importe facturado por artículo en el año en curso.
- **Funcionalidad:** Comparar con la media del año anterior para monitorizar variaciones de coste por artículo y evaluar tendencias de precios.

### Cálculo o lógica de la medida
- **Qué expresa:** El valor medio pagado por artículo en compras del año actual.
- **Lógica:** 
  1. Filtrar las líneas de compra al año en curso.
  2. Sumar importes de compra por artículo.
  3. Dividir por el denominador aplicable (registros o unidades) para obtener la media.

---

## Visual: Toggle — Periodo acumulado (YTD)
- **Tipo:** selector (slicer)
- **Qué muestra:** Estado de acumulado hasta la fecha (YTD) para activar/desactivar cálculos acumulados del año.
- **Funcionalidad:** Cambiar entre valores acumulados hasta la fecha y valores por periodo concreto; afecta métricas acumuladas de facturación y compras.

---

## Visual: Selector de mes (nombre)
- **Tipo:** selector (slicer)
- **Qué muestra:** Meses del año por nombre (ej. Enero, Febrero).
- **Funcionalidad:** Filtrar el análisis por mes para ver tendencias mensuales o comparar meses concretos.

---

## Visual: Selector — Almacén
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de almacenes disponibles.
- **Funcionalidad:** Restringe las métricas de stock y movimientos de artículo al almacén seleccionado, útil para gestionar inventarios por ubicación.

---

## Visual: Filtro — Estado de la línea de compra
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados aplicables a las líneas de compra (por ejemplo: recibida, pendiente, anulada).
- **Funcionalidad:** Permite analizar datos a nivel de línea (diferente del estado de cabecera), útil para controles operativos y seguimiento de entregas parciales.

---

## Visual: Media de unidades compradas por artículo — año anterior
- **Tipo:** KPI
- **Qué muestra:** Promedio de unidades compradas por artículo durante el año anterior.
- **Funcionalidad:** Evaluar consumo histórico en unidades y detectar cambios en volumen de pedido respecto al año actual.

### Cálculo o lógica de la medida
- **Qué expresa:** La media de unidades adquiridas por artículo en el periodo del año anterior.
- **Lógica:** 
  1. Filtrar las compras al año anterior.
  2. Sumar unidades compradas por artículo.
  3. Dividir por el número de pedidos o por una unidad definitoria para obtener la media.

---

## Visual: Filtro — Proveedor
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores.
- **Funcionalidad:** Filtra todas las visualizaciones por proveedor seleccionado, permitiendo análisis por suministrador.

---

## Visual: Filtro — Empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Empleados implicados en el proceso (responsables de compras, comerciales, etc.).
- **Funcionalidad:** Permite segmentar datos por responsable para análisis de rendimiento o control interno.

---

## Visual: Facturación por artículo — año actual (compras)
- **Tipo:** gráfico
- **Qué muestra:** Importe facturado relacionado con compras por artículo durante el año actual.
- **Funcionalidad:** Comparar la contribución de cada artículo a la facturación de compras en el periodo actual; identificar artículos con mayor impacto en gasto.

---

## Visual: Media de unidades compradas por artículo — año actual
- **Tipo:** KPI
- **Qué muestra:** Promedio de unidades compradas por artículo en el año en curso.
- **Funcionalidad:** Monitorizar el volumen medio de compra actual y compararlo con periodos anteriores para detectar variaciones de demanda.

### Cálculo o lógica de la medida
- **Qué expresa:** La media de unidades adquiridas por artículo en el año actual.
- **Lógica:** 
  1. Filtrar las compras al año en curso.
  2. Sumar unidades por artículo.
  3. Normalizar dividiendo por el número de pedidos o por la unidad de análisis establecida.

---

## Visual: Unidades compradas actuales por artículo
- **Tipo:** gráfico
- **Qué muestra:** Cantidad de unidades compradas en el periodo actual por artículo.
- **Funcionalidad:** Visualizar volumen de compra por artículo en el periodo actual para ajustar reposiciones y planificar inventario.

---