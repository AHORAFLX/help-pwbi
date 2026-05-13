Descripción general: Página destinada al análisis detallado de la facturación de compras, con filtros dimensionales (fecha, proveedor, almacén, artículo, empleado, empresa) y métricas comparativas por tipo de factura (normal, rectificativa, a acreedor) para periodos actual y anterior. Incluye una tabla de detalle de facturas y selectores para acotar el análisis por estado y periodo (mes/año/YTD).

---

## Visual: Selector de año (Calendario.Año)

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años del calendario disponible en el modelo.
- **Funcionalidad:** Permite filtrar todas las visualizaciones de la página por año fiscal o calendario seleccionado. Se usa para cambiar el contexto temporal del análisis (p. ej. ver facturación de 2024).

---

## Visual: Selector YTD (Calendario.YTD)

- **Tipo:** selector / indicador de periodo (YTD)
- **Qué muestra:** Control para activar o desactivar el cálculo acumulado del año hasta la fecha (Year To Date).
- **Funcionalidad:** Al activar YTD, las métricas de facturación se presentan acumuladas desde el inicio del año hasta la fecha seleccionada. Al desactivar, las métricas se muestran por el periodo exacto filtrado (p. ej. mes concreto o año completo).

### Cálculo o lógica de la medida
- **Qué expresa:** Estado del modo de acumulación temporal (activar YTD).
- **Lógica:**
  1. Si YTD está activo, aplicar filtro de fechas desde 1 de enero del año seleccionado hasta la fecha de corte.
  2. Si YTD está inactivo, respetar el filtro de fechas aplicado por año/mes/periodo.

---

## Visual: Selector de mes (Calendario.NombreMes)

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de meses (por nombre) del calendario.
- **Funcionalidad:** Permite acotar el análisis a uno o varios meses dentro del año seleccionado. Actúa como filtro temporal para gráficos y KPIs.

---

## Visual: Selector de proveedor (PROVEEDORES.Proveedor)

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores.
- **Funcionalidad:** Filtra toda la página por proveedor, permitiendo analizar la facturación asociada a uno o varios proveedores concretos.

---

## Visual: Selector de almacén (ALMACENES.Almacen)

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de almacenes.
- **Funcionalidad:** Filtra la facturación por almacén de origen/destino para segmentar el análisis por ubicaciones logísticas.

---

## Visual: Selector de artículo (ARTICULOS.Articulo)

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos/productos.
- **Funcionalidad:** Permite segmentar la facturación por artículo para identificar consumo o coste por referencia.

---

## Visual: Selector de empleado (EMPLEADOS.Empleado)

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados.
- **Funcionalidad:** Filtra la facturación por responsable/gestor asociado a la factura (p. ej. comprador o autorizador).

---

## Visual: Selector de empresa (EMPRESAS.Empresa)

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas/grupos legales presentes en el modelo.
- **Funcionalidad:** Permite cambiar el contexto legal/entidad para visualizar la facturación consolidada o por empresa.

---

## Visual: Selector de estado de cabecera (COMPRAS.EstadoCabecera)

- **Tipo:** selector (slicer)
- **Qué muestra:** Estados del encabezado de la factura (p. ej. pendiente, contabilizada, anulada).
- **Funcionalidad:** Filtra facturas por su estado de cabecera para distinguir facturas activas, anuladas o en revisión.

---

## Visual: Selector de estado de línea (COMPRAS.EstadoLinea)

- **Tipo:** selector (slicer)
- **Qué muestra:** Estados a nivel de línea de factura (p. ej. pendiente, recibido, corregido).
- **Funcionalidad:** Permite filtrar por el estado operacional de las líneas de factura, útil para análisis de discrepancias entre recepción y facturación.

---

## Visual: Facturación normal — Año actual (COMPRAS.FacturadoNormalActual)

- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Importe total facturado en concepto de facturas normales en el periodo actual seleccionado.
- **Funcionalidad:** Indicador rápido del volumen de facturación "normal" para el periodo de análisis; sirve como referencia principal del gasto por compras.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes de facturas clasificadas como normales dentro del periodo actual.
- **Lógica:**
  1. Filtrar facturas por tipo = normal.
  2. Aplicar filtro temporal (año/mes/YTD según selección).
  3. Sumar el importe total de factura.

---

## Visual: Facturación normal — Año anterior (COMPRAS.FacturadoNormalAnterior)

- **Tipo:** KPI / tarjeta numérica comparativa
- **Qué muestra:** Importe total facturado en facturas normales en el periodo equivalente del año anterior.
- **Funcionalidad:** Permite comparar la evolución de la facturación normal frente al año anterior; normalmente se usa junto al KPI del año actual para calcular variación procentual.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes de facturas normales en el periodo equivalente del año anterior.
- **Lógica:**
  1. Determinar periodo equivalente en año anterior en función del filtro actual.
  2. Filtrar facturas por tipo = normal y por ese periodo.
  3. Sumar importe total.

