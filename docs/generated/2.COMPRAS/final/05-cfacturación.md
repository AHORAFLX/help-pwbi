## Página: C.FACTURACIÓN

### Visual: Selector de Año
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite seleccionar el año calendario sobre el que se aplican los análisis de facturación.
- **Funcionalidad:** Filtra el resto de visualizaciones del informe para centrar el análisis en el año seleccionado. Es el control principal para comparar periodos anuales o desglosar información por meses y YTD.

---

### Visual: Selector de Mes (Nombre del mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de nombres de meses para filtrar la vista por mes concreto.
- **Funcionalidad:** Limita los gráficos y tablas al mes seleccionado, útil para análisis mensuales y para comparar meses dentro del mismo año seleccionado.

---

### Visual: Indicador Year-to-Date (YTD)
- **Tipo:** selector / indicador
- **Qué muestra:** Permite activar el contexto *Year-to-Date* (acumulado desde el inicio del año hasta la fecha seleccionada).
- **Funcionalidad:** Cuando se activa, las medidas de facturación se calculan como acumulado parcial del año, facilitando seguimientos interanuales comparables.

### Cálculo o lógica del YTD
- **Qué expresa:** Acumulado de importes desde el 1 de enero hasta la fecha final definida por los filtros.
- **Lógica:**  
  1. Determinar el rango desde el inicio de año hasta la fecha seleccionada.  
  2. Sumar todas las facturaciones dentro de ese rango.  
  3. Aplicar los demás filtros (proveedor, almacén, artículo, estado, etc.).

---

### Visual: Facturación normal — Año actual
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de la facturación considerada "normal" (no rectificativa) en el periodo del año actual filtrado.
- **Funcionalidad:** Indicador principal para valorar la facturación ordinaria del periodo activo. Se usa para comparar con otros KPIs (rectificativas, acreedores, anterior).

### Cálculo o lógica de la medida (Facturación normal actual)
- **Qué expresa:** Total facturado en operaciones normales para el periodo actual seleccionado.
- **Lógica:**  
  1. Filtrar facturas clasificadas como normales.  
  2. Restringir por periodo (año/mes/YTD según controles).  
  3. Sumar el importe total de esas facturas.

---

### Visual: Facturación normal — Año anterior
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de la facturación normal en el periodo equivalente del año anterior.
- **Funcionalidad:** Permite comparar rendimiento entre el periodo actual y el mismo periodo del año previo para detectar variaciones interanuales.

### Cálculo o lógica de la medida (Facturación normal anterior)
- **Qué expresa:** Total facturado en operaciones normales para el mismo periodo en el año anterior.
- **Lógica:**  
  1. Determinar el periodo equivalente en el año anterior según filtros (mismo mes, YTD, etc.).  
  2. Filtrar facturas normales en ese periodo.  
  3. Sumar importes.

---

### Visual: Facturación rectificativa — Año actual
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de facturas rectificativas (notas de rectificación) en el periodo actual.
- **Funcionalidad:** Mide el volumen de rectificaciones actuales, útil para el control de devoluciones, ajustes contables o correcciones de facturación.

### Cálculo o lógica de la medida (Facturación rectificativa actual)
- **Qué expresa:** Suma de importes correspondientes a documentos rectificativos en el periodo actual.
- **Lógica:**  
  1. Filtrar documentos identificados como rectificativos.  
  2. Aplicar el filtro de periodo actual.  
  3. Agregar el importe neto asociado a esas rectificaciones.

---

### Visual: Facturación rectificativa — Año anterior
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de facturas rectificativas en el periodo equivalente del año anterior.
- **Funcionalidad:** Comparación con el periodo anterior para analizar tendencias en rectificaciones.

### Cálculo o lógica de la medida (Facturación rectificativa anterior)
- **Qué expresa:** Total de rectificaciones en el periodo homólogo del año anterior.
- **Lógica:**  
  1. Determinar el periodo homólogo.  
  2. Filtrar rectificativas en ese periodo.  
  3. Sumar importes.

---

