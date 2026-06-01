## Página: C.ARTICULOS

### Descripción general
La página "C.ARTICULOS" centraliza el análisis por artículo integrando datos de compras, stock, proveedores y ventas acumuladas. Permite filtrar por dimensiones temporales, compañía, almacén, proveedor y estados de pedidos para identificar comportamiento de compra, niveles de stock y clasificación ABC de artículos respecto a la facturación.

---

## Visual: Lista de artículos por proveedor
- **Tipo:** Tabla / matriz
- **Qué muestra:** Relación entre proveedor y artículo, incluyendo identificador y nombre del artículo. Permite ver qué proveedor suministra cada artículo.
- **Funcionalidad:** Navegación y selección de artículos por proveedor; sirve como punto de partida para filtrar el resto de visualizaciones por proveedor o artículo seleccionado.

---

## Visual: Estado de la compra (cabecera)
- **Tipo:** Selector (slicer) / tarjeta de estado
- **Qué muestra:** Estado de la cabecera de los documentos de compra (por ejemplo: abierto, confirmado, recibido, facturado).
- **Funcionalidad:** Filtrado del informe por el estado global de los pedidos de compra para adaptar los análisis a pedidos pendientes, completados o facturados.

---

## Visual: Selector de año
- **Tipo:** Selector (slicer)
- **Qué muestra:** Años disponibles en el calendario fiscal/analítico.
- **Funcionalidad:** Cambia el contexto temporal del resto de visualizaciones (análisis por año, comparativas y medias por periodo).

---

## Visual: Selección de empresa
- **Tipo:** Selector (slicer)
- **Qué muestra:** Empresa o sociedad dentro del grupo.
- **Funcionalidad:** Permite aislar datos por empresa cuando el modelo contiene varias sociedades; esencial para comparativas interempresariales o consolidación.

---

## Visual: Rendimiento y clasificación por artículo
- **Tipo:** Tabla / matriz con medidas
- **Qué muestra:** Artículo con su facturación acumulada, aportación porcentual sobre la facturación y clasificación ABC de artículos según su contribución.
- **Funcionalidad:** Identificar artículos de alto impacto en facturación (A/B/C) y priorizar gestión de compras o stock según su contribución económica.

### Cálculo o lógica de la medida
- **Qué expresa:** Porcentaje de facturación acumulada del artículo respecto al total y clasificación ABC basada en esa aportación.
- **Lógica:**
  1. Calcular facturación acumulada de cada artículo en el periodo seleccionado.
  2. Calcular el total de facturación acumulada de todos los artículos.
  3. Determinar el porcentaje que representa cada artículo (facturación artículo / total).
  4. Ordenar artículos por aportación acumulada y asignar clasificación A/B/C según umbrales predefinidos (por ejemplo, A: top 70% acumulado, B: siguiente 20%, C: resto).

---

## Visual: Resumen de compras, stock y atributos por artículo
- **Tipo:** Tabla detallada
- **Qué muestra:** Información por artículo incluyendo familia, si fue comprado en el último año, fecha de última compra, cantidades compradas (varios periodos), almacén asociado, stock disponible y marca.
- **Funcionalidad:** Evaluación operativa del artículo para decisiones de reaprovisionamiento: detecta artículos sin compras recientes, niveles de stock y distribución por almacén.

### Cálculo o lógica de la medida
- **Qué expresa:** Indicador de compra en el último año y totales de cantidades compradas.
- **Lógica:**
  1. Comprado en último año: existencia de al menos una línea de compra con fecha dentro de los últimos 12 meses.
  2. Sumatorio de cantidades: agregación de unidades compradas por artículo en el periodo seleccionado.
  3. Stock por artículo: suma del stock actual en los almacenes relevantes asociados al artículo.

---

## Visual: Media de importe de compra por artículo (año anterior)
- **Tipo:** KPI / tarjeta o medida en tabla
- **Qué muestra:** Media del importe facturado por compra para cada artículo durante el año anterior.
- **Funcionalidad:** Permite comparar el coste medio de adquisición por artículo entre años y detectar variaciones de precio o condiciones de compra.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe medio facturado por artículo en el periodo año anterior.
- **Lógica:**
  1. Sumar el importe facturado de todas las compras del artículo en el año anterior.
  2. Dividir por el número de facturas o líneas de compra consideradas (según definición operativa: por factura → promedio por documento; por línea → promedio por línea).
  3. Aplicar filtros de empresa/almacén/estado si procede.

---

## Visual: Selector de artículo (búsqueda)
- **Tipo:** Selector (slicer) / cuadro de búsqueda
- **Qué muestra:** Lista o buscador de artículos por nombre.
- **Funcionalidad:** Permite seleccionar un artículo específico para contextualizar el resto de visualizaciones y profundizar en su histórico de compras, stock y ventas.

---

