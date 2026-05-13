A continuación se documentan las visualizaciones presentes en la página **V.GENERADOR INFORMES**, su propósito, uso y la lógica de las medidas asociadas cuando procede.

---

## Visual: Selector de cliente y empresa
- **Tipo:** selector (slicer) combinado
- **Qué muestra:** Permite filtrar el informe por *cliente* y por *empresa* asociada. Incluye atributos geográficos y de segmentación del cliente (país, comunidad autónoma, provincia, código postal, dirección), tipo de cliente, estado de bloqueo y planta/almacén asociados.
- **Funcionalidad:** 
  - Actúa como filtro principal para todas las visualizaciones de la página, restringiendo los datos mostrados al cliente(s) y/o empresa(s) seleccionados.
  - Permite realizar análisis a nivel de cliente o consolidado por empresa.
  - Al seleccionar un cliente también afecta a los detalles por pedido, representante y artículos relacionados.

### Cálculo o lógica de la medida
- **Qué expresa:** No es una medida numérica; es un filtro de contexto que propaga la selección a las medidas del resto del informe.
- **Lógica:** 
  1. Al seleccionar uno o varios clientes/empresas, se filtran las tablas de ventas, artículos y plantas por la clave de cliente y/o empresa.
  2. Las medidas agregadas (p. ej. facturación total) se recalculan en el contexto de ese filtro.

---

## Visual: Evolución mensual de facturación
- **Tipo:** gráfico (serie temporal: columnas/linea por mes)
- **Qué muestra:** Importe total facturado desglosado por mes del calendario, con los meses ordenados cronológicamente.
- **Funcionalidad:** 
  - Permite identificar estacionalidad y tendencias mensuales de facturación.
  - Sirve para comparar meses dentro del mismo año o entre años si se cruzan con filtros temporales adicionales (año, trimestre).
  - Es útil para detectar picos, caídas y para validar el impacto de promociones o eventos comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe total facturado para el periodo seleccionado.
- **Lógica:** 
  1. Suma de los importes facturados en las líneas de venta dentro del rango temporal y contexto de filtros activos.
  2. Agrupación por mes del calendario para presentar la serie temporal.
  3. Si existen filtros de cliente/empresa/planta/artículo se aplican antes de sumar.

---

## Visual: Facturación por planta (resumen)
- **Tipo:** gráfico (barras o columnas)
- **Qué muestra:** Importe total facturado por planta (centro productivo o centro logístico), mostrando la contribución de cada planta al total.
- **Funcionalidad:** 
  - Permite comparar la facturación entre plantas para conocer cuotas relativas y detectar plantas con mayor o menor actividad.
  - Sirve para priorizar análisis operativos y comerciales por centro.
  - Actúa como entrada para profundizar en una planta concreta (clic/selección para filtrar otras visualizaciones).

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de facturación atribuida a cada planta dentro del contexto del informe.
- **Lógica:** 
  1. Filtrado de ventas por planta.
  2. Agregación de importes facturados por planta.
  3. Ordenación por importe o por nombre de planta según configuración visual.

---

## Visual: Facturación por planta (detalle con múltiples filtros)
- **Tipo:** gráfico/tablas (detalle por planta con filtros aplicados)
- **Qué muestra:** Importe total facturado por planta con un conjunto extenso de filtros activos (atributos adicionales aplicados: hasta 28 filtros en el contexto).
- **Funcionalidad:** 
  - Ofrece un análisis más fino por planta aplicando múltiples dimensiones (por ejemplo: familia de artículos, representante, estado de pedido, almacén, marca, tipo de cliente).
  - Se utiliza para análisis ad hoc cuando se requiere intersectar muchas variables para explicar variaciones de facturación.

### Cálculo o lógica de la medida
- **Qué expresa:** Facturación por planta filtrada por múltiples dimensiones.
- **Lógica:** 
  1. Aplicación simultánea de los filtros seleccionados (cliente, familia de artículo, representante, estado de pedido, etc.).
  2. Agregación del importe facturado resultante por planta.
  3. Visualización ordenada según la granularidad requerida (puede incluir subtotales).

