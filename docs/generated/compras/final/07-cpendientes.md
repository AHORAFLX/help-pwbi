### Visual: Proveedores y pedidos (lista resumida por proveedor)
- **Tipo:** Tabla / visual
- **Qué muestra:** Relación entre proveedor y pedidos asociados con indicadores de cantidad y estado por pedido. Incluye recuentos y sumatorios que permiten ver, por proveedor, cuántos pedidos y qué volumen de unidades hay implicadas en la zona de pendientes.
- **Funcionalidad:** Filtrar por proveedor para identificar rápidamente qué proveedores tienen más pedidos abiertos o con líneas pendientes; sirve como punto de entrada para seleccionar un pedido y consultar su detalle en la tabla de líneas.

---

### Visual: Selector de vista (Tabla Selector)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Opciones de visualización o modo de análisis (por ejemplo: "Por pedidos", "Por líneas", "Retrasados sólo", "Pendientes sólo").  
- **Funcionalidad:** Cambiar la perspectiva del informe. Al seleccionar una opción, las visualizaciones principales adaptan sus métricas y filtros para mostrar la vista escogida (agregados por pedido, por línea, sólo retrasos, etc.).

---

### Visual: Indicador — Líneas pendientes
- **Tipo:** KPI
- **Qué muestra:** Número total de líneas de compra pendientes de recepción.
- **Funcionalidad:** Indicador de alto nivel para medir la carga de trabajo pendiente en compras; se utiliza como referencia rápida para priorizar gestión de recepción o seguimiento a proveedores.

### Cálculo o lógica de la medida
- **Qué expresa:** Cuenta de líneas de pedido cuya cantidad recibida es menor que la cantidad pedida y que no están cerradas.
- **Lógica:**
  1. Filtrar líneas cuyo estado de línea no sea "cerrada" o "anulada".
  2. Comparar cantidad pedida vs cantidad recibida; considerar pendientes las líneas con déficit.
  3. Agregar el recuento de dichas líneas.

---

### Visual: Indicador — Pedidos retrasados
- **Tipo:** KPI
- **Qué muestra:** Número de pedidos cuya fecha prevista de entrega está vencida respecto a hoy y que siguen abiertos.
- **Funcionalidad:** Señalar el volumen de pedidos que requieren acción urgente por retraso en entrega o por incumplimiento de fecha comprometida.

### Cálculo o lógica de la medida
- **Qué expresa:** Recuento de pedidos con fecha prevista anterior a la fecha actual y con estado abierto o en curso.
- **Lógica:**
  1. Filtrar pedidos por estado que implique seguimiento (no completados).
  2. Comparar la fecha prevista de entrega con la fecha actual.
  3. Contabilizar pedidos cuya fecha prevista sea anterior a hoy.

---

### Visual: Selector — Empresa
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de empresas (centros/entidades) disponibles en el modelo.
- **Funcionalidad:** Limitar el análisis a una o varias empresas para segmentar indicadores y tablas por entidad legal o centro operativo.

---

### Visual: Selector — Empleado responsable
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de empleados responsables de pedidos o gestión de compras.
- **Funcionalidad:** Filtrar el informe por responsable para evaluar la carga de trabajo o desempeño en gestión de pedidos pendientes y retrasados.

---

### Visual: Selector — Proveedor (filtro global)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de proveedores disponibles.
- **Funcionalidad:** Filtrar todas las visualizaciones del informe para centrarse en un proveedor concreto y analizar sus pedidos, líneas pendientes y retrasos.

---

### Visual: Selector — Año
- **Tipo:** Selector (slicer)
- **Qué muestra:** Años disponibles en el calendario del modelo.
- **Funcionalidad:** Acotar el análisis a uno o varios años para comparar comportamiento anual de pedidos pendientes y retrasados.

---

### Visual: Selector — Artículo
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de artículos/materiales.
- **Funcionalidad:** Filtrar las métricas y tablas para analizar pendientes y retrasos por artículo, permitiendo detectar problemas por referencia.

---

### Visual: Selector — Mes (NombreMes)
- **Tipo:** Selector / eje temporal
- **Qué muestra:** Meses por nombre (enero, febrero, …) para segmentación temporal.
- **Funcionalidad:** Restringir el análisis a meses concretos o usarlo como eje en gráficos temporales para ver la evolución de pedidos pendientes.

---

