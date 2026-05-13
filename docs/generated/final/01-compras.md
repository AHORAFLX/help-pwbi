## Visual: Selector YTD (Periodo acumulado, Year-to-Date)
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite alternar la vista entre periodo acumulado del año (YTD) y vista por años completos según la dimensión de calendario.
- **Funcionalidad:** Filtra todos los elementos del informe para mostrar medidas en modalidad acumulada desde el inicio del año hasta la fecha seleccionada. Se usa para comparar resultados YTD frente a valores por año o mes.

---

## Visual: Selector Año (Año del calendario)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años del calendario disponibles para filtrar el informe.
- **Funcionalidad:** Establece el año que se aplica a todas las métricas y visualizaciones del informe (año actual, año anterior, tendencias mensuales). Seleccionar un año actualiza automáticamente los KPIs y gráficos comparativos.

---

## Visual: Selector Mes (Meses del año)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de los meses del calendario.
- **Funcionalidad:** Filtra el análisis por mes(s) concreto(s). Se utiliza para ver la distribución mensual de la facturación y unidades compradas, tanto en año actual como en año anterior.

---

## Visual: Selector Empresa (Empresa)
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas disponibles en el modelo.
- **Funcionalidad:** Acota todos los datos de compras al ámbito de la empresa seleccionada. Útil para análisis por unidad de negocio o centro legal.

---

## Visual: Selector Empleado (Responsable / Comprador)
- **Tipo:** selector (slicer)
- **Qué muestra:** Empleados / responsables asociados a las compras.
- **Funcionalidad:** Filtra las compras por responsable, permitiendo analizar performance de compra por persona o equipo.

---

## Visual: Selector Almacén (Lugar de recepción)
- **Tipo:** selector (slicer)
- **Qué muestra:** Almacenes o centros logísticos donde se reciben las compras.
- **Funcionalidad:** Permite segmentar análisis por ubicación física de recepción y evaluar consumo por almacén.

---

## Visual: Selector Proveedor (Proveedor)
- **Tipo:** selector (slicer)
- **Qué muestra:** Proveedores del catálogo.
- **Funcionalidad:** Filtra todas las métricas para un proveedor concreto. Se utiliza para evaluar volumen de compra, unidades y media por proveedor y contrastar su comportamiento frente al resto.

---

## Visual: Selector Artículo (Artículo)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos (SKU).
- **Funcionalidad:** Permite focalizar análisis en uno o varios artículos específicos para ver su aportación en facturación, unidades y medias de compra.

---

## Visual: Selector Familia (Familia de artículos nivel 1)
- **Tipo:** selector (slicer)
- **Qué muestra:** Agrupación de artículos por familia de nivel 1.
- **Funcionalidad:** Facilita el análisis por categoría de producto, identificando familias con mayor gasto o mayor volumen comprado.

---

## Visual: Indicador — Facturación del año actual (Compras)
- **Tipo:** KPI
- **Qué muestra:** Importe total facturado en compras durante el año seleccionado (año actual).
- **Funcionalidad:** Mide el volumen económico de compras en el año en curso. Sirve como métrica principal para seguimiento presupuestario y control de gasto.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de los importes de facturas de compra para el año en filtro.
- **Lógica:**
  1. Filtrar registros de compras por el año seleccionado en el calendario.
  2. Agregar el importe neto de las facturas (total de compras).
  3. Si se aplica YTD, sumar solo desde inicio de año hasta la fecha seleccionada.

---

## Visual: Indicador — Facturación del año anterior (Compras)
- **Tipo:** KPI
- **Qué muestra:** Importe total facturado en compras durante el año anterior al seleccionado.
- **Funcionalidad:** Sirve para comparar evolución interanual del gasto en compras y calcular variaciones porcentuales frente al año actual.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes de facturas de compra para el año inmediatamente anterior.
- **Lógica:**
  1. Determinar el año anterior al seleccionado en el calendario.
  2. Agregar el importe neto de facturas de ese año.
  3. Permite calcular variación absoluta y relativa frente al año actual.

---

## Visual: Gráfico mensual comparativo (Facturación: año actual vs año anterior)
- **Tipo:** gráfico (columnas o líneas comparativas)
- **Qué muestra:** Evolución mes a mes de la facturación de compras para el año actual y el año anterior.
- **Funcionalidad:** Visualiza estacionalidad y tendencias mensuales, facilitando la identificación de picos, descensos y cambios de patrón entre años.

### Cálculo o lógica de las medidas
- **Qué expresan:** Series temporales de facturación para año actual y año anterior.
- **Lógica:**
  1. Para cada mes, sumar importes de facturación filtrados por año actual y por año anterior.
  2. Presentar ambas series en el mismo eje para comparación directa.

---

## Visual: Top artículos por facturación (Artículo vs Facturación año actual)
- **Tipo:** gráfico (barras / tabla)
- **Qué muestra:** Listado o ranking de artículos ordenado por facturación en el año actual.
- **Funcionalidad:** Identifica los artículos que concentran mayor gasto en compras; útil para negociaciones con proveedores y priorización de gestión de stock.

---

