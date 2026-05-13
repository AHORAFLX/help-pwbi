### Resumen
Página destinada al análisis operativo y económico de las compras: filtrado por periodo, proveedor, artículo, familia, almacén, empleado y empresa. Incluye indicadores clave (facturación, unidades, proveedores, medias) y gráficos temporales y por dimensión para identificar evolución y concentración de compra.

---

## Visual: Selector de periodo acumulado (Calendario YTD)
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite seleccionar el periodo acumulado hasta la fecha (Year-To-Date) o periodos predefinidos relacionados con el calendario fiscal.
- **Funcionalidad:** Filtra todas las visualizaciones de la página para mostrar datos acumulados hasta la fecha seleccionada; útil para comparar YTD entre años o analizar evolución parcial del ejercicio.

---

## Visual: Selector de empleado responsable (Empleado)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados que intervienen en procesos de compra (responsables de pedidos, aprobaciones o compras).
- **Funcionalidad:** Filtra el resto de visualizaciones por empleado seleccionado para analizar actividad y métricas de compras por responsable.

---

## Visual: Selector de año (Año)
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario de la empresa.
- **Funcionalidad:** Cambia el contexto temporal de las métricas y gráficos (año actual, año anterior, comparativas anuales).

---

## Visual: Artículos por facturación (Artículo vs Facturación año actual)
- **Tipo:** gráfico (tabla o barras)
- **Qué muestra:** Ranking de artículos ordenado por facturación de compras en el año actual.
- **Funcionalidad:** Identifica los artículos con mayor volumen de compra en valor, permite detectar concentración de gasto por SKU y sirve de base para análisis de negociación con proveedores.
### Cálculo o lógica de la medida
- **Qué expresa:** Importe de las compras del artículo en el año en curso.
- **Lógica:**
  1. Filtrar líneas de compra por el año seleccionado.
  2. Sumar el importe neto de las líneas de compra por artículo.
  3. Ordenar y presentar por artículo con posibles top N o paginación.

---

## Visual: KPI comparativo de número de proveedores (Proveedores año actual vs año anterior)
- **Tipo:** KPI / tarjeta comparativa
- **Qué muestra:** Número de proveedores con movimiento de compras en el año actual frente al año anterior.
- **Funcionalidad:** Mide la evolución del parque de proveedores; facilita identificar si la base de proveedores se ha reducido o ampliado y su impacto en diversificación de suministro.
### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de proveedores únicos con al menos una operación de compra en cada periodo.
- **Lógica:**
  1. Contar proveedores distintos con movimientos en el año actual.
  2. Contar proveedores distintos con movimientos en el año anterior.
  3. Presentar ambos valores y, opcionalmente, el delta absoluto o relativo.

---

## Visual: Compras por familia de artículo (Familia nivel 1 vs Facturación año actual)
- **Tipo:** gráfico (barra apilada o column)
- **Qué muestra:** Distribución de la facturación de compras por familias de producto de primer nivel en el año actual.
- **Funcionalidad:** Ayuda a analizar la composición del gasto por categorías de producto, detectar familias que concentran coste y orientar políticas de compras por categoría.
### Cálculo o lógica de la medida
- **Qué expresa:** Suma de la facturación de compras por familia para el periodo seleccionado.
- **Lógica:**
  1. Agrupar líneas de compra por familia de artículo.
  2. Sumar importes por grupo filtrado por año o periodo activo.

---

## Visual: Selector de empresa (Empresa)
- **Tipo:** selector (slicer)
- **Qué muestra:** Entidades (empresas del grupo o centros de coste) vinculadas a las compras.
- **Funcionalidad:** Filtra datos por la empresa que realiza la compra, útil para informes por unidad legal o centro de responsabilidad.

---

## Visual: Media de unidades compradas por artículo (Promedio unidades por artículo, año actual)
- **Tipo:** KPI / medida agregada
- **Qué muestra:** Media de unidades compradas por artículo en el año actual.
- **Funcionalidad:** Indica el tamaño medio de pedido por SKU; sirve para optimizar lotes, logística y negociación por volumen.
### Cálculo o lógica de la medida
- **Qué expresa:** Promedio simple de unidades compradas por artículo en el periodo.
- **Lógica:**
  1. Para cada artículo, sumar las unidades compradas en el periodo.
  2. Calcular la media de esas sumas entre los artículos incluidos en el filtro.

---

## Visual: Evolución mensual de facturación (Meses vs Facturación año actual / año anterior)
- **Tipo:** gráfico (líneas)
- **Qué muestra:** Comparativa temporal mes a mes de la facturación de compras entre año actual y año anterior.
- **Funcionalidad:** Detecta estacionalidad, tendencias y desviaciones interanuales; permite analizar picos de compra y su alineación con necesidades operativas.
### Cálculo o lógica de la medida
- **Qué expresa:** Importe mensual de compras para cada año y mes.
- **Lógica:**
  1. Agrupar líneas de compra por mes del calendario.
  2. Sumar importes para año actual y año anterior por mes.
  3. Presentar series paralelas para facilitar comparación.

---

