### Resumen
Esta página muestra el detalle y las principales métricas de facturación de compras por periodos y por dimensiones relevantes (proveedor, almacén, artículo, empleado y empresa). Incluye selectores temporales (año, mes, YTD) y KPIs para distinguir facturación normal, rectificativa y facturación registrada como acreedor, tanto para el periodo actual como para el periodo anterior. También ofrece un listado detallado de facturas para inspección y análisis.

---

## Visual: Selector — Año

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles en el calendario fiscal del modelo.
- **Funcionalidad:** Permite filtrar todas las visualizaciones de la página por el año seleccionado. Es la principal referencia temporal para comparar periodos actual vs anterior y para calcular acumulados año a la fecha.

---

## Visual: Selector — Mes

- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de mes (enero, febrero, ...) del calendario.
- **Funcionalidad:** Filtra las visualizaciones por mes específico dentro del año seleccionado, permitiendo análisis mensual o combinaciones con el selector de año.

---

## Visual: Selector — Acumulado año a la fecha (YTD)

- **Tipo:** selector / indicador temporal
- **Qué muestra:** Opción para aplicar la lógica acumulada *Year-To-Date* (acumulado desde inicio de año hasta la fecha seleccionada).
- **Funcionalidad:** Al activarlo, convierte los KPIs y gráficos temporales en valores acumulados desde el inicio del año hasta la fecha final del filtro. Sirve para comparar rendimiento acumulado vs periodo equivalente anterior.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado de facturación desde el 1 de enero del año seleccionado hasta la fecha final del contexto.
- **Lógica:**
  1. Filtro temporal desde inicio de año hasta la fecha seleccionada.
  2. Suma de importe total de facturas de compras que cumplan el criterio temporal.
  3. Respeta los demás filtros de la página (proveedor, almacén, artículo, empleado, empresa, estados).

---

## Visual: Selector — Proveedor

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores.
- **Funcionalidad:** Filtra las métricas y el detalle de facturas por proveedor. Permite análisis por proveedor individual o segmentos de proveedores.

---

## Visual: Selector — Almacén

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de almacenes vinculados a las líneas de compra.
- **Funcionalidad:** Filtra facturación y detalle por almacén, útil para atribuir costes o controlar recepciones relacionadas con ubicación física.

---

## Visual: Selector — Artículo

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos o referencias compradas.
- **Funcionalidad:** Permite focalizar el análisis en uno o varios artículos, para detectar comportamientos de compra por referencia.

---

## Visual: Selector — Empleado

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados relacionados con la gestión/registro de las facturas.
- **Funcionalidad:** Filtra documentos por responsable o imputado, útil para controles operativos o auditoría interna.

---

## Visual: Selector — Empresa

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas/divisiones del grupo.
- **Funcionalidad:** Filtra la facturación por la entidad legal o unidad de negocio para análisis consolidados o por compañía.

---

## Visual: Selector — Estado de línea

- **Tipo:** selector (slicer)
- **Qué muestra:** Estados posibles de las líneas de factura (por ejemplo: pendiente, recepcionado, facturado).
- **Funcionalidad:** Filtra las métricas y el listado según el estado operativo de cada línea de factura, facilitando la gestión de incidencias o seguimiento de recepciones.

---

## Visual: Selector — Estado de cabecera

- **Tipo:** selector (slicer)
- **Qué muestra:** Estados de cabecera de factura (por ejemplo: borrador, validada, anulada).
- **Funcionalidad:** Permite excluir o incluir facturas anuladas o en borrador del análisis, para obtener métricas limpias de facturación efectiva.

---

## Visual: KPI — Facturado normal (periodo actual)

- **Tipo:** KPI
- **Qué muestra:** Suma del importe de facturas de tipo *normal* en el periodo actual seleccionado.
- **Funcionalidad:** Indicador principal del volumen de compras realizadas en el periodo vigente, excluyendo rectificativas. Sirve para monitorizar gasto y comparar con el periodo anterior.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe total de facturas estándar emitidas por proveedores en el periodo actual.
- **Lógica:**
  1. Filtrado por tipo de factura = normal.
  2. Acumulado de importe total de las facturas dentro del contexto temporal (año/mes/YTD).
  3. Aplicación de filtros adicionales (proveedor, almacén, artículo, empresa, estados).

---

## Visual: KPI — Facturado normal (periodo anterior)

