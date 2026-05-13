Documentación funcional y descriptiva de las visualizaciones presentes en la página de detalles de pedidos. Cada visual actúa como filtro o muestra información granular de pedidos de compra y sus líneas. Utilice los selectores para acotar el listado detallado y haga consultas por fechas, proveedor, artículo, almacén, empleado o estado.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de empleados responsables asociados a pedidos.  
- **Funcionalidad:** Permite filtrar el resto de visualizaciones por el empleado seleccionada/o. Útil para ver únicamente los pedidos gestionados por un trabajador concreto.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de empresas (clientes o unidades de negocio) relacionadas con los pedidos.  
- **Funcionalidad:** Filtra el detalle de pedidos para mostrar solo los registros correspondientes a la empresa seleccionada. Se utiliza para segmentar el análisis por entidad legal o unidad comercial.

---

## Visual: Selector de artículo
- **Tipo:** selector (slicer)  
- **Qué muestra:** Catálogo de artículos incluidos en las líneas de pedido.  
- **Funcionalidad:** Permite aislar las líneas de pedido que contienen un artículo concreto, facilitando análisis por producto, comparación de cantidades y control de coste por referencia.

---

## Visual: Selector de estado del pedido
- **Tipo:** selector (slicer)  
- **Qué muestra:** Estados de cabecera de pedido (por ejemplo: creado, confirmado, cerrado).  
- **Funcionalidad:** Filtra los pedidos según su estado global. Se emplea para distinguir entre pedidos abiertos, en proceso o finalizados y para priorizar acciones operativas.

---

## Visual: Selector de estado de línea
- **Tipo:** selector (slicer)  
- **Qué muestra:** Estados a nivel de línea de pedido (por ejemplo: pendiente, albaranado, facturado).  
- **Funcionalidad:** Permite analizar el progreso de las líneas dentro de un pedido, identificar líneas pendientes de recepción o facturación y medir cumplimientos parciales.

---

## Visual: Selector de proveedor
- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de proveedores vinculados a las órdenes de compra.  
- **Funcionalidad:** Filtra el listado para ver únicamente las compras realizadas a un proveedor concreto. Útil para evaluar rendimiento, plazos y volúmenes por proveedor.

---

## Visual: Selector de almacén
- **Tipo:** selector (slicer)  
- **Qué muestra:** Almacenes de destino o origen asociados a las líneas de pedido.  
- **Funcionalidad:** Permite segmentar el detalle por ubicación logística, analizar recepciones por almacén y verificar discrepancias por ubicación.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer)  
- **Qué muestra:** Nombre del mes asociado a la fecha del pedido o documento.  
- **Funcionalidad:** Filtra temporalmente por mes para comparar volúmenes, importes y actividad mensual.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)  
- **Qué muestra:** Año asociado a las fechas de los pedidos/documentos.  
- **Funcionalidad:** Permite limitar el análisis al año seleccionado, facilitando comparativas anuales y agrupaciones por ejercicio.

---

## Visual: Selector año acumulado (YTD)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Indicador de rango acumulado desde inicio de año hasta la fecha (Year-To-Date).  
- **Funcionalidad:** Activa/desactiva la vista acumulada del ejercicio en curso; aplica como filtro temporal que incluye todas las fechas desde 1 de enero hasta la fecha seleccionada del año.

---

## Visual: Tabla detallada de pedidos y líneas
- **Tipo:** gráfico (tabla detallada)  
- **Qué muestra:** Listado granular de pedidos y sus líneas con columnas clave como empresa, identificador de pedido, número de pedido, estado del pedido, precio unitario, cantidad, descuento, importe de línea, fechas relevantes (pedido, documento, albarán, actualización de albarán), proveedor, descripción de línea, estado de línea, artículo, almacén, referencias de albarán y factura, serie de factura y flags operativos.  
- **Funcionalidad:** Es la visual principal para consulta operativa y auditoría de pedidos. Permite:
  - Revisar cada línea de pedido con sus importes y estados.
  - Ordenar y agrupar por cualquier columna visible.
  - Exportar el detalle para conciliaciones o análisis externos.
  - Aplicar los selectores de la página para acotar el conjunto (empleado, empresa, proveedor, artículo, almacén, estado, mes, año, YTD).
  - Identificar rápidamente qué líneas están pendientes de albarán o factura mediante las columnas de estado y fechas.

### Cálculo o lógica de las agregaciones en la tabla
- **Qué expresa:** Las columnas de importe, cantidad y descuento muestran valores agregados por la combinación de dimensión que compone cada fila (por ejemplo, suma por línea o por pedido si la visual agrupa registros). Las columnas contadoras muestran el número de líneas, albaranes o facturas asociados.  
- **Lógica:**
  1. **Importe de línea**: suma del importe neto de cada línea, considerando precio unitario, cantidad y descuento aplicado a esa línea.
  2. **Cantidad**: suma de unidades pedidas por la línea o por el agrupado visual seleccionado.
  3. **Descuento**: suma de los descuentos aplicados a la(s) línea(s) mostrada(s).
  4. **Contadores (líneas / albaranes / facturas)**: recuento de identificadores únicos asociados al pedido o a la línea según el nivel de detalle de la fila.
  5. **Fechas**: se muestran tal cual están registradas (fecha de pedido, fecha del documento, fecha de albarán, fecha de actualización del albarán); se usan para ordenar, filtrar y calcular cumplimientos temporales si se activa análisis externo.

---

## Notas operativas
- Los selectores actúan como filtros directos sobre la tabla detallada; combinar varios selectores reduce el conjunto resultante de forma interdependiente.  
- No hay medidas calculadas adicionales definidas en la página; las agregaciones visibles son sumatorios y recuentos a nivel de visualización.  
- Para análisis de evolución temporal o comparativas entre periodos, utilice el selector de año y el selector de mes conjuntamente con el selector YTD cuando proceda.