---

## Visual: Facturación por planta (vista con filtros ampliados)
- **Tipo:** gráfico o visualización avanzada (versión ampliada con más filtros)
- **Qué muestra:** Igual que las visualizaciones anteriores de facturación por planta, pero con un número aún mayor de filtros aplicados (hasta 38), aportando una vista extremadamente segmentada.
- **Funcionalidad:** 
  - Destinada a usuarios que realizan análisis muy específicos, donde es necesario cruzar muchas dimensiones (p. ej. combinar tipo de cliente, bloqueado, familias de producto a varios niveles, almacén, planta y representante).
  - Útil para auditorías internas y comprobación de anomalías en subconjuntos de datos muy pequeños.

### Cálculo o lógica de la medida
- **Qué expresa:** Facturación bajo un contexto de filtros muy granular.
- **Lógica:** 
  1. Combinación de todas las selecciones activas en el panel de filtros.
  2. Cálculo agregado de los importes facturados para las filas que cumplen todas las condiciones.
  3. Presentación por planta con posibilidad de ordenar por importe o por otra métrica de interés.

---

## Visual: Filas dinámicas (matriz/pivote configurable)
- **Tipo:** visual (matriz dinámica / tabla pivote)
- **Qué muestra:** Permite seleccionar dinámicamente qué dimensiones aparecen como filas en una matriz (por ejemplo: cliente, producto, familia, representante, planta).
- **Funcionalidad:** 
  - Ofrece flexibilidad para reconfigurar el eje de filas según la pregunta de negocio.
  - Facilita la exploración multidimensional sin necesidad de cambiar la página o crear nuevas visualizaciones.
  - Puede combinarse con las columnas dinámicas para crear vistas tipo pivot personalizadas.

### Cálculo o lógica de la medida
- **Qué expresa:** No es una medida única; es un contenedor para la agregación de medidas en función de las filas seleccionadas.
- **Lógica:** 
  1. El usuario elige una o varias dimensiones que se muestran como filas.
  2. Las medidas agregadas (facturación, unidades, margen) se calculan en el contexto de esas filas y del resto de filtros activos.
  3. La matriz muestra subtotales y totales según la configuración.

---

## Visual: Columnas dinámicas (pivot configurable por columnas)
- **Tipo:** visual (matriz dinámica / pivot de columnas)
- **Qué muestra:** Permite seleccionar dinámicamente qué dimensiones aparecen como columnas en una matriz (por ejemplo: año, mes, familia de producto, representante).
- **Funcionalidad:** 
  - Complementa las filas dinámicas para construir tablas pivote personalizadas.
  - Permite comparar la misma métrica (facturación, margen) a través de distintas dimensiones en el eje de columnas.
  - Facilita la generación de tablas listas para exportar o para análisis comparativo entre periodos o categorías.

### Cálculo o lógica de la medida
- **Qué expresa:** Actúa como estructura de presentación para las medidas agregadas en columnas.
- **Lógica:** 
  1. El usuario selecciona las dimensiones de columna.
  2. Las métricas del informe se re-agregan por la intersección entre filas dinámicas y columnas dinámicas.
  3. Soporta totales y subtotales según la configuración de la matriz.

---

### Medida usada recurrentemente: Importe total facturado
- **Qué expresa:** Valor monetario total de facturación generado por las ventas en el periodo y contexto seleccionados.
- **Lógica:** 
  1. Suma de los importes de las líneas de venta que representan facturación efectiva.
  2. Respeta el contexto de tiempo (año, trimestre, mes) y de los filtros aplicados (cliente, planta, artículo, representante, estado del pedido, etc.).
  3. Se utiliza como métrica principal en gráficos temporales, por planta y en matrices dinámicas.

---