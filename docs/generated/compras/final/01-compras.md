---

## Visual: Selector periodo — Año hasta la fecha (YTD)
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite activar el modo *Year To Date* (año hasta la fecha) para las métricas de compras.
- **Funcionalidad:** Filtra las medidas temporales del informe para considerar únicamente el periodo desde el inicio del año hasta la fecha de corte seleccionada. Afecta a gráficos y KPI que tengan contexto de tiempo.

### Cálculo o lógica de la medida
- **Qué expresa:** Restringe las métricas a los registros desde el 1 de enero del año seleccionado hasta la fecha final del periodo.
- **Lógica:**
  1. Determinar año seleccionado.
  2. Incluir todas las fechas desde 1 de enero de ese año hasta la fecha de referencia (hoy o fecha de selección).
  3. Aplicar ese filtro temporal a las medidas de facturación, unidades y medias.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados para filtrar el informe por responsable o comprador.
- **Funcionalidad:** Filtra todas las visualizaciones de la página para mostrar datos asociados al empleado seleccionado (por ejemplo, pedidos gestionados, facturación por proveedor gestionado por ese empleado).

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario de análisis.
- **Funcionalidad:** Establece el año analítico para todas las medidas temporales (año actual frente a año anterior, comparativos mensuales, YTD, etc.).

---

## Visual: Facturación por artículo (año actual)
- **Tipo:** gráfico (barras por artículo)
- **Qué muestra:** Facturación de compras para el año actual desglosada por artículo.
- **Funcionalidad:** Permite identificar los artículos con mayor gasto en compras durante el año en curso. Sirve para priorizar negociaciones con proveedores o revisar consumo por SKU.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe total de compras atribuido a cada artículo en el año seleccionado.
- **Lógica:**
  1. Filtrar transacciones por año igual al año seleccionado.
  2. Sumar importe de compra por cada artículo.
  3. Ordenar por importe descendente para destacar los mayores importes.

---

## Visual: Número de proveedores — comparativo año actual vs año anterior
- **Tipo:** KPI comparativo / tarjetas
- **Qué muestra:** Número de proveedores con actividad en el año actual frente al año anterior.
- **Funcionalidad:** Permite monitorizar la variación en la base de proveedores (alta/baja de proveedores activos) y detectar dependencia o diversificación de suministro.

### Cálculo o lógica de la medida
- **Qué expresa:** Cuenta de proveedores distintos con compras registradas en cada año.
- **Lógica:**
  1. Contar proveedores únicos con transacciones en el año seleccionado.
  2. Repetir el conteo para el año anterior.
  3. Calcular la diferencia absoluta y relativa para la comparación.

---

## Visual: Facturación por familia de artículo (nivel 1)
- **Tipo:** gráfico (barras por familia)
- **Qué muestra:** Facturación de compras por familias de producto de primer nivel para el año actual.
- **Funcionalidad:** Facilita el análisis por categorías, permitiendo detectar familias con mayor inversión y orientar decisiones de aprovisionamiento o renegociación.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes de compra agrupada por familia de producto.
- **Lógica:**
  1. Filtrar por año seleccionado.
  2. Agrupar por familia nivel 1.
  3. Sumar importes y presentar ordenado por contribución.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas / sociedades para seleccionar el ámbito legal / contable.
- **Funcionalidad:** Filtra el informe para trabajar por compañía, útil en entornos multi-empresa donde compras y proveedores son gestionados por distintas sociedades.

---

## Visual: Media de unidades compradas por artículo (año actual)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Media aritmética de unidades compradas por artículo durante el año actual.
- **Funcionalidad:** Indica el consumo medio por artículo, útil para planificación de stock y optimización de lotes de compra.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de unidades adquiridas por artículo en el periodo seleccionado.
- **Lógica:**
  1. Filtrar transacciones por año actual.
  2. Calcular el promedio de unidades por artículo (suma de unidades / número de artículos considerados).
  3. Presentar valor agregado o por artículo según el contexto del visual.

---

## Visual: Evolución mensual de facturación — Año actual vs Año anterior
- **Tipo:** gráfico de líneas (serie temporal comparativa)
- **Qué muestra:** Comparativa mes a mes de la facturación de compras del año actual frente al año anterior.
- **Funcionalidad:** Permite visualizar estacionalidad, comparar ritmo de compras interanual y detectar tendencias o desviaciones mensuales.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe mensual de compras para dos series temporales: año actual y año anterior.
- **Lógica:**
  1. Para año actual: agrupar por mes y sumar importes donde el año = seleccionado.
  2. Para año anterior: agrupar por mes y sumar importes donde el año = seleccionado - 1.
  3. Alinear meses para comparación directa (enero con enero, etc.), aplicar formato de eje por orden de mes.

