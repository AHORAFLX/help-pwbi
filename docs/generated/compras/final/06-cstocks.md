---

## Visual: Evolución mensual de salidas de stock
- **Tipo:** gráfico (serie temporal por mes)
- **Qué muestra:** Volumen mensual de salidas de stock a lo largo del año, agrupado por *mes*.
- **Funcionalidad:** Permite analizar tendencias de consumo/salida de producto mes a mes para identificar picos estacionales, caídas o patrones recurrentes. Se utiliza como eje temporal para comparar periodos y detectar necesidades de reposición.

---

## Visual: Selector de proveedor
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores disponibles para filtrar el resto del informe.
- **Funcionalidad:** Filtra todas las visualizaciones del informe por proveedor seleccionado, útil para aislar movimientos, pedidos y valoración de stock relacionados con un proveedor concreto.

---

## Visual: Selector de estado de línea de compra
- **Tipo:** selector (slicer)
- **Qué muestra:** Estado de las líneas de compra (por ejemplo: pendiente, recepcionada, anulada).
- **Funcionalidad:** Permite filtrar movimientos y cantidades asociadas a líneas de compra según su estado operativo, facilitando el análisis de líneas abiertas o problemáticas.

---

## Visual: Selector de mes (nombre del mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de los meses para seleccionar periodos mensuales.
- **Funcionalidad:** Filtra todas las visualizaciones por mes seleccionado; se utiliza junto a la serie temporal para enfocarse en un mes concreto.

---

## Visual: Evolución mensual de entradas de stock
- **Tipo:** gráfico (serie temporal por mes)
- **Qué muestra:** Volumen mensual de entradas de stock, agrupado por *mes*.
- **Funcionalidad:** Permite analizar la recepción de mercancía a lo largo del tiempo para comprobar cadencias de suministro y comparar con las salidas de stock.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados responsables o implicados en movimientos o compras.
- **Funcionalidad:** Filtra el informe por empleado para atribuir movimientos o procesos operativos a responsables concretos (recepciones, pedidos, ajustes).

---

## Visual: Selector de estado de cabecera de compra
- **Tipo:** selector (slicer)
- **Qué muestra:** Estado de la cabecera del documento de compra (por ejemplo: abierto, cerrado, recibido).
- **Funcionalidad:** Permite filtrar por estados a nivel de cabecera para ver sólo órdenes en un estado concreto y su impacto en el stock.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el periodo histórico del sistema.
- **Funcionalidad:** Filtra todas las visualizaciones por año, permitiendo análisis interanuales o comparaciones por ejercicio.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o sociedades gestionadas en el sistema.
- **Funcionalidad:** Filtra todas las visualizaciones por empresa, obligatorio en entornos multiempresa para segmentar datos de stock y compras por entidad.

---

## Visual: Selector de almacén (global)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de almacenes disponibles.
- **Funcionalidad:** Filtra las visualizaciones por almacén seleccionado; sirve para aislar inventario, movimientos y valoración por ubicación física.

---

## Visual: Indicador YTD (año hasta la fecha)
- **Tipo:** KPI / selector
- **Qué muestra:** Indicador de selección o flag *Year To Date* que permite limitar cálculos al acumulado del año en curso.
- **Funcionalidad:** Activa o desactiva el modo acumulado YTD en medidas temporales, útil para comparar acumulados contra periodos anteriores.

---

## Visual: Detalle de artículos por almacén (stock y valoración)
- **Tipo:** tabla / gráfico tabular
- **Qué muestra:** Listado de artículos por almacén con las siguientes métricas agregadas: stock disponible, stock reservado, stock en pedido, fechas de última entrada y última salida, y valoración de stock según coste y precio (tanto actuales como medios).
- **Funcionalidad:** Sirve como vista operativa y de control patrimonial del inventario a nivel artículo-almacén. Permite:
  - Identificar artículos obsoletos o con baja rotación por la ausencia de últimas entradas/salidas.
  - Comprobar discrepancias entre stock físico y stock reservado/pedido.
  - Valorar el stock a coste y a precio para análisis contable y de margen.

### Cálculo o lógica de la medida
- **Qué expresa:** Agregaciones de cantidades y valoración económica del inventario por artículo y almacén.
- **Lógica:**
  1. *Stock total* = suma de las unidades físicas registradas en el almacén.
  2. *Stock reservado* = suma de unidades comprometidas para pedidos/ventas que no están disponibles para venta inmediata.
  3. *Stock en pedido* = suma de unidades pedidas a proveedores pendientes de recepción.
  4. *Stock disponible* = stock total menos stock reservado (representa la cantidad real disponible para servir pedidos).
  5. *Valoración a coste actual* = suma por artículo de (unidades en stock * coste unitario actual).
  6. *Valoración a coste medio* = suma por artículo de (unidades en stock * coste medio histórico).
  7. *Valoración a precio actual/medio* = análogo a las valoraciones por coste, pero usando los precios de venta actuales o medios.
  8. Las fechas de última entrada/salida se obtienen tomando el último registro de movimiento de entrada/salida por artículo y almacén.

---

## Visual: Historial de movimientos por artículo y almacén (movimiento y efecto)
- **Tipo:** tabla de movimientos (ledger)
- **Qué muestra:** Registro de movimientos de stock por fecha, tipo de movimiento y efecto (entrada/salida), con agregación de cantidades de compra cuando procede.
- **Funcionalidad:** Proporciona trazabilidad detallada de cada movimiento de inventario por artículo y almacén. Permite reconstruir el historial para auditoría, conciliación de inventario y análisis de la procedencia de variaciones de stock.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de cantidades asociadas a movimientos y su relación con compras.
- **Lógica:**
  1. Se agrupan los movimientos por fecha y tipo para mostrar el flujo cronológico.
  2. *Efecto* indica si el movimiento aumenta (entrada) o disminuye (salida) el stock.
  3. Cuando el movimiento está relacionado con una compra, se agrega la cantidad de compra asociada para contrastar recepción vs. cantidad facturada/pedida.
  4. Las cantidades presentadas son agregados por artículo/almacén y período seleccionado.

---

## Visual: Selector de artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos/productos disponibles para filtrar tablas y gráficos.
- **Funcionalidad:** Permite centrar el análisis en un artículo concreto, útil para investigar rotación, valoración y movimientos históricos de un SKU específico.

---

Notas operativas:
- Los selectores de *mes*, *año*, *YTD*, *empresa*, *almacén*, *proveedor*, *empleado*, *estado de línea* y *estado de cabecera* funcionan como filtros globales que condicionan las tablas de stock y el histórico de movimientos.
- No hay medidas DAX documentadas en el modelo proporcionado; las lógicas de cálculo anteriores se derivan de nombres funcionales de campos y del uso habitual en reporting de inventario.