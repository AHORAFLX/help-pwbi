---

## Visual: Selector de columnas dinámicas de compras
- **Tipo:** selector (configurador de columnas dinámicas)
- **Qué muestra:** Permite elegir qué columnas de métricas de compras se mostrarán en la tabla principal o en los exportes.  
- **Funcionalidad:** Configura el conjunto de indicadores de compras visibles en las tablas/matrices del informe sin necesidad de modificar el diseño. Se usa para adaptar el informe a distintos análisis (valor, unidades, medias, líneas pendientes, etc.).

### Cálculo o lógica de la medida
- **Qué expresa:** No es una medida numérica; gestiona la lista de columnas activas para visualizaciones de tabla.  
- **Lógica:**  
  1. Presenta un listado de posibles métricas de compras.  
  2. Al activar una columna, esa métrica queda visible en las tablas que consumen la selección.  
  3. Desactivarlas oculta esas columnas en las tablas asociadas.

---

## Visual: Matriz proveedores × empresa (con 28 filtros)
- **Tipo:** gráfico / tabla (matriz)
- **Qué muestra:** Desglose de proveedores por empresa con métricas clave de compras: total facturado, facturación del año en curso y líneas pendientes de facturar.  
- **Funcionalidad:** Permite analizar el comportamiento de compras por proveedor y por empresa, ordenar y filtrar por cualquiera de las métricas para identificar proveedores relevantes o con incidencias (por ejemplo, muchas líneas pendientes).

### Cálculo o lógica de las medidas asociadas
- **Qué expresan:**  
  - *Total facturado:* suma de importes de compras.  
  - *Facturación año actual:* suma de importes filtrados por el año vigente.  
  - *Líneas pendientes de facturar:* suma de importe/contador de líneas aún no facturadas.  
- **Lógica:**  
  1. Agregar datos de compras por proveedor y empresa.  
  2. Aplicar filtros temporales según la medida (p. ej., año actual).  
  3. Contabilizar o sumar importes para líneas pendientes según el estado de la línea.

---

## Visual: Lista de proveedores por empresa (filtro reducido)
- **Tipo:** lista / tabla
- **Qué muestra:** Relación de proveedores por empresa con métricas seleccionadas de facturación y pendientes, con menor número de filtros aplicados para análisis puntuales.  
- **Funcionalidad:** Uso rápido para selección o inspección de un proveedor concreto dentro de una empresa, útil como paso previo a profundizar en otra página del informe.

### Cálculo o lógica de las medidas asociadas
- **Qué expresan:** Mismas métricas funcionales que en la matriz (total facturado, facturación año actual, líneas pendientes).  
- **Lógica:** Filtrado más estricto en contexto (pocos filtros) para mostrar datos directos por proveedor.

---

## Visual: Lista compacta proveedores × empresa (vista alternativa)
- **Tipo:** tabla / tarjeta compacta
- **Qué muestra:** Vista alternativa de proveedores por empresa con las métricas prioritarias de compras: total facturado, facturado en el año y líneas pendientes.  
- **Funcionalidad:** Versión compacta pensada para pantallas reducidas o para comparar rápidamente varios proveedores sin mostrar todos los desgloses.

---

## Visual: Selector de filas dinámicas de compras
- **Tipo:** selector (configurador de filas dinámicas)
- **Qué muestra:** Permite seleccionar las dimensiones de fila que formarán la estructura de informes tabulares (por ejemplo: proveedor, artículo, categoría).  
- **Funcionalidad:** Cambia la granularidad del análisis en tablas y matrices; con ello se adapta la vista a nivel de detalle requerido por el usuario (alto nivel: proveedor; detalle: artículo/linea).

### Cálculo o lógica de la medida
- **Qué expresa:** Controla la dimensión por la que agrupar las métricas en las tablas.  
- **Lógica:**  
  1. Lista de dimensiones posibles para filas.  
  2. Al seleccionar una dimensión, las tablas/matrices reagrupan los cálculos por esa dimensión.  
  3. Permite combinar con el selector de columnas para vistas ad-hoc.

---

## Visual: Gráfico mensual de compras por medida seleccionable
- **Tipo:** gráfico (serie temporal mensual, columnas/lineas)
- **Qué muestra:** Evolución mensual de las principales métricas de compras: total facturado, facturación año actual y anterior, facturación por tipo (acreedor/normal), unidades compradas actuales y anteriores, medias por proveedor/artículo, líneas pendientes y retrasadas, y número de proveedores activos en el año.  
- **Funcionalidad:** Analizar tendencias temporales y estacionalidad; comparar año actual vs año anterior; detectar meses con picos de compras, aumentos en líneas pendientes o variaciones en unidades medias.

### Cálculo o lógica de las medidas principales (resumen funcional)
- **Facturación del año actual / año anterior**
  - **Qué expresa:** Importe total de compras para el periodo anual correspondiente.  
  - **Lógica:** Sumar importes de facturas filtradas por el año seleccionado (actual o anterior).
- **Total facturado**
  - **Qué expresa:** Suma acumulada o mensual según la visualización, del importe de compras.  
  - **Lógica:** Agregar importes por mes y nivel temporal seleccionado.
- **Facturado por tipo (acreedor / normal)**
  - **Qué expresa:** Desglose del importe según la tipología de factura.  
  - **Lógica:** Filtrar y sumar importes por clasificación de documento.
- **Compra unidades (actual / anterior)**
  - **Qué expresa:** Volumen en unidades compradas por mes y año comparado.  
  - **Lógica:** Suma de unidades físicas registradas en las líneas de compra por periodo.
- **Media compra por proveedor (valor / Uds)**
  - **Qué expresa:** Promedio de compra por proveedor en valor o unidades.  
  - **Lógica:** Dividir el importe total (o unidades) entre el número de proveedores relevantes en el periodo.
- **Media compra por artículo (valor)**
  - **Qué expresa:** Ticket medio por artículo facturado en el periodo.  
  - **Lógica:** Dividir importe por número de líneas o por unidades según definición de ticket medio.
- **Líneas pendientes y líneas retrasadas (valor / Uds)**
  - **Qué expresa:** Volumen y valor de líneas que siguen sin facturar (pendientes) o con retraso respecto a fecha prevista.  
  - **Lógica:** Filtrar líneas por estado (pendiente) o por fecha de entrega/recepción vs fecha prevista (retrasadas) y sumar importes/uds.
- **Número de proveedores año actual**
  - **Qué expresa:** Cuenta de proveedores con actividad de compra en el año vigente.  
  - **Lógica:** Contar proveedores distintos con facturación en el periodo.

---

## Visual: Matriz proveedores × empresa (vista ampliada con 38 filtros)
- **Tipo:** tabla / matriz amplia
- **Qué muestra:** Desglose de proveedores por empresa con las mismas métricas de compras que las otras matrices, pero con un conjunto de filtros más amplio aplicado a la visualización para análisis muy segmentados.  
- **Funcionalidad:** Permite realizar búsquedas y análisis finos añadiendo múltiples criterios (departamento, familia, estado de línea, periodo, etc.). Ideal para auditorías y revisiones detalladas.

### Consideraciones de uso
- Combinar los selectores de *columnas dinámicas* y *filas dinámicas* con esta matriz para construir tableros ad-hoc.  
- Utilizar el gráfico mensual para detectar tendencias y, a continuación, filtrar la matriz por el mes o periodo de interés para profundidad.  
- Revisar las métricas de líneas pendientes y retrasadas para priorizar acciones operativas sobre proveedores.

---