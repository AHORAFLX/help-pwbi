Esta página muestra el estado y la evolución del stock por artículo y almacén, junto con filtros para segmentar por periodo, proveedor, compras, empleado y empresa. Las visualizaciones combinan tablas detalladas y gráficos temporales de entradas y salidas, facilitando el análisis operativo y la valoración del inventario.

---

## Visual: Entradas mensuales de stock
- **Tipo:** gráfico (serie temporal)
- **Qué muestra:** Volumen de entradas de mercancía agrupado por mes.
- **Funcionalidad:** Permite analizar la estacionalidad y la tendencia de las entradas de stock a lo largo del año; sirve para identificar picos de recepción y planificar compras y capacidad logística.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de todas las unidades recibidas en el periodo seleccionado.
- **Lógica:**  
  1. Agrupa movimientos por mes.  
  2. Filtra por movimientos clasificados como *entrada*.  
  3. Suma la cantidad de entrada para cada mes.

---

## Visual: Salidas mensuales de stock
- **Tipo:** gráfico (serie temporal)
- **Qué muestra:** Volumen de salidas de mercancía agrupado por mes.
- **Funcionalidad:** Permite comparar la demanda (salidas) frente a las entradas, detectar tendencias de consumo y evaluar discrepancias entre recepción y expedición.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de todas las unidades salidas en el periodo seleccionado.
- **Lógica:**  
  1. Agrupa movimientos por mes.  
  2. Filtra por movimientos clasificados como *salida*.  
  3. Suma la cantidad de salida para cada mes.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de meses para seleccionar el periodo de análisis.
- **Funcionalidad:** Filtra el resto de visualizaciones de la página por el mes seleccionado, facilitando el análisis por periodo específico.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles en el calendario del modelo.
- **Funcionalidad:** Permite cambiar rápidamente el contexto temporal del informe a un año concreto, aplicándose como filtro a todas las visualizaciones de la página.

---

## Visual: Indicador YTD (Año hasta la fecha)
- **Tipo:** selector (slicer)
- **Qué muestra:** Opción para activar/desactivar la vista acumulada año a la fecha.
- **Funcionalidad:** Al activarlo, las métricas temporales muestran datos acumulados desde el inicio del año hasta la fecha seleccionada; útil para comparaciones YTD frente a periodos anteriores.

---

## Visual: Selector de proveedor
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores.
- **Funcionalidad:** Filtra las entradas, movimientos y valoraciones de stock por proveedor, permitiendo analizar contribución de cada proveedor al stock y a las reposiciones.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados.
- **Funcionalidad:** Filtra movimientos o líneas asociados a empleados concretos (por ejemplo, responsables de recepción o ajuste), útil para auditoría operacional.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas o sociedades del grupo.
- **Funcionalidad:** Permite segmentar el inventario por empresa, útil cuando el modelo contiene datos consolidados de varias entidades legales.

---

## Visual: Selector de almacén
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de almacenes disponibles.
- **Funcionalidad:** Filtra todas las visualizaciones por almacén, permitiendo ver el stock, movimientos y valoraciones específicos por ubicación física.

---

## Visual: Selector de artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos con búsqueda.
- **Funcionalidad:** Permite focalizar el análisis en uno o varios artículos concretos para ver su stock, movimientos y valoraciones históricas.

---

## Visual: Estado de líneas de compra
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados de las líneas de compra (por ejemplo: pendiente, recibido, anulado).
- **Funcionalidad:** Filtra los movimientos y los indicadores de stock por el estado de las líneas de compra, facilitando el seguimiento de recepciones pendientes y control de compras.

---

## Visual: Estado de cabecera de compra
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados de las cabeceras de compra (por ejemplo: abierto, cerrado).
- **Funcionalidad:** Filtra por el estado global del pedido para analizar solo compras activas o cerradas.

---

## Visual: Tabla de artículos por almacén (stock y valoración)
- **Tipo:** gráfico (tabla)
- **Qué muestra:** Listado detallado por artículo y almacén con: identificador y descripción del artículo, fechas de última entrada y última salida, stock total, stock reservado, stock en pedido, stock disponible y valoraciones del stock por coste y precio (actual y medio).
- **Funcionalidad:** Es la visual principal para gestión de inventario operativo: permite conocer la situación actual del stock por artículo y almacén, realizar control de disponibilidad, priorizar reposiciones y evaluar el valor económico del inventario.

### Cálculo o lógica de las columnas clave
- **Qué expresa:**  
  - *Stock total:* cantidad física registrada del artículo en el almacén.  
  - *Stock reservado:* unidades comprometidas para pedidos u otros procesos.  
  - *Stock en pedido:* unidades solicitadas a proveedores que aún no están en el almacén.  
  - *Stock disponible:* cantidad utilizable para venta/expedición (campo ya calculado en origen).  
  - *Valoración del stock:* valor económico agregado del inventario, calculado multiplicando las unidades por el coste o precio por unidad según la métrica.
- **Lógica:**  
  1. Sumar cantidades por artículo y almacén según el estado actual de stock.  
  2. Obtener las fechas de última entrada y salida por artículo.  
  3. Calcular valoraciones como la suma de (unidades × coste/precio unitario) usando el coste o precio correspondiente (actual o medio) para cada unidad.

---

## Visual: Historial de movimientos por artículo y almacén
- **Tipo:** gráfico (tabla)
- **Qué muestra:** Registro de movimientos históricos filtrado por artículo y almacén, con fecha del movimiento, tipo de movimiento, efecto (entrada/salida) y cantidad asociada, además de la cantidad procedente de compras cuando aplica.
- **Funcionalidad:** Permite auditar y revisar la trazabilidad de entradas y salidas por artículo, identificar ajustes, devoluciones o movimientos excepcionales y relacionar movimientos con cantidades de compra.

### Cálculo o lógica de la tabla de movimientos
- **Qué expresa:** Línea por línea del histórico de movimientos con su impacto en el inventario.
- **Lógica:**  
  1. Listado cronológico de movimientos.  
  2. Clasificación por tipo y efecto para distinguir entradas, salidas y ajustes.  
  3. Suma de cantidades asociadas a cada movimiento; en columnas adicionales se muestra la cantidad imputada a compras cuando exista relación.

---

## Visual: Listado rápido de artículos
- **Tipo:** gráfico (tabla)
- **Qué muestra:** Relación simple de artículos (identificador y descripción) para selección o consulta rápida.
- **Funcionalidad:** Sirve como referencia y facilita la navegación por el catálogo de artículos; se usa conjuntamente con los selectores para filtrar la página.

---