- **Tipo:** KPI
- **Qué muestra:** Suma del importe de facturas de tipo *normal* en el periodo anterior equivalente.
- **Funcionalidad:** Permite comparar la facturación estándar del periodo actual con el mismo periodo anterior para calcular variaciones y tendencias.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe total de facturas estándar en el periodo anterior equivalente al seleccionado.
- **Lógica:**
  1. Desplazamiento temporal al periodo anterior (mismo mes/año anterior o periodo equivalente según contexto).
  2. Filtrado por tipo de factura = normal.
  3. Suma de importe total con los mismos filtros de dimensión.

---

## Visual: KPI — Facturado rectificativo (periodo actual)

- **Tipo:** KPI
- **Qué muestra:** Suma del importe asociado a facturas rectificativas (notas de crédito o facturas rectificadas) en el periodo actual.
- **Funcionalidad:** Permite cuantificar correcciones o devoluciones sobre la facturación del periodo, identificando impacto sobre el gasto neto.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de importes asociados a facturas rectificativas dentro del periodo actual.
- **Lógica:**
  1. Filtrado por tipo de factura = rectificativa.
  2. Suma de importes (valor absoluto o con signo negativo según política contable).
  3. Respecto al contexto temporal y demás filtros aplicados.

---

## Visual: KPI — Facturado rectificativo (periodo anterior)

- **Tipo:** KPI
- **Qué muestra:** Suma del importe de facturas rectificativas en el periodo anterior equivalente.
- **Funcionalidad:** Facilita la comparación de correcciones entre periodos y la identificación de anomalías recurrentes.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de rectificativas en el periodo anterior.
- **Lógica:**
  1. Mover contexto temporal al periodo anterior equivalente.
  2. Filtrar por facturas de tipo rectificativa.
  3. Sumar importes con los mismos filtros de dimensión.

---

## Visual: KPI — Facturado registrado como acreedor (periodo actual)

- **Tipo:** KPI
- **Qué muestra:** Importe de facturación que está contabilizado como acreedor (importe pendiente de pago o clasificado como pasivo) en el periodo actual.
- **Funcionalidad:** Indica la magnitud de obligaciones registradas frente a proveedores en el periodo, útil para gestión de tesorería y cuentas por pagar.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe total de facturas que, según la clasificación, se registran como acreedor en el periodo actual.
- **Lógica:**
  1. Filtrado por la categoría contable/estado que determina "acreedor".
  2. Suma de importe total de las facturas dentro del periodo seleccionado.
  3. Considera filtros de proveedor, empresa y estados.

---

## Visual: KPI — Facturado registrado como acreedor (periodo anterior)

- **Tipo:** KPI
- **Qué muestra:** Importe equivalente registrado como acreedor en el periodo anterior.
- **Funcionalidad:** Permite comparar la evolución de las obligaciones a proveedores entre periodos.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de importes clasificados como acreedor en el periodo anterior equivalente.
- **Lógica:**
  1. Contexto temporal desplazado al periodo anterior.
  2. Filtrado por clasificación de acreedor.
  3. Suma de importes con otros filtros aplicados.

---

## Visual: Tabla — Detalle de facturas de compras

- **Tipo:** tabla / grid
- **Qué muestra:** Listado detallado de facturas con columnas clave:
  - Identificador interno de factura
  - Número de factura proveedor
  - Número de factura interno
  - Fecha de factura
  - Fecha de actualización de la factura
  - Descripción de la factura
  - Proveedor
  - Serie de la factura
  - Tipo de factura (normal / rectificativa / otro)
  - Observaciones
  - Importe total de la factura
- **Funcionalidad:** Permite inspeccionar el detalle de cada documento de compra, ordenar y filtrar registros, y realizar exportaciones de datos para conciliaciones o auditoría. Sirve como fuente para drill-through desde KPIs y para validar los totales mostrados en los indicadores.

### Consideraciones técnicas de uso
- **Interacción con slicers:** La tabla responde a los selectores de año, mes, proveedor, almacén, artículo, empleado, empresa y estados.
- **Acciones habituales:** ordenar por fecha o importe, buscar por número de factura, exportar a Excel/CSV, y abrir la ficha completa de la factura si se ha configurado drill-through.

---

## Notas de comportamiento general

- Todos los KPIs y la tabla están interconectados por el modelo de fechas y las dimensiones (proveedor, almacén, artículo, empleado, empresa). Cualquier selección en los selectores altera el contexto de cálculo de los KPIs y del detalle.
- Los indicadores de periodo anterior utilizan la misma lógica de filtros que los indicadores del periodo actual, desplazando únicamente el contexto temporal para permitir comparativas directas.
- La activación del modo *Acumulado año a la fecha (YTD)* modifica las métricas temporales para mostrar acumulados desde inicio de año hasta la fecha final del contexto seleccionado.