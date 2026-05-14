## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite seleccionar uno o varios *empleados* responsables de pedidos.
- **Funcionalidad:** Filtra todas las visualizaciones de la página para mostrar únicamente los pedidos asociados al/los empleado(s) seleccionados. Se utiliza para segmentar análisis por responsable comercial o gestor de pedidos.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *empresas* o entidades clientes/filiales.
- **Funcionalidad:** Filtra el informe por la empresa seleccionada, limitando la vista de pedidos y líneas a esa entidad. Es útil para comparar comportamiento por empresa o para aislar un cliente/filial concreto.

---

## Visual: Selector de artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Catálogo de *artículos* o referencias de producto.
- **Funcionalidad:** Permite filtrar el detalle de pedidos a las líneas que contienen el/los artículo(s) seleccionado(s). Facilita el análisis de consumo, rotación y problemas por referencia.

---

## Visual: Selector de estado del pedido (cabecera)
- **Tipo:** selector (slicer)
- **Qué muestra:** *Estados de cabecera* de pedido (por ejemplo: pendiente, confirmado, anulado).
- **Funcionalidad:** Filtra los pedidos por el estado de su cabecera, permitiendo analizar exclusivamente pedidos en curso, completados o anulados según la selección.

---

## Visual: Selector de estado de línea
- **Tipo:** selector (slicer)
- **Qué muestra:** *Estados de línea* dentro de pedidos (por ejemplo: pendiente, servido, facturado).
- **Funcionalidad:** Filtra el detalle por el estado de las líneas, ayudando a identificar líneas pendientes de suministro, recibidas o ya facturadas.

---

## Visual: Selector de proveedor
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de *proveedores*.
- **Funcionalidad:** Limita la vista a los pedidos y líneas provistos por el proveedor seleccionado. Útil para auditorías de proveedor, control de calidad y análisis de cumplimiento.

---

## Visual: Selector de almacén
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *almacenes* o ubicaciones de stock.
- **Funcionalidad:** Filtra las líneas de pedido según el almacén asociado, permitiendo analizar suministro y recepción por ubicación logística.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer)
- **Qué muestra:** *Nombre del mes* (ej. enero, febrero).
- **Funcionalidad:** Filtra pedidos por mes de la fecha relevante (pedido/albarán/factura según contexto). Sirve para comparar actividad mensual y localizar picos de demanda o problemas en meses concretos.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** *Año* del calendario.
- **Funcionalidad:** Filtra todo el contenido del informe al año seleccionado. Permite análisis anual y comparaciones interanuales.

---

## Visual: Selector Año a la Fecha (YTD)
- **Tipo:** selector / conmutador temporal
- **Qué muestra:** Estado de filtro *Año hasta la fecha* (YTD) del calendario.
- **Funcionalidad:** Al activarse, limita los datos al periodo acumulado desde el inicio del año hasta la fecha actual. Se usa para ver indicadores acumulados y comparar rendimiento YTD frente a periodos completos.

---

## Visual: Tabla de detalle de pedidos y líneas
- **Tipo:** tabla (detalle)
- **Qué muestra:** Listado granular de *pedidos* y sus *líneas*, incluyendo:
  - Empresa y pedido (identificador y número).
  - Estado del pedido (cabecera) y estado de la línea.
  - Fechas relevantes: fecha de pedido, fecha de albarán, fecha de actualización de albarán.
  - Datos de proveedor.
  - Artículo, descripción de la línea y almacén.
  - Precios y cantidades: precio unitario, cantidad, descuento, importe de la línea.
  - Referencias de albaranes y facturas (número/serie) y flags operativos (por ejemplo si es CAP).
  - Contadores agregados: número de líneas, número de albaranes/facturas asociados.
- **Funcionalidad:** Visual principal para auditoría y seguimiento operativo de pedidos. Permite:
  - Explorar detalle línea a línea.
  - Ordenar y buscar por columnas (pedido, artículo, proveedor, fechas).
  - Exportar el detalle para conciliaciones o integraciones.
  - Actuar como tabla base para identificar discrepancias en cantidades, precios o estados entre pedido, albarán y factura.

### Cálculo o lógica de la medida
- **Qué expresa:** Las columnas numéricas de la tabla reflejan *agregaciones* aplicadas a las líneas de pedido: sumatorios de importe, cantidad y recuentos de referencias asociadas.
- **Lógica:**
  1. Agrupación por pedido y línea: cada fila representa una línea de pedido o un agregado por combinación de empresa + pedido + línea según el diseño.
  2. *Importes y cantidades* se muestran como sumas de las líneas relevantes (precio unitario acumulado cuando procede, cantidad total, descuento total y total de importe de línea).
  3. *Contadores* (número de líneas, número de albaranes, número de facturas) se calculan como recuentos distintos o sumas según el contexto de la columna, para reflejar cuántas entradas relacionadas existen por pedido/línea.
  4. Las columnas de fecha se muestran según la fecha registrada en cada entidad (pedido, albarán, actualización de albarán), permitiendo rastrear el flujo temporal.
  5. Los textos descriptivos (proveedor, artículo, descripción, almacén) se muestran tal cual para facilitar identificación sin agregación.

---