---

## Visual: Unidades compradas — comparativo año anterior vs año actual
- **Tipo:** KPI comparativo / tarjetas
- **Qué muestra:** Total de unidades compradas en el año actual y en el año anterior.
- **Funcionalidad:** Evalúa la evolución en volumen de compras, identificando aumentos o reducciones en unidades adquiridas.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de unidades compradas por periodo anual.
- **Lógica:**
  1. Sumar unidades para el año seleccionado.
  2. Sumar unidades para el año anterior.
  3. Calcular variación absoluta y porcentual.

---

## Visual: Selector de artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos (SKU) para filtrar el resto de visualizaciones.
- **Funcionalidad:** Permite enfocar el análisis en uno o varios artículos concretos, afectando facturación, unidades, medias y proveedores relacionados.

---

## Visual: Selector de almacén
- **Tipo:** selector (slicer)
- **Qué muestra:** Almacenes disponibles para filtrar movimientos y compras por ubicación.
- **Funcionalidad:** Aisla el análisis de compras y stock por almacén; útil para ver consumo y reposiciones por ubicación logística.

---

## Visual: Estado de cabecera de pedidos
- **Tipo:** filtro / segmentador (slicer) o gráfico de estado
- **Qué muestra:** Estados generales de los pedidos (por ejemplo: confirmado, recibido, anulado).
- **Funcionalidad:** Filtra pedidos por su estado de cabecera para centrarse en pedidos activos, completados o con incidencias.

---

## Visual: Media de facturación por artículo (año actual)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Media de importe facturado por artículo en el año actual.
- **Funcionalidad:** Indica el ticket medio de compra por artículo, útil para análisis de coste por unidad y detección de artículos con coste medio elevado.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio del importe facturado por artículo en el periodo seleccionado.
- **Lógica:**
  1. Filtrar por año actual.
  2. Calcular importe total por artículo.
  3. Calcular la media de esos importes (o importe total / número de líneas/artículos según definición empresarial).

---

## Visual: Facturación por proveedor (año actual)
- **Tipo:** gráfico (barras por proveedor)
- **Qué muestra:** Facturación de compras en el año actual desglosada por proveedor.
- **Funcionalidad:** Identifica proveedores con mayor volumen de compra para priorizar negociaciones, análisis de dependencia o consolidación de compras.

---

## Visual: Estado de línea de pedidos
- **Tipo:** filtro / segmentador (slicer) o gráfico de estado
- **Qué muestra:** Estados a nivel de línea de pedido (por ejemplo: pendiente recepción, recibido parcial, cancelado).
- **Funcionalidad:** Filtra el detalle de líneas de pedido para analizar incidencias, recepciones pendientes y cumplimiento por línea.

---

## Visual: Pedidos pendientes
- **Tipo:** KPI / tarjeta o lista de control
- **Qué muestra:** Número o listado de pedidos que están pendientes de recepción o tramitación.
- **Funcionalidad:** Monitoriza el backlog de pedidos, permite priorizar recepciones y gestionar alertas operativas.

---

## Visual: Facturación total — comparativo año actual vs año anterior
- **Tipo:** KPI comparativo / tarjeta
- **Qué muestra:** Facturación total de compras del año actual frente al año anterior, con variación mostrada.
- **Funcionalidad:** Indicador principal para controlar la evolución del gasto en compras a nivel global.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe agregado de compras por año y la variación entre ambos periodos.
- **Lógica:**
  1. Sumar importes para el año seleccionado.
  2. Sumar importes para el año anterior.
  3. Calcular diferencia absoluta y porcentaje de cambio.

---

## Visual: Selector de proveedor (lista)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores disponibles para filtrar el análisis.
- **Funcionalidad:** Permite centrar el informe en uno o varios proveedores para analizar su facturación, unidades suministradas, estado de pedidos y medias asociadas.

---

## Visual: Selector de mes (nombre del mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Meses por nombre para filtrar periodos mensuales.
- **Funcionalidad:** Permite aislar un mes concreto para análisis puntual (por ejemplo, comparar solo marzo de diferentes años). Afecta a series temporales y KPI mensuales.