---

## Visual: Facturación rectificativa — Año actual (COMPRAS.FacturadoRectificativaActual)

- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Importe total de facturas rectificativas (ajustes, notas de crédito/débito) en el periodo actual.
- **Funcionalidad:** Muestra el volumen de ajuste sobre la facturación del periodo actual; útil para controlar devoluciones, correcciones y ajuste de provisiones.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes correspondientes a facturas clasificadas como rectificativas en el periodo actual.
- **Lógica:**
  1. Filtrar por tipo = rectificativa.
  2. Aplicar filtro temporal.
  3. Sumar importe de las rectificaciones.

---

## Visual: Facturación rectificativa — Año anterior (COMPRAS.FacturadoRectificativaAnterior)

- **Tipo:** KPI / tarjeta numérica comparativa
- **Qué muestra:** Importe total de rectificaciones en el periodo equivalente del año anterior.
- **Funcionalidad:** Permite evaluar tendencias en ajustes y devoluciones comparando ejercicios.

---

## Visual: Facturación a acreedor — Año actual (COMPRAS.FacturadoAcreedorActual)

- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Importe total facturado a acreedor (facturas que generan saldo acreedor) en el periodo actual.
- **Funcionalidad:** Indica el importe que queda a favor del proveedor/acreedor o clasificado como acreedor en el periodo; útil para el control de pasivos y conciliaciones.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes de facturas marcadas como "a acreedor" en el periodo actual.
- **Lógica:**
  1. Filtrar por clasificación = acreedor.
  2. Aplicar filtros temporales.
  3. Sumar importe.

---

## Visual: Facturación a acreedor — Año anterior (COMPRAS.FacturadoAcreedorAnterior)

- **Tipo:** KPI / tarjeta numérica comparativa
- **Qué muestra:** Importe total a acreedor para el periodo equivalente del año anterior.
- **Funcionalidad:** Facilita la comparación de pasivos recurrentes y su evolución interanual.

---

## Visual: Tabla de facturas (detalle de documento)

- **Tipo:** tabla detallada
- **Qué muestra:** Listado de facturas con columnas clave:
  - Identificador interno de factura
  - Número de factura
  - Número de factura del proveedor
  - Fecha de factura
  - Fecha de actualización/recepción
  - Descripción de la factura
  - Proveedor
  - Serie de la factura
  - Tipo de factura (normal / rectificativa / acreedor)
  - Observaciones
  - Importe total de la factura
- **Funcionalidad:** Proporciona el detalle transaccional; permite inspeccionar facturas individuales, ordenar por columnas, aplicar filtros desde la página y realizar auditoría de registros.

### Cálculo o lógica de la medida (campos numéricos)
- **Qué expresa:** Cada fila representa una factura con su importe total y metadatos.
- **Lógica:**
  1. Filtrar por los slicers activos (proveedor, fecha, almacen, artículo, estado, empresa, empleado).
  2. Mostrar los campos descriptivos y el importe ya calculado por registro.
  3. Permitir ordenación y exportación para análisis offline.

---

## Visual: Indicadores comparativos por periodo (agrupación de KPIs: Actual vs Anterior por tipo)

- **Tipo:** conjunto de KPIs / gráfico comparativo pequeño
- **Qué muestra:** Comparación lado a lado de importes actuales vs importes del periodo anterior para las categorías:
  - Facturación normal
  - Facturación rectificativa
  - Facturación a acreedor
- **Funcionalidad:** Permite visualizar de un vistazo la variación interanual por tipo de factura y detectar cambios significativos en la composición de la facturación.

### Cálculo o lógica de la medida
- **Qué expresa:** Diferencias absolutas y/o porcentuales entre periodo actual y periodo equivalente anterior.
- **Lógica:**
  1. Calcular suma por tipo en periodo actual.
  2. Calcular suma por tipo en periodo equivalente anterior.
  3. Derivar diferencia absoluta y porcentaje de variación.

---

## Visual: Otros selectores operativos (Estado línea / Estado cabecera / Serie / Observaciones)

- **Tipo:** selectores (slicers) y filtros contextuales
- **Qué muestra:** Valores permitidos para series de factura, observaciones libres y otros metadatos operativos.
- **Funcionalidad:** Afinan el análisis, permiten excluir series o estados concretos, y facilitan la depuración de datos (p. ej. ver únicamente facturas de una serie o con observaciones específicas).

---

Notas de uso general
- Los selectores de dimensión (año, mes, proveedor, almacén, artículo, empleado, empresa, estado) actúan como filtros globales que afectan a todos los KPIs y a la tabla de detalle.
- El modo YTD modifica el contexto temporal aplicando acumulado desde inicio de año hasta la fecha de corte.
- La tabla de detalle es la fuente para validación y trazabilidad; combinarla con los KPIs permite identificar facturas que explican variaciones en los totales.