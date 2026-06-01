## Página: C.STOCKS

Esta página ofrece control y análisis detallado del stock, sus movimientos históricos y desgloses por artículo, almacén, proveedor y estados de compra. Agrupa selectores temporales y maestros con tablas y gráficos que permiten analizar entradas, salidas, niveles y valoración de existencias.

---

## Visual: Salidas de stock por mes
- **Tipo:** gráfico
- **Qué muestra:** Volumen de salidas de stock agrupado por mes del calendario.
- **Funcionalidad:** Permite identificar patrones estacionales de salida de mercancía, comparar meses y detectar picos de consumo o ventas que impactan el inventario. Sirve para analizar tendencias y cruzarse con filtros de almacén, artículo o proveedor.

---

## Visual: Selector de proveedor
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores disponibles para filtrar el resto de visualizaciones.
- **Funcionalidad:** Filtra todas las visualizaciones de la página para mostrar datos de stock, movimientos y compras relacionados únicamente con el proveedor seleccionado. Facilita análisis por proveedor y trazabilidad de entradas.

---

## Visual: Selector de estado de línea de compra
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados posibles de las líneas de pedido (por ejemplo: pendiente, servido, parcialmente servido).
- **Funcionalidad:** Permite limitar el análisis a líneas de compra en un estado concreto, útil para revisar reservas pendientes, recepciones por completar o incidencias en líneas de pedido.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer)
- **Qué muestra:** Meses del calendario para filtrar temporalmente las visualizaciones.
- **Funcionalidad:** Acota el análisis a uno o varios meses concretos, afectando gráficos de entradas/salidas y tablas de movimientos y valoraciones.

---

## Visual: Entradas de stock por mes
- **Tipo:** gráfico
- **Qué muestra:** Volumen de entradas de stock agrupado por mes del calendario.
- **Funcionalidad:** Permite revisar la recepción de mercancía a lo largo del tiempo, verificar cumplimiento de aprovisionamiento y correlacionar con salidas para detectar desajustes entre compras y consumo.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados asociados a movimientos o procesos relacionados con stock.
- **Funcionalidad:** Filtra movimientos y registros por responsable o usuario, útil para auditorías, control de recepciones y asignación de responsabilidades en gestión de inventario.

---

## Visual: Selector de estado de cabecera de compra
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados de cabecera de pedido (por ejemplo: abierto, cerrado, cancelado).
- **Funcionalidad:** Permite analizar compras y su impacto en stock en función del estado global del pedido, diferenciando entre compras activas y finalizadas.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años del calendario para filtrar periodos anuales.
- **Funcionalidad:** Acota el análisis a un año concreto para comparar ejercicio a ejercicio y calcular métricas anuales de movimientos y valoración.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o entidades operativas disponibles en el modelo.
- **Funcionalidad:** Permite segmentar el análisis por empresa en entornos multiempresa, aislando datos de stock y compras por entidad.

---

## Visual: Selector de almacén (general)
- **Tipo:** selector (slicer)
- **Qué muestra:** Almacenes disponibles para filtrar el resto de la página.
- **Funcionalidad:** Filtra todas las visualizaciones para centrarlas en el almacén seleccionado, esencial para análisis por ubicación física y control de inventario por centro.

---

## Visual: Indicador Año hasta la fecha (YTD)
- **Tipo:** selector (slicer)
- **Qué muestra:** Activación del contexto año hasta la fecha para cálculos acumulados.
- **Funcionalidad:** Alterna el contexto temporal entre total y acumulado hasta la fecha del año activo, afectando comparaciones y totales en gráficos y tablas que admiten contexto YTD.

---

## Visual: Listado y valoración de artículos por almacén
- **Tipo:** gráfico (tabla matricial)
- **Qué muestra:** Desglose por almacén y artículo con fechas de última entrada/salida, cantidades de stock (total, reservado, en pedido, disponible) y valores de stock según coste y precio (actual y medio).
- **Funcionalidad:** Permite obtener el detalle operativo y económico del inventario a nivel artículo-almacén. Facilita la toma de decisiones sobre reaprovisionamiento, análisis de obsolescencia y valoración contable del inventario.

### Cálculo o lógica de la medida
- **Qué expresa:** Valores agregados y estado de existencias para cada artículo en cada almacén.
- **Lógica:**
  1. *Stock total* se presenta como la suma de existencias físicas disponibles por artículo en el almacén.
  2. *Stock reservado* es la suma de cantidades comprometidas por pedidos o reservas que no pueden ser dispuestas.
  3. *Stock en pedido* representa la suma de cantidades solicitadas en compras y pendientes de recepción.
  4. *Stock disponible* se calcula funcionalmente como stock físico menos stock reservado más stock en pedido cuando procede, mostrando la cantidad teórica utilizable.
  5. *Valoración por coste/medio y precio/medio* se expresa multiplicando las unidades de stock por los costes o precios correspondientes (coste actual, coste medio, precio actual, precio medio), resultando en una valoración económica del inventario.

---

## Visual: Movimientos históricos por artículo y almacén
- **Tipo:** gráfico (tabla o lista de movimientos)
- **Qué muestra:** Histórico de movimientos del stock por fecha de movimiento, tipo de movimiento y efecto (entrada/salida) junto con cantidades asociadas.
- **Funcionalidad:** Permite trazar la trazabilidad de entradas y salidas por artículo y almacén, analizar causas de variación de inventario, conciliar con compras y detectar movimientos anómalos.

### Cálculo o lógica de la medida
- **Qué expresa:** Agregación de cantidades por movimiento histórico vinculadas a la actividad operativa o de compras.
- **Lógica:**
  1. Los registros se ordenan por fecha de movimiento para mostrar la secuencia temporal.
  2. *Movimiento* indica la operación ejecutada (ej.: entrada por compra, salida por venta, ajuste).
  3. *Efecto* determina si el movimiento incrementa o decrementa el stock.
  4. Las cantidades reflejan la suma de unidades afectadas por cada movimiento registrado.

---

## Visual: Selector de artículo (búsqueda)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de artículos con capacidad de búsqueda por nombre o referencia.
- **Funcionalidad:** Filtra todas las tablas y gráficos para centrarse en uno o varios artículos concretos, facilitando análisis detallado por referencia.

---