### Visual: Indicador — Pedidos pendientes
- **Tipo:** KPI
- **Qué muestra:** Número total de pedidos con al menos una línea pendiente.
- **Funcionalidad:** Métrica de control que muestra cuántos pedidos requieren seguimiento o cierre por recepción incompleta.

### Cálculo o lógica de la medida
- **Qué expresa:** Recuento de cabeceras de pedido que contienen una o más líneas con unidades pendientes.
- **Lógica:**
  1. Identificar líneas con cantidad pendiente.
  2. Agrupar por cabecera de pedido y marcar pedidos que tengan al menos una línea pendiente.
  3. Contar las cabeceras resultantes.

---

### Visual: Evolución mensual de pedidos pendientes
- **Tipo:** Gráfico (columna o línea)
- **Qué muestra:** Tendencia mensual de pedidos pendientes en el periodo seleccionado (eje X: mes; eje Y: número de pedidos pendientes).
- **Funcionalidad:** Analizar estacionalidad o picos de pedidos pendientes por mes; detectar meses con problemas recurrentes y evaluar impacto temporal de acciones tomadas.

---

### Visual: Selector — Almacén
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de almacenes o ubicaciones de stock.
- **Funcionalidad:** Permitir segmentar pendientes y retrasos por ubicación física para identificar problemas logísticos por almacén.

---

### Visual: Selector — YTD (Año hasta la fecha)
- **Tipo:** Selector / indicador temporal
- **Qué muestra:** Opción para activar filtro año hasta la fecha o visualizar métricas acumuladas YTD.
- **Funcionalidad:** Activar la perspectiva acumulada del año en curso para comparar el volumen de pendientes respecto al periodo acumulado; útil en cuadros de mando operativos.

---

### Visual: Tabla detallada de líneas de pedido
- **Tipo:** Tabla (detalle)
- **Qué muestra:** Listado de líneas de pedido con campos críticos: identificador de pedido, identificador de línea, descripción de la línea, días de retraso, importe de la línea, estado de la cabecera, proveedor, cantidad pedida, y indicadores de si la línea está pendiente o retrasada.
- **Funcionalidad:** Vista operativa para seguimiento y resolución de incidencias: permite ordenar, filtrar y exportar el detalle para gestionar recepciones, reclamaciones a proveedor o ajustes contables. Es la tabla principal para investigar el porqué de valores agregados.

---

### Visual: Pendientes por proveedor (distribución)
- **Tipo:** Gráfico (barra)
- **Qué muestra:** Comparativa por proveedor del número de pedidos o líneas pendientes.
- **Funcionalidad:** Identificar proveedores que concentran la mayor parte de la carga pendiente y priorizar acciones de seguimiento o renegociación de plazos.

### Cálculo o lógica de la medida (asociada)
- **Qué expresa:** Agrupación de la cuenta de pedidos o líneas pendientes por proveedor.
- **Lógica:**
  1. Filtrar líneas/pedidos pendientes.
  2. Agrupar por proveedor.
  3. Sumar el número de pedidos o líneas pendientes por proveedor.

---

### Visual: Selector — Estado de cabecera de pedido
- **Tipo:** Selector (slicer)
- **Qué muestra:** Estados posibles de la cabecera del pedido (por ejemplo: abierto, en curso, recibido, cerrado).
- **Funcionalidad:** Filtrar el informe por estado de pedido para focalizar en pedidos abiertos, en seguimiento o recibidos.

---

### Visual: Selector — Estado de línea de pedido
- **Tipo:** Selector (slicer)
- **Qué muestra:** Estados posibles de la línea de pedido (por ejemplo: pendiente, parcial, recibida, anulada).
- **Funcionalidad:** Filtrar a nivel de línea para analizar sólo líneas pendientes, parciales o con incidencias.

---

### Visual: Indicador — Líneas retrasadas
- **Tipo:** KPI
- **Qué muestra:** Número total de líneas de pedido con fecha prevista superada y aún pendientes.
- **Funcionalidad:** Medida de riesgo operativo que identifica el volumen de líneas que están fuera de plazo y requieren intervención urgente.

### Cálculo o lógica de la medida
- **Qué expresa:** Cuenta de líneas que, estando pendientes, han superado su fecha prevista de entrega.
- **Lógica:**
  1. Filtrar líneas con cantidad pendiente.
  2. Comparar la fecha prevista de entrega de la línea con la fecha actual.
  3. Contabilizar las líneas cuya fecha prevista sea anterior a hoy y que no estén cerradas.

---