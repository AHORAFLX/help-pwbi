### Descripción general
La página C.STOCKS ofrece un control y análisis operativo del stock por empresa, almacén, artículo y periodo temporal. Incluye selectores para contexto (empresa, almacén, proveedor, empleado, año, mes, estados de compra) y visualizaciones de movimientos históricos (entradas y salidas) y un detalle del inventario con valoraciones y estados (stock, reservado, en pedido, disponible).

---

## Visual: Evolución mensual de salidas de stock
- **Tipo:** gráfico temporal (series por mes)
- **Qué muestra:** Cantidad de salidas de stock agregadas por mes.
- **Funcionalidad:** Permite analizar tendencias de consumo/salida de mercancía a lo largo del año o de periodos seleccionados. Sirve para identificar meses con mayor rotación o picos de salida que puedan requerir aprovisionamiento.

### Interacción
- Filtrable por los selectores de empresa, almacén, artículo y proveedor. Un único filtro aplicado en la visual limita el periodo o la serie mostrada.

---

## Visual: Selector de proveedor
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Lista de proveedores disponibles en el sistema.
- **Funcionalidad:** Filtra todas las visualizaciones de la página por proveedor seleccionado para analizar entradas/salidas, compras y stock relacionadas con ese proveedor concreto.

---

## Visual: Estado de línea de compras
- **Tipo:** selector / filtro categórico
- **Qué muestra:** Estados de las líneas de pedido (por ejemplo: pendiente, recibido, en tránsito).
- **Funcionalidad:** Permite segmentar el análisis de stock según el estado de las líneas de compra, facilitando identificar material comprometido pero no recibido o líneas anuladas.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer) de periodo mensual
- **Qué muestra:** Meses del calendario disponibles para filtrado.
- **Funcionalidad:** Restringe las visualizaciones temporales y los movimientos a un mes concreto o a varios meses seleccionados para análisis puntual.

---

## Visual: Evolución mensual de entradas de stock
- **Tipo:** gráfico temporal (series por mes)
- **Qué muestra:** Cantidad de entradas de stock agregadas por mes.
- **Funcionalidad:** Permite analizar el aprovisionamiento y recepción de mercancía por mes, identificar patrones de entrega y comparar con las salidas para detectar desajustes de inventario.

### Interacción
- Dispone de un filtro aplicado que controla el periodo o la serie mostrada. Se usa junto al selector de proveedor, almacén y año.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Empleados responsables o usuarios vinculados a movimientos y operaciones de stock.
- **Funcionalidad:** Filtra movimientos y registros de stock por empleado para revisiones de operativa y trazabilidad.

---

## Visual: Estado de cabecera de compras
- **Tipo:** selector / filtro categórico
- **Qué muestra:** Estados de las cabeceras de pedido (por ejemplo: abierto, cerrado, cancelado).
- **Funcionalidad:** Útil para filtrar análisis de stock y compras en función del estado global del pedido, facilitando la gestión de inventario ligado a órdenes activas o completadas.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario.
- **Funcionalidad:** Cambia el contexto temporal de las visualizaciones, permitiendo comparar años o centrar el análisis en un ejercicio concreto.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o sociedades gestionadas en el modelo.
- **Funcionalidad:** Filtra todo el contenido de la página por la entidad legal correspondiente para análisis por compañía.

---

## Visual: Selector de almacén (general)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de almacenes físicos o ubicaciones de stock.
- **Funcionalidad:** Filtra el detalle de inventario y los movimientos por almacén, permitiendo ver stocks, reservas y movimientos a nivel de ubicación.

---

## Visual: Indicador Year-to-Date (YTD)
- **Tipo:** KPI / selector temporal
- **Qué muestra:** Indicador que marca el acumulado del año en curso (YTD) aplicado a métricas de stock o movimientos.
- **Funcionalidad:** Permite activar/desactivar o visualizar fácilmente el alcance año a fecha en las visualizaciones temporales para comparativas YTD frente a periodos completos.

---

## Visual: Detalle por artículo y almacén (inventario y valoración)
- **Tipo:** tabla detallada
- **Qué muestra:** Para cada combinación de almacén y artículo, muestra:
  - Identificador y descripción del artículo.
  - Fecha de última entrada y última salida.
  - Stock total, stock reservado, stock en pedido, stock disponible.
  - Valoración del stock (valoración a coste actual, coste medio y precio actual/medio).
- **Funcionalidad:** Es el catálogo operativo de inventario por almacén. Sirve para auditoría de existencias, cálculo de necesidades de compra, evaluación de obsolescencia y valor económico del stock.

### Cálculo o lógica de la medida
- **Qué expresa:**
  - *Stock total:* cantidad física registrada en el almacén.
  - *Stock reservado:* cantidades comprometidas para pedidos u objetivos.
  - *Stock en pedido:* cantidades solicitadas y pendientes de recepción.
  - *Stock disponible:* stock utilizable = stock total − stock reservado (puede excluir pedidos).
  - *Valoraciones:* valor económico del stock calculado con distintos criterios (coste actual, coste medio, precio actual/medio).
- **Lógica:**
  1. Las cantidades se presentan como agregados por artículo dentro del almacén seleccionado.
  2. El stock disponible se deriva restando reservas al stock total.
  3. Las valoraciones multiplican las unidades por el coste o precio correspondiente (coste actual o coste medio según la columna).
  4. Fechas de última entrada/salida se extraen del histórico de movimientos para identificar recencia.

---

## Visual: Histórico de movimientos por artículo y almacén
- **Tipo:** tabla de movimientos / ledger
- **Qué muestra:** Listado de movimientos históricos por fecha, indicando:
  - Fecha del movimiento.
  - Tipo de movimiento (entrada/salida/transferencia).
  - Efecto (positivo/negativo sobre stock).
  - Cantidad ligada a compras u otras fuentes (suma de cantidad de compra cuando proceda).
- **Funcionalidad:** Permite trazar la trazabilidad de inventario por artículo y almacén. Es útil para conciliaciones, investigación de variaciones de stock y análisis de causas de movimientos (recepciones, ventas, ajustes).

### Cálculo o lógica de la medida
- **Qué expresa:** Volúmenes movidos y su impacto neto en el inventario en el periodo seleccionado.
- **Lógica:**
  1. Cada registro representa un movimiento con su fecha y tipo.
  2. El *efecto* indica si el movimiento incrementa o decrementa el stock.
  3. Las cantidades asociadas a compras se agregan para mostrar la relación entre pedidos y recepciones.
  4. Las sumas totales por artículo/periodo permiten calcular saldos intermedios.

---

## Visual: Selector de artículo
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Artículos disponibles en el catálogo.
- **Funcionalidad:** Permite filtrar las tablas y gráficos por artículo concreto para analizar su stock, movimientos y valoraciones.

---