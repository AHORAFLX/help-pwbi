## Página: C.DETALLES PEDIDOS

Esta página muestra el detalle operativo de pedidos de compras y sus líneas asociadas. Permite filtrar por dimensiones clave (empresa, proveedor, empleado, artículo, almacén, estados) y explorar la traza temporal y documental de cada línea de pedido (fechas, albaranes, facturas, importes).

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados responsables o asociados a los pedidos.
- **Funcionalidad:** Permite filtrar el resto de visualizaciones de la página para ver únicamente los pedidos y líneas gestionados por el empleado seleccionado. Es útil para análisis por responsable o para depurar actividad por persona.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas del grupo o clientes internos que originan los pedidos.
- **Funcionalidad:** Filtra el informe para mostrar pedidos pertenecientes a la empresa seleccionada. Sirve para segmentar reportes por entidad legal o centro de coste.

---

## Visual: Selector de artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Catálogo de artículos/materiales incluidos en las líneas de pedido.
- **Funcionalidad:** Filtra la tabla de detalle para centrarse en uno o varios artículos concretos, facilitando análisis de consumo, incidencias o trazabilidad por referencia.

---

## Visual: Selector estado de cabecera (pedido)
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados operativos del pedido a nivel de cabecera (por ejemplo: Pendiente, Recepcionado, Facturado, Anulado).
- **Funcionalidad:** Permite aislar pedidos según su estado general; útil para identificar pedidos abiertos, pendientes de recepción o con incidencia administrativa.

---

## Visual: Selector estado de línea
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados operativos de cada línea del pedido (por ejemplo: Pendiente, Parcialmente recibido, Completado, Devuelto).
- **Funcionalidad:** Filtra el detalle de líneas por su estatus operativo, facilitando la gestión de recepciones parciales y discrepancias por línea.

---

## Visual: Selector de proveedor
- **Tipo:** selector (slicer)
- **Qué muestra:** Proveedores que han suministrado o están asociados a los pedidos.
- **Funcionalidad:** Permite analizar pedidos por proveedor, comparar volúmenes por proveedor o investigar incidentes ligados a un suministrador específico.

---

## Visual: Selector de almacén
- **Tipo:** selector (slicer)
- **Qué muestra:** Almacenes o ubicaciones físicas donde se recepcionan las líneas de pedido.
- **Funcionalidad:** Filtra los pedidos según el almacén receptor, útil para control de inventario y análisis de recepción por ubicación.

---

## Visual: Selector de mes (NombreMes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Meses del calendario en formato nombre (por ejemplo: enero, febrero).
- **Funcionalidad:** Filtra los pedidos por mes de referencia (fecha de pedido o fecha relevante). Permite análisis estacional y comparaciones mes a mes.

---

## Visual: Tabla detallada de pedidos y líneas
- **Tipo:** gráfico (tabla detallada)
- **Qué muestra:** Detalle por línea de pedido incluyendo:
  - Empresa y número de pedido.
  - Identificador y número de línea.
  - Estado de cabecera y estado de línea.
  - Artículo y descripción de línea.
  - Proveedor.
  - Almacén receptor.
  - Cantidad, precio unitario, descuento e importe de línea (valores numéricos mostrados agregados según el contexto de filtrado).
  - Fechas relevantes: fecha de pedido, fecha de albarán, fecha de factura, fecha de actualización de albarán.
  - Números de albarán y factura, serie de factura y nº proveedor.
  - Indicador operativo (por ejemplo: indicador CAP si aplica).
- **Funcionalidad:** Es el núcleo de la página para inspeccionar cada línea de pedido y su documentación asociada. Sirve para:
  - Revisar trazabilidad documental (pedidos → albaranes → facturas).
  - Ver importes y cantidades por línea.
  - Identificar discrepancias entre estados y fechas.
  - Agrupar y exportar el detalle filtrado por los selectores anteriores.

### Cálculo o lógica de agregación (tabla)
- **Qué expresa:** Los totales de cantidad, importe y descuento se presentan como agregaciones (sumas) sobre las líneas visibles según filtros y agrupaciones aplicadas.
- **Lógica:** 
  1. Filtrar el conjunto de líneas por los slicers activos (empresa, proveedor, empleado, artículo, almacén, estados, periodo).
  2. Agrupar o listar las líneas resultantes según la clave seleccionada por el usuario (por defecto, cada fila representa una línea de pedido).
  3. Calcular sumas de cantidad, importe de línea y descuento para las filas agrupadas o mostrar valores unitarios cuando la fila es una línea atómica.
  4. Mostrar metadatos documentales (números y fechas) sin agregación, vinculados a cada línea o cabecera según proceda.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años del calendario disponibles en los datos.
- **Funcionalidad:** Filtra pedidos por año fiscal o natural, permitiendo comparar periodos anuales y limitar el volumen de datos mostrados.

---

## Visual: Selector YTD (Año hasta la fecha)
- **Tipo:** selector (slicer / indicador temporal)
- **Qué muestra:** Estado de rango temporal para activar la vista "Year To Date" (Año hasta la fecha).
- **Funcionalidad:** Cuando está activo, ajusta las visualizaciones temporales para considerar únicamente el periodo desde inicio de año hasta la fecha actual. Facilita comparativas YTD frente a periodos completos cuando se realiza seguimiento de actividad acumulada.

---

No hay medidas DAX públicas asociadas a la página; las agregaciones mostradas se basan en sumas y filtros directos sobre las columnas del detalle de pedidos.