## Visual: Media de importe de compra por artículo (año actual)
- **Tipo:** KPI / tarjeta o medida en tabla
- **Qué muestra:** Media del importe facturado por compra para cada artículo en el año actual.
- **Funcionalidad:** Seguimiento en curso del coste medio de adquisición; comparativa directa con la media del año anterior para detectar desviaciones.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe medio facturado por artículo en el año actual.
- **Lógica:**
  1. Sumar importe facturado de compras del artículo en el año actual.
  2. Dividir por el número de facturas o líneas definidas como denominador.
  3. Considerar contexto YTD si el selector de periodo está activo.

---

## Visual: Indicador Año a la Fecha (YTD)
- **Tipo:** Selector / etiqueta informativa
- **Qué muestra:** Estado del filtro "Año a la fecha" (si el análisis está en acumulado hasta la fecha actual dentro del año).
- **Funcionalidad:** Permite alternar o visualizar si las medidas mostradas están calculadas en modo YTD; afecta a medias y acumulados.

---

## Visual: Selector de mes (nombre)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Meses del año por nombre (enero, febrero, ...).
- **Funcionalidad:** Filtrado por mes específico para análisis mensual; útil para tendencias intraanuales y comparativas entre meses.

---

## Visual: Selección de almacén
- **Tipo:** Selector (slicer)
- **Qué muestra:** Almacenes disponibles o ubicaciones logísticas.
- **Funcionalidad:** Filtra datos de stock y movimientos por almacén, permitiendo análisis de disponibilidad y rotación por ubicación.

---

## Visual: Estado de la línea de compra
- **Tipo:** Selector (slicer) / filtro
- **Qué muestra:** Estado por línea dentro de los documentos de compra (por ejemplo: en pedido, recibido parcial, recibido total, pendiente facturación).
- **Funcionalidad:** Permite afinar el análisis hasta el nivel de línea para identificar incidencias o líneas pendientes.

---

## Visual: Media de unidades compradas por artículo (año anterior)
- **Tipo:** KPI / medida en tabla
- **Qué muestra:** Promedio de unidades adquiridas por compra para cada artículo durante el año anterior.
- **Funcionalidad:** Evaluar cambios en volúmenes de pedido y ajustar políticas de stock o lotes de compra.

### Cálculo o lógica de la medida
- **Qué expresa:** Unidades promedio adquiridas por evento de compra en el año anterior.
- **Lógica:**
  1. Sumar las unidades compradas del artículo en el año anterior.
  2. Dividir por el número de eventos (facturas o líneas) considerados.
  3. Aplicar filtros de estado/empresa si procede.

---

## Visual: Selector de proveedor
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de proveedores.
- **Funcionalidad:** Filtra todas las visualizaciones para analizar compras, medias y rendimiento por proveedor concreto.

---

## Visual: Selector de empleado
- **Tipo:** Selector (slicer)
- **Qué muestra:** Empleados vinculados a procesos de compra (responsables, compradores).
- **Funcionalidad:** Permite analizar compras y rendimiento por responsable, útil para control operativo y responsabilidad de pedidos.

---

## Visual: Facturación de compras por artículo (año actual)
- **Tipo:** Gráfico / tabla
- **Qué muestra:** Importe facturado de compras por artículo correspondiente al año actual.
- **Funcionalidad:** Identificar artículos con mayor gasto de compra en el año en curso y comparar con periodos anteriores.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe facturado de compras por artículo en el año actual.
- **Lógica:**
  1. Agregar importe facturado de todas las compras del artículo dentro del año actual.
  2. Aplicar los filtros de compañía/almacén/estado seleccionados.

---

## Visual: Media de unidades de compra por artículo (año actual)
- **Tipo:** KPI / medida en tabla
- **Qué muestra:** Promedio de unidades adquiridas por evento de compra para cada artículo en el año actual.
- **Funcionalidad:** Seguimiento de la cantidad promedio pedida por artículo durante el periodo en curso; ayuda a detectar cambios de conducta de pedido.

### Cálculo o lógica de la medida
- **Qué expresa:** Unidades promedio por pedido/linea del artículo en el año actual.
- **Lógica:**
  1. Sumar unidades compradas del artículo en el año actual.
  2. Dividir por el número de eventos (facturas/lineas) en ese periodo.
  3. Respetar filtros de estado/empresa/almacén aplicados.

---

## Visual: Unidades compradas actuales por artículo
- **Tipo:** Tabla / gráfico de barras
- **Qué muestra:** Unidades compradas del artículo en el periodo actual seleccionado (ej. año o YTD).
- **Funcionalidad:** Medir volumen de compra reciente para cada artículo; sirve para cálculo de rotación y planificación de reaprovisionamiento.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de unidades compradas del artículo en el periodo activo.
- **Lógica:**
  1. Agregar todas las unidades registradas en líneas de compra para el periodo.
  2. Aplicar filtros de periodo, empresa y estado según selección.

---

(fin de la documentación para la página C.ARTICULOS)