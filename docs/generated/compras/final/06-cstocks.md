## Visual: Salidas de stock por mes
- **Tipo:** gráfico
- **Qué muestra:** Volumen de salidas de stock agrupado por mes cronológico.
- **Funcionalidad:** Permite analizar la evolución mensual de las salidas de inventario para identificar picos de consumo, estacionalidad y tendencias. Sirve como eje temporal para comparar con entradas y valorar ritmo de rotación.

---

## Visual: Selector de proveedor
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores para filtrar el resto del informe.
- **Funcionalidad:** Filtra todas las visualizaciones del informe por proveedor seleccionado, facilitando análisis de stock y movimientos por proveedor y permitiendo localizar rápidamente artículos y adquisiciones asociadas.

---

## Visual: Selector de estado de línea de compra
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados de la línea de compra (por ejemplo: pendiente, recibido, cancelado).
- **Funcionalidad:** Filtra las visualizaciones relacionadas con compras y movimientos de stock por el estado de cada línea, útil para aislar partidas pendientes de entrada o verificar líneas ya servidas.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer) / eje temporal
- **Qué muestra:** Meses del calendario para filtrar o servir como eje temporal.
- **Funcionalidad:** Permite acotar el análisis a meses concretos; se usa conjuntamente con los gráficos de entradas y salidas para comparar periodos concretos.

---

## Visual: Entradas de stock por mes
- **Tipo:** gráfico
- **Qué muestra:** Volumen de entradas de stock agrupado por mes cronológico.
- **Funcionalidad:** Muestra la evolución mensual de las recepciones de mercancía. Es clave para detectar variaciones en aprovisionamiento y para comparar con las salidas y con compras realizadas.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados vinculados a movimientos o procesos de gestión de stock.
- **Funcionalidad:** Filtra movimientos y registros por empleado responsable, útil para auditoría de operaciones y revisión de actividades por usuario.

---

## Visual: Selector de estado de cabecera de compra
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados de la cabecera de compra (por ejemplo: borrador, confirmado, cerrado).
- **Funcionalidad:** Permite filtrar por estado global de la compra, ayudando a distinguir entre pedidos gestionados y pedidos en proceso.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años del calendario disponibles en el modelo.
- **Funcionalidad:** Restringe el análisis a un año concreto para comparar periodos anuales o para activar cálculos YTD y comparativas anuales.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o entidades del grupo para segmentar datos.
- **Funcionalidad:** Filtra todo el informe por la empresa seleccionada, permitiendo análisis por unidad legal o por área de negocio.

---

## Visual: Selector de almacén
- **Tipo:** selector (slicer)
- **Qué muestra:** Almacenes disponibles en el sistema.
- **Funcionalidad:** Filtra los datos de stock, movimientos y valoraciones por almacén seleccionado, imprescindible para análisis por ubicación física o centro logístico.

---

## Visual: Indicador YTD (Año hasta la fecha)
- **Tipo:** KPI / selector
- **Qué muestra:** Indicador Year-to-Date del periodo activo (utilizado para activar o mostrar acumulados hasta la fecha).
- **Funcionalidad:** Permite alternar o visualizar datos acumulados desde inicio de año hasta la fecha actual del filtro, facilitando comparaciones acumuladas y metas anuales.

---

## Visual: Detalle de stock por artículo y almacén
- **Tipo:** tabla detallada
- **Qué muestra:** Para cada artículo en cada almacén muestra:
  - Cantidad total en stock.
  - Cantidad reservada.
  - Cantidad en pedido.
  - Cantidad disponible para venta.
  - Valoración del stock por coste actual y coste medio.
  - Valoración del stock por precio actual y precio medio.
  - Fechas de última entrada y última salida.
- **Funcionalidad:** Proporciona la vista operativa principal para gestión de inventario y valoración económica. Facilita decisiones de reposición, control de stock comprometido y análisis de impacto económico del inventario por artículo y por ubicación.

### Cálculo o lógica de la medida
- **Qué expresa:**
  - *Stock* expresa la cantidad física total en el almacén para el artículo.
  - *Stock reservado* expresa la cantidad comprometida para pedidos o producción.
  - *Stock pedido* expresa la cantidad solicitada a proveedores pendiente de recepción.
  - *Stock disponible* expresa la cantidad utilizable para venta/producción (stock menos reservado, ajustado por pedidos según política).
  - *Valoraciones* expresan la valoración económica del inventario multiplicando unidades por los diferentes costes o precios indicados (coste actual, coste medio, precio actual, precio medio).
- **Lógica:**
  1. Se agregan las cantidades por artículo y almacén sumando las existencias registradas.
  2. El stock reservado se suma por las reservas activas asociadas al artículo.
  3. El stock pedido suma las líneas de compra pendientes vinculadas al artículo.
  4. La disponibilidad se calcula a nivel de presentación como: disponibilidad = stock - stock reservado (+/- tratamiento de stock pedido según política operativa).
  5. Las valoraciones se calculan multiplicando las unidades relevantes por el coste o precio unitario correspondiente y sumando por artículo/almacén.

---

## Visual: Historial de movimientos y compras por artículo y almacén
- **Tipo:** tabla de movimientos / ledger
- **Qué muestra:** Registro histórico de movimientos de stock por fecha, indicando tipo de movimiento, efecto (entrada/salida) y la cantidad asociada; incluye la cantidad de compra asociada cuando procede.
- **Funcionalidad:** Permite trazar el origen y destino de las variaciones de inventario a nivel de artículo y almacén. Es la herramienta principal para auditoría de movimientos, conciliación entre compras y entradas físicas y análisis de origen de salidas.

### Cálculo o lógica de la medida
- **Qué expresa:**
  - Cada fila expresa un evento de movimiento con fecha, tipo y efecto sobre el stock, y la cantidad de compra asociada cuando corresponde.
- **Lógica:**
  1. Se ordenan los movimientos por fecha dentro del contexto de artículo y almacén.
  2. El *efecto* categoriza el movimiento como entrada (+) o salida (−) sobre el stock.
  3. Para movimientos vinculados a compras, se agrega la cantidad remitida por la compra para facilitar la reconciliación.
  4. Las cantidades se agregan por agrupación de las mismas claves (fecha, tipo, artículo, almacén) cuando procede.

---

## Visual: Selector de artículo (búsqueda)
- **Tipo:** selector (slicer) / buscador
- **Qué muestra:** Listado o buscador de artículos para filtrar por producto.
- **Funcionalidad:** Filtra todas las visualizaciones por artículo seleccionado, permitiendo focalizar análisis de stock, movimientos históricos y valoraciones a nivel de producto concreto.