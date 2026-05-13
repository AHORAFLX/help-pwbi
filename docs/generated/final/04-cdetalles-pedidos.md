## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados para filtrar el contenido del informe por la persona responsable o vinculada al pedido.
- **Funcionalidad:** Permite limitar el detalle de pedidos a los registros asociados a uno o varios empleados seleccionados. Afecta a todas las visualizaciones dependientes del contexto de empleado.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas clientes o entidades comerciales para filtrar los pedidos.
- **Funcionalidad:** Restringe el detalle mostrado al ámbito de la empresa seleccionada. Es el control principal para segmentar los pedidos por entidad comercial.

---

## Visual: Selector de artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Catálogo de artículos/productos para filtrar las líneas de pedido por referencia de producto.
- **Funcionalidad:** Filtra las líneas de pedido para mostrar únicamente aquellas que contienen el artículo seleccionado. Facilita el análisis por referencia de producto.

---

## Visual: Filtro estado de cabecera del pedido
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados posibles de la cabecera del pedido (por ejemplo: abierto, cerrado, cancelado).
- **Funcionalidad:** Permite centrar el análisis en pedidos con un estado específico a nivel de documento. Útil para separar pedidos pendientes de los finalizados.

---

## Visual: Filtro estado de línea
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados posibles a nivel de línea de pedido (por ejemplo: pendiente, servido, devuelto).
- **Funcionalidad:** Filtra las líneas de pedido según su estado operativo, facilitando el control de incidencias o seguimiento de albaranes y facturación asociada a cada línea.

---

## Visual: Selector de proveedor
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores vinculados a los pedidos.
- **Funcionalidad:** Restringe el detalle a pedidos o líneas relacionados con proveedores concretos. Permite análisis por suministrador y conciliación de entregas.

---

## Visual: Selector de almacén
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de almacenes o ubicaciones logísticas.
- **Funcionalidad:** Limita las líneas de pedido al almacén seleccionado, útil para análisis de stock, ubicaciones de entrega y logística interna.

---

## Visual: Selector de mes (nombre)
- **Tipo:** selector (slicer)
- **Qué muestra:** Meses del año por nombre (enero, febrero, ...).
- **Funcionalidad:** Filtra el periodo temporal por mes natural, afectando las fechas de pedido, albarán y factura visibles en el detalle. Facilita comparativas mensuales.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años fiscales o calendario disponibles en el conjunto de datos.
- **Funcionalidad:** Permite seleccionar el año de análisis, limitando todas las fechas del informe al año elegido. Es el control primario para segmentación anual.

---

## Visual: Indicador Año hasta la Fecha (YTD)
- **Tipo:** selector / indicador (slicer)
- **Qué muestra:** Estado o filtro para activar el periodo año hasta la fecha (YTD).
- **Funcionalidad:** Filtra el conjunto de fechas para considerar únicamente el periodo desde el inicio del año hasta la fecha actual del sistema o del calendario del informe. Se usa para métricas acumuladas YTD en análisis temporal.

---

## Visual: Tabla detallada de pedidos y líneas
- **Tipo:** tabla / matriz (gráfico)
- **Qué muestra:** Detalle granular por pedido y por línea con datos de empresa, número de pedido, estado de cabecera y de línea, fechas relevantes, proveedor, artículo, almacén y totales agregados por línea (precio unitario, cantidad, descuento, importe). Incluye referencias a albaranes y facturas cuando existen.
- **Funcionalidad:** Es la visualización principal para consultar y revisar el detalle operativo de cada pedido y sus líneas. Permite:
  - Revisar fechas clave (pedido, albarán, actualización de albarán, facturación).
  - Comprobar estados a nivel de cabecera y de línea.
  - Ver cantidades, precios y descuentos aplicados por línea.
  - Rastrear relaciones con albaranes y facturas (número y serie).
  - Agrupar o filtrar por empresa, proveedor, artículo o almacén mediante los selectores del informe.

### Cálculo o lógica de la medida
- **Qué expresa:** Los totales mostrados en la tabla son agregaciones a nivel de línea y pedido que permiten cuantificar importe, cantidad y elementos vinculados (líneas, albaranes, facturas).
- **Lógica:**
  1. Las columnas numéricas de importe se presentan como **suma** de los valores de la línea: importe por línea, cantidad total y descuento total agregados por el contexto actual (filtro por pedido/empresa/mes/año).
  2. Los conteos relacionados (por ejemplo, número de líneas, número de albaranes, número de facturas) se obtienen como agregaciones/contadores por el identificador correspondiente dentro del contexto de la fila.
  3. Las fechas mostradas son valores de la línea o del pedido según corresponda (fecha de pedido, fecha de albarán, fecha de actualización del albarán, fecha de factura), respetando el filtro temporal aplicado.
  4. El indicador de existencia de factura o albarán se muestra cuando la referencia asociada (número/identificador) está presente; en su ausencia la celda queda vacía o con valor nulo según el diseño.
  5. El campo que indica una condición especial (por ejemplo, marca de cap. logística o bandera operacional) se muestra tal cual y puede usarse como filtro para incluir/excluir líneas especiales.

---

## Notas técnicas sobre medidas y cálculos
- No hay medidas DAX específicas disponibles en el modelo para este informe; las agregaciones utilizadas en la tabla se basan en sumas y conteos estándar de las columnas numéricas y de identificación.
- Todas las visualizaciones de filtrado (selectores) aplican contexto al detalle de la tabla mediante relaciones entre las tablas de datos (empleado, empresa, artículo, proveedor, almacén y calendario).