## Visual: Unidades compradas (Actual vs Anterior)
- **Tipo:** KPI / tarjetas comparativas
- **Qué muestra:** Total de unidades compradas en el periodo actual y en el periodo anterior.
- **Funcionalidad:** Permite evaluar la variación en volumen físico de compras, útil para control de consumo y planificación de inventario.
### Cálculo o lógica de la medida
- **Qué expresa:** Suma de unidades compradas en cada periodo.
- **Lógica:**
  1. Sumar unidades de todas las líneas de compra para el periodo activo.
  2. Repetir para el periodo equivalente anterior.
  3. Mostrar ambos valores y la variación.

---

## Visual: Selector de artículo (Artículo)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos/SKUs disponibles en compras.
- **Funcionalidad:** Filtra la página por artículo seleccionado para realizar análisis centrados en un producto concreto.

---

## Visual: Selector de almacén (Almacén)
- **Tipo:** selector (slicer)
- **Qué muestra:** Almacenes o ubicación de recepción asociados a las compras.
- **Funcionalidad:** Filtra datos por almacén de destino para analizar compras por ubicación física o centro logístico.

---

## Visual: Selector estado de cabecera de pedido (Estado cabecera)
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados generales del documento de compra (por ejemplo: confirmado, recibido, facturado, anulado).
- **Funcionalidad:** Permite segmentar el análisis entre pedidos abiertos, cerrados o anulados; facilita seguimiento de flujo de aprobación y recepción.

---

## Visual: Media de importe por artículo (Promedio importe de compra por artículo, año actual)
- **Tipo:** KPI / medida agregada
- **Qué muestra:** Valor medio facturado por artículo en el año actual.
- **Funcionalidad:** Evalúa precio medio de compra por SKU, utilizable para detectar desviaciones de precio o analizar impacto de descuentos y devoluciones.
### Cálculo o lógica de la medida
- **Qué expresa:** Importe medio de compra por artículo.
- **Lógica:**
  1. Calcular importe total de compras por artículo en el periodo.
  2. Dividir por el número de pedidos o por unidades según definición (por línea o por unidad).
  3. Mostrar el promedio resultante para el conjunto filtrado.

---

## Visual: Proveedores por facturación (Proveedor vs Facturación año actual)
- **Tipo:** gráfico (barra / ranking)
- **Qué muestra:** Facturación de compras desglosada por proveedor para el año actual.
- **Funcionalidad:** Identifica los principales proveedores por volumen de compra, facilita análisis de concentración de riesgo y oportunidades de negociación.
### Cálculo o lógica de la medida
- **Qué expresa:** Importe total de compras por proveedor en el periodo seleccionado.
- **Lógica:**
  1. Agrupar líneas de compra por proveedor.
  2. Sumar importes por proveedor filtrados por el año o periodo activo.
  3. Ordenar para mostrar top proveedores y permitir filtrado o drill-through.

---

## Visual: Selector de proveedor (Proveedor)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de proveedores disponibles en el registro de compras.
- **Funcionalidad:** Filtra la página por proveedor para analizar compras, entregas, tickets y condiciones asociadas a un proveedor concreto.

---

## Visual: Selector de mes (Nombre mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Meses del año (por nombre) para filtrar temporalmente los datos.
- **Funcionalidad:** Permite acotar el análisis a meses concretos sin cambiar el año; útil para comparativas intraanuales y revisiones mensuales.

---

## Visual: Estado de línea de pedido (Estado línea)
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados a nivel de línea de pedido (por ejemplo: pendiente, servido parcialmente, recibido, cancelado).
- **Funcionalidad:** Facilita el seguimiento operativo por línea: identificar líneas pendientes de recepción o con incidencias para gestionar compras y logística.

---

## Visual: Pedidos pendientes (Contador de pedidos pendientes)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número o importe de pedidos/pedidos-línea que aún están pendientes (no recibidos o no facturados).
- **Funcionalidad:** Indicador operativo para gestión de compras y atención a retrasos; sirve como lista de trabajo para equipos de aprovisionamiento.
### Cálculo o lógica de la medida
- **Qué expresa:** Total de pedidos o líneas de pedido en estado pendiente.
- **Lógica:**
  1. Filtrar pedidos/lineas por estados considerados "pendiente".
  2. Contar las referencias o sumar importe/uds según configuración.
  3. Mostrar valor resultante y, opcionalmente, desglose por proveedor o almacén.

---

## Visual: Comparativa facturación total (Facturación año anterior vs año actual)
- **Tipo:** KPI / tarjetas comparativas
- **Qué muestra:** Totales de facturación de compras del año actual y del año anterior.
- **Funcionalidad:** Mide la variación anual de gasto en compras para tomar decisiones de control presupuestario y negociación con proveedores.
### Cálculo o lógica de la medida
- **Qué expresa:** Suma total de importes de compra por periodo comparado.
- **Lógica:**
  1. Sumar importes para el periodo activo (año actual).
  2. Sumar importes para el periodo equivalente (año anterior).
  3. Calcular variación absoluta y/o porcentual para mostrar impacto.

---