## Visual: Participación por familia (Facturación por familia nivel 1)
- **Tipo:** gráfico (barras / donut)
- **Qué muestra:** Distribución de la facturación del año actual por familia de producto de nivel 1.
- **Funcionalidad:** Permite analizar qué familias consumen más presupuesto de compra y orientar decisiones de compra centralizada o renegociación por familia.

---

## Visual: Top proveedores por facturación (Proveedor vs Facturación año actual)
- **Tipo:** gráfico (barras / tabla)
- **Qué muestra:** Ranking de proveedores según su facturación en el año actual.
- **Funcionalidad:** Identifica proveedores clave por volumen de compras y soporta análisis de dependencia y estrategia de sourcing.

---

## Visual: Indicador — Número de proveedores (Año actual vs año anterior)
- **Tipo:** KPI comparativo
- **Qué muestra:** Número de proveedores con operaciones en el año actual y en el año anterior.
- **Funcionalidad:** Indica cambios en la base de proveedores (expansión o concentración). Es útil para analizar diversificación de suministro.

### Cálculo o lógica de las medidas
- **Qué expresan:** Conteo de proveedores distintos con actividad de compra por año.
- **Lógica:**
  1. Contar proveedores únicos que registran compras en el año seleccionado.
  2. Repetir el conteo para el año anterior para permitir comparación.

---

## Visual: Indicador — Unidades compradas (Actual vs Anterior)
- **Tipo:** KPI comparativo
- **Qué muestra:** Total de unidades compradas en el periodo actual y en el anterior.
- **Funcionalidad:** Mide volumen físico de compras y permite analizar variaciones de demanda o consumo entre periodos.

### Cálculo o lógica de las medidas
- **Qué expresan:** Suma de las unidades físicas compradas por periodo.
- **Lógica:**
  1. Sumar la cantidad de unidades en líneas de compra para el periodo seleccionado.
  2. Realizar la misma agregación para el periodo de comparación (año anterior).

---

## Visual: Media de unidades por artículo (Media de compra en unidades por artículo, año actual)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Media de unidades compradas por artículo en el año actual.
- **Funcionalidad:** Indica tamaño medio de pedido por artículo y ayuda a identificar artículos con pedidos recurrentemente grandes o pequeños.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de unidades compradas por artículo durante el periodo.
- **Lógica:**
  1. Para cada artículo, calcular el total de unidades compradas en el periodo.
  2. Calcular la media de esos totales entre los artículos considerados (puede ser media simple o ponderada según definición del informe).

---

## Visual: Media de importe por factura por artículo (Media del importe facturado por artículo)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Media del importe facturado por artículo en el año actual.
- **Funcionalidad:** Mide el importe promedio que representa cada artículo por factura; útil para análisis de margen por artículo y control de coste unitario.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio del importe de compra asociado a cada artículo en el periodo.
- **Lógica:**
  1. Para cada artículo, sumar el importe facturado asociado.
  2. Calcular la media de esos importes entre los artículos seleccionados.

---

## Visual: Pedidos pendientes
- **Tipo:** KPI / indicador operativo
- **Qué muestra:** Número o importe de pedidos de compra que permanecen pendientes (no recepcionados o no facturados según la definición de estado).
- **Funcionalidad:** Indicador operativo para gestión de aprovisionamiento y cuellos de botella. Permite priorizar acciones sobre pedidos sin cierre.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo o suma de pedidos con estado "pendiente".
- **Lógica:**
  1. Filtrar líneas o cabeceras de compra cuyo estado sea considerado pendiente.
  2. Contar pedidos únicos o sumar su importe/uds según la métrica elegida.

---

## Visual: Estado de cabecera (Estado de la orden de compra)
- **Tipo:** selector / gráfico categórico
- **Qué muestra:** Distribución de las órdenes de compra por estado de cabecera (ej. pendiente, recepcionada, facturada, anulada).
- **Funcionalidad:** Permite filtrar y segmentar el informe según el estado global de la orden, facilitando la gestión de workflow de compras.

---

## Visual: Estado de línea (Estado por línea de pedido)
- **Tipo:** selector / gráfico categórico
- **Qué muestra:** Distribución por estado de cada línea de pedido (ej. pendiente recepción, parcial, completa).
- **Funcionalidad:** Permite analizar el detalle operativo a nivel de línea para identificar incidencias o retrasos en entregas parciales.

---

## Visual: Tabla de artículos (Catálogo de artículos)
- **Tipo:** tabla
- **Qué muestra:** Listado de artículos con información descriptiva que sirve como referencia para selección y análisis.
- **Funcionalidad:** Utilizada como referencia y para seleccionar artículos concretos; interactúa con el resto de visualizaciones para filtrar métricas por artículo.

---

## Visual: Tabla de proveedores (Catálogo de proveedores)
- **Tipo:** tabla
- **Qué muestra:** Listado de proveedores con datos básicos.
- **Funcionalidad:** Sirve como panel de selección y navegación; seleccionar un proveedor filtra las métricas relacionadas con compras.

---

## Visual: Comparador Facturación (Facturación año actual vs año anterior)
- **Tipo:** KPI / tarjeta comparativa
- **Qué muestra:** Valor del año actual y del anterior junto con la diferencia absoluta o porcentual.
- **Funcionalidad:** Mide la variación interanual de la facturación de compras en un vistazo, facilitando la evaluación de tendencias y el impacto de decisiones de compra.

---