### Visual: Facturación a acreedores — Año actual
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe facturado que corresponde a acreedores (operaciones clasificadas como dirigidas a acreedores) en el periodo actual.
- **Funcionalidad:** Permite evaluar partidas relacionadas con acreedores y su impacto en la facturación total del periodo.

### Cálculo o lógica de la medida (Facturación a acreedores actual)
- **Qué expresa:** Suma de importes de facturas clasificadas como dirigidas a acreedores en el periodo actual.
- **Lógica:**  
  1. Filtrar facturas etiquetadas como acreedor.  
  2. Aplicar periodo actual.  
  3. Agregar importes.

---

### Visual: Facturación a acreedores — Año anterior
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe facturado a acreedores en el periodo equivalente del año anterior.
- **Funcionalidad:** Comparador para medir variaciones en operaciones con acreedores entre periodos.

### Cálculo o lógica de la medida (Facturación a acreedores anterior)
- **Qué expresa:** Total de facturación a acreedores en el periodo homólogo del año anterior.
- **Lógica:**  
  1. Determinar periodo homólogo.  
  2. Filtrar por tipo acreedor.  
  3. Sumar importes.

---

### Visual: Selector de Proveedor
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores para filtrar la información de compras y facturación por proveedor.
- **Funcionalidad:** Permite aislar la actividad por proveedor, afectando KPIs y tablas para análisis por contraparte.

---

### Visual: Selector de Almacén
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de almacenes o centros logísticos.
- **Funcionalidad:** Filtra la facturación y registros de compra según el almacén implicado, útil para control por ubicación.

---

### Visual: Selector de Artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Catálogo de artículos para filtrar por referencia de producto.
- **Funcionalidad:** Permite analizar la facturación por producto, detectar artículos con mayor volumen o incidencias.

---

### Visual: Selector de Empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o entidades del grupo que participan en las transacciones.
- **Funcionalidad:** Filtra datos por entidad legal, necesario para consolidación y análisis por sociedad.

---

### Visual: Selector de Empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empleados asociados a operaciones o a procesos de validación.
- **Funcionalidad:** Permite filtrar registros por responsable o gestor de la factura para trazabilidad o análisis de productividad.

---

### Visual: Selector Estado de Línea
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados posibles de las líneas de factura (por ejemplo: pendiente, facturada, rectificada).
- **Funcionalidad:** Filtra la vista por el estado de las líneas, útil para revisar sólo operaciones pendientes o sólo las finalizadas.

---

### Visual: Selector Estado de Cabecera
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados de cabecera de factura (por ejemplo: provisional, validada, anulada).
- **Funcionalidad:** Permite segmentar por el estado general de la factura, para auditorías o para excluir documentos anulados del análisis.

---

### Visual: Tabla detallada de facturas
- **Tipo:** tabla / listado
- **Qué muestra:** Relación detallada de facturas con columnas clave: identificador interno, número de factura proveedor, número interno, fecha de emisión, fecha de actualización, descripción, proveedor, serie, tipo de documento, observaciones y total de la factura.
- **Funcionalidad:** Proporciona el detalle transaccional para inspección, conciliación y auditoría. Permite ordenar, buscar y seleccionar facturas concretas para inspección en profundidad o para cruzar con otros filtros del informe.

- **Columnas funcionales incluidas:**  
  - Identificador de la factura (ID interno).  
  - Número de factura del proveedor.  
  - Número interno de documento.  
  - Fecha de emisión.  
  - Fecha de actualización (modificaciones posteriores).  
  - Descripción de la factura.  
  - Proveedor.  
  - Serie de la factura.  
  - Tipo de factura (normal/rectificativa/acreedor).  
  - Observaciones.  
  - Importe total de la factura.

### Funcionalidades adicionales de la tabla
- **Búsqueda y ordenación:** Facilita localizar facturas por número, proveedor o fecha.  
- **Detalle para conciliación:** Sirve de base para reconciliar importes y revisar observaciones o cambios de estado.  
- **Interacción con slicers:** Responde a todos los selectores (año, mes, proveedor, artículo, almacén, estados, empresa, empleado, YTD).

---