---

## Visual: Columnas dinámicas de compras
- **Tipo:** *matriz / tabla dinámica (columnas configurables)*
- **Qué muestra:** Permite pivotar la información de compras mostrando columnas configurables según dimensiones y métricas seleccionadas. Se utiliza para ver distintas métricas (por ejemplo, importes, unidades, medias) como columnas frente a la granularidad elegida en filas.
- **Funcionalidad:**  
  - Actúa como control central para elegir qué indicadores aparecen como columnas en el informe.  
  - Facilita comparaciones cruzadas (p. ej., importe vs unidades, año actual vs año anterior) sin cambiar la estructura de filas.  
  - Se emplea para exportar vistas personalizadas de datos de compras.

### Cálculo o lógica de la medida
- **Qué expresa:** Agregaciones de compras (suma de importes, suma de unidades, medias) según el contexto de filas y filtros.
- **Lógica:**  
  1. La tabla toma la dimensión de filas seleccionada y aplica el conjunto de columnas dinámicas configuradas.  
  2. Cada columna es una agregación (suma, promedio, conteo) calculada en el contexto de fila y filtros activos.  
  3. Las columnas pueden incluir comparativas temporales (año actual vs anterior) si se seleccionan.

---

## Visual: Filas dinámicas de compras
- **Tipo:** *selector / configurador de filas para matriz*
- **Qué muestra:** Control para seleccionar la dimensión que se mostrará como filas en las matrices y tablas de compras (por ejemplo: artículo, familia, proveedor, centro).
- **Funcionalidad:**  
  - Define la granularidad de las tablas dinámicas del informe.  
  - Permite cambiar rápidamente el eje de análisis sin recargar el informe.  
  - Se utiliza conjuntamente con las columnas dinámicas para construir vistas ad-hoc.

---

## Visual: Selector de proveedor y empresa
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de proveedores y empresas para filtrar todo el informe según proveedor(es) y entidad(es) jurídica(s).
- **Funcionalidad:**  
  - Filtra el resto de visualizaciones por proveedor y/o empresa seleccionada.  
  - Permite análisis por proveedor individual o agrupado y segmentación por empresa.  
  - Posibilidad de selección múltiple para comparar o agregar resultados entre proveedores/empresas.

---

## Visual: Resumen por proveedor y empresa (tabla agregada)
- **Tipo:** *tabla / visual tabular resumen*
- **Qué muestra:** Métricas clave de compras por combinación proveedor–empresa, incluyendo importe total facturado, facturación del año en curso y líneas pendientes de facturación.
- **Funcionalidad:**  
  - Muestra un listado de proveedores con las métricas principales para priorizar seguimiento.  
  - Permite ordenar y filtrar por importe, evolución anual y volumen de líneas pendientes.  
  - Sirve como base para identificar proveedores con mayor impacto en el gasto o con incidencias (pendientes/retrasos).

### Cálculo o lógica de la medida
- **Qué expresa:** Indicadores agregados por proveedor y empresa: importe total comprado, importe del año actual y cuantificación de líneas aún pendientes de facturar.
- **Lógica:**  
  1. *Importe total* = suma de importes de todas las facturas/compras en el periodo seleccionado.  
  2. *Importe año actual* = suma de importes filtrada por el año en curso según calendario.  
  3. *Líneas pendientes* = conteo o suma de importes/uds de posiciones de compra todavía sin facturar (estado pendiente).  
  4. Todas las medidas respetan los filtros aplicados (proveedor, empresa, periodo, etc.).

---

## Visual: Análisis comparativo de proveedores/empresa (gráfico)
- **Tipo:** *gráfico de barras/columnas (comparación por proveedor/empresa)*
- **Qué muestra:** Comparativa visual de las principales métricas de compras entre proveedores o empresas: facturación total, facturación del año actual y volumen de líneas pendientes.
- **Funcionalidad:**  
  - Facilita la visualización rápida de los mayores proveedores por volumen y su comportamiento reciente.  
  - Permite detectar desviaciones y concentraciones de gasto.  
  - Integra interacción con los selectores para aplicar cortes temporales o por empresa.

---

## Visual: Evolución mensual de indicadores de compras
- **Tipo:** *gráfico de líneas/columnas (serie temporal por mes)*
- **Qué muestra:** Evolución por mes de múltiples indicadores de compras, tales como: facturación total, facturación año actual y año anterior, importes facturados por tipo (acreedor/normal), unidades compradas (actual y anterior), medias de compra por proveedor y por artículo, líneas pendientes y líneas retrasadas, y número de proveedores activos en el año actual.
- **Funcionalidad:**  
  - Permite analizar tendencias mensuales y estacionalidad en compras.  
  - Facilita comparaciones año a año y la identificación de meses con mayor volumen o incidencias (pendientes/retrasadas).  
  - Soporta selección de una o varias series para ver detalles y comparar comportamientos entre indicadores.

### Cálculo o lógica de la medida
- **Qué expresa:** Series temporales agregadas por mes para cada indicador relevante de compras.
- **Lógica:**  
  1. *Eje temporal* = meses del calendario según el contexto seleccionado.  
  2. *Facturación total* = suma de importes por mes.  
  3. *Facturación año actual / año anterior* = suma filtrada por el año correspondiente, alineada por mes para comparación.  
  4. *Facturado por tipo (acreedor/normal)* = suma de importes segmentada por modalidad de facturación.  
  5. *Unidades compradas (actual/anterior)* = suma de unidades por mes y año.  
  6. *Medias de compra* = promedio de importe por proveedor facturado o promedio por artículo, calculado como total importe dividido entre número de proveedores o número de artículos en el periodo.  
  7. *Líneas pendientes / líneas retrasadas* = suma de importes o unidades de líneas en estado pendiente o con fecha vencida respectivamente.  
  8. *Número de proveedores activos año actual* = conteo distinto de proveedores con actividad en el año en curso.  
  9. Todas las series respetan el contexto de filtros (empresa, proveedor, periodo) y están calculadas por mes para permitir comparativas directas.

---

## Visual: Detalle por proveedor y empresa (vista filtrada)
- **Tipo:** *vista/tablas complementarias por proveedor–empresa con filtros específicos*
- **Qué muestra:** Listados detallados o subreportes filtrados por proveedor y empresa con los indicadores de facturación, facturación del año, y líneas pendientes.
- **Funcionalidad:**  
  - Proporciona el detalle transaccional o agregados por subsegmento para análisis operativo.  
  - Se utiliza para profundizar en los proveedores identificados en los resúmenes y en el gráfico de evolución.  
  - Soporta filtros adicionales para aislar periodos, estados de línea o tipos de facturación.

---