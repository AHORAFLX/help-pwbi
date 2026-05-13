## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite filtrar el informe por año calendario.
- **Funcionalidad:** Filtra todas las visualizaciones de la página al año seleccionado para analizar la facturación y compras por ejercicio.

---

## Visual: Selector de mes (nombre de mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de los meses por nombre (enero, febrero, ...).
- **Funcionalidad:** Permite limitar el análisis a uno o varios meses específicos dentro del año seleccionado.

---

## Visual: Indicador Year-to-date (YTD)
- **Tipo:** selector / indicador
- **Qué muestra:** Activa o muestra el contexto acumulado del año en curso (acumulado hasta la fecha).
- **Funcionalidad:** Cambia el comportamiento de las medidas para presentar valores acumulados desde inicio de año hasta la fecha seleccionada, frente a valores por periodo completo.

### Cálculo o lógica de la medida
- **Qué expresa:** Define el contexto temporal para obtener acumulados desde el 1 de enero hasta la fecha final del filtro.
- **Lógica:** 
  1. Determina la fecha final del filtro de contexto (por defecto la fecha actual o la seleccionada).
  2. Acumula los importes de facturación/cobros desde el 1 de enero hasta esa fecha.
  3. Aplica los mismos filtros de proveedor, almacén, artículo y estado que tenga el informe.

---

## Visual: Proveedor (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores disponibles en el modelo.
- **Funcionalidad:** Filtra las visualizaciones por proveedor para analizar la facturación o compras asociadas a un proveedor concreto.

---

## Visual: Empresa (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas/entidades para las que se registran facturas.
- **Funcionalidad:** Permite cambiar el contexto entre empresas para comparar o aislar la facturación por entidad.

---

## Visual: Empleado (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados relacionados con documentos de compra/facturación.
- **Funcionalidad:** Filtra por empleado responsable/gestor para analizar actividad por usuario interno.

---

## Visual: Almacén (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de almacenes/centros logísticos.
- **Funcionalidad:** Filtra la facturación/compras por almacén para identificar origen/destino de operaciones.

---

## Visual: Artículo (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Catálogo de artículos/productos.
- **Funcionalidad:** Permite analizar la facturación y compras por artículo concreto o por grupos de artículos.

---

## Visual: Estado de línea (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados posibles a nivel de línea de factura (por ejemplo: pendiente, recibido, facturado).
- **Funcionalidad:** Filtra las líneas mostradas en las tablas y totales según el estado operativo de cada línea.

---

## Visual: Estado de cabecera (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados de la cabecera de factura (por ejemplo: borrador, cerrado, rectificado).
- **Funcionalidad:** Permite segmentar el análisis entre facturas en diferentes estados administrativos.

---

## Visual: Facturación normal — Año actual (indicador)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de facturación de tipo normal correspondiente al año actual o al período filtrado.
- **Funcionalidad:** Mide el volumen de facturación normal en el contexto temporal seleccionado; sirve como referencia principal de ingresos/entradas contabilizadas.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes de facturas clasificadas como "normales" en el período actual.
- **Lógica:** 
  1. Filtrar documentos por tipo "normal".
  2. Aplicar el filtro temporal (año actual o rango seleccionado, y posible YTD).
  3. Sumar el importe total de las facturas resultantes.

---

## Visual: Facturación normal — Año anterior (indicador)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de facturación de tipo normal correspondiente al año anterior al seleccionado.
- **Funcionalidad:** Permite comparar la facturación normal actual frente al mismo periodo del año previo para análisis de variación interanual.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes de facturas normales en el periodo equivalente del año anterior.
- **Lógica:** 
  1. Trasladar el contexto temporal al periodo equivalente del año anterior.
  2. Filtrar por tipo "normal".
  3. Sumar los importes totales resultantes.

---

## Visual: Facturación rectificativa — Año actual (indicador)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de facturación rectificativa (notas rectificativas) del año actual o periodo seleccionado.
- **Funcionalidad:** Permite identificar el volumen de rectificaciones emitidas en el periodo y su impacto en la facturación neta.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes asociados a documentos rectificativos en el periodo actual.
- **Lógica:** 
  1. Filtrar documentos por clasificación "rectificativa".
  2. Aplicar el contexto temporal (año actual o rango/YTD).
  3. Sumar importes, considerando signos que puedan representar devoluciones o ajustes.

---

## Visual: Facturación rectificativa — Año anterior (indicador)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de facturación rectificativa correspondiente al año anterior.
- **Funcionalidad:** Facilita la comparación de ajustes y devoluciones entre periodos anuales.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes rectificativos en el periodo equivalente del año anterior.
- **Lógica:** 
  1. Ajustar el contexto temporal al periodo del año anterior.
  2. Filtrar por tipo "rectificativa".
  3. Sumar los importes resultantes.

---

## Visual: Facturación a acreedor — Año actual (indicador)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de facturación a acreedores en el año actual o periodo seleccionado.
- **Funcionalidad:** Mide importes que afectan a cuentas de acreedor; útil para conciliar pasivos y facturas aplicadas a proveedores.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de importes que se han asignado a acreedores en el periodo.
- **Lógica:** 
  1. Filtrar documentos o líneas marcadas como dirigidas a acreedor.
  2. Aplicar filtros de tiempo y otros slicers (proveedor, almacén, etc.).
  3. Agregar el importe total.

---

## Visual: Facturación a acreedor — Año anterior (indicador)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de facturación a acreedores correspondiente al año anterior.
- **Funcionalidad:** Permite evaluar la evolución de obligaciones con acreedores entre periodos anuales.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes a acreedores en el periodo equivalente del año anterior.
- **Lógica:** 
  1. Mover el contexto temporal al año anterior.
  2. Filtrar por marcadores que identifiquen operaciones a acreedor.
  3. Sumar importes.

---

## Visual: Tabla detallada de facturas
- **Tipo:** tabla / listado
- **Qué muestra:** Detalle de facturas con las columnas principales: identificador interno, número de factura, número de factura proveedor, fecha de emisión, fecha de actualización, descripción, proveedor, serie, tipo de factura, observaciones y total de la factura.
- **Funcionalidad:** Proporciona el detalle transaccional para auditoría y análisis granular; permite ordenar y filtrar por cualquier campo para investigar documentos concretos.

---

## Visual: Conteo de identificadores y números de factura (resumen)
- **Tipo:** tabla resumen / indicador compuesto
- **Qué muestra:** Agregados contables de identificadores y numeración de facturas que permiten ver el volumen de registros incluidos.
- **Funcionalidad:** Sirve para validar volúmenes (número de facturas procesadas) y detectar duplicidades o anomalías en la numeración.

---

## Visual: Selector de serie y tipo de factura (serie y tipo)
- **Tipo:** selector (slicer) / filtros combinados
- **Qué muestra:** Series documentales y tipos de factura disponibles (por ejemplo: ventas, compras, rectificativas).
- **Funcionalidad:** Filtra la información por serie y tipo para segmentar análisis por canal documental o naturaleza de la factura.

---

## Visual: Observaciones y descripción de factura (filtros contextuales)
- **Tipo:** campo de texto / columna en tabla
- **Qué muestra:** Observaciones y descripción asociadas a cada factura para contexto adicional.
- **Funcionalidad:** Permite identificar notas administrativas o comentarios asociados a facturas y facilita la búsqueda y clasificación manual.

---