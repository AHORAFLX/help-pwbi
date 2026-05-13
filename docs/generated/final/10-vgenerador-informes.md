## V.GENERADOR INFORMES

## Visual: Selector de clientes y empresas
- **Tipo:** selector / tabla
- **Qué muestra:** Listado de clientes agrupado por empresa con metadatos clave del cliente (país, comunidad autónoma, provincia, código postal, dirección, tipo de cliente, estado de bloqueo y almacén asociado).
- **Funcionalidad:** Permite seleccionar uno o varios clientes o empresas para filtrar el resto del informe. Sirve tanto para consultar información maestra del cliente como para limitar el análisis de ventas a los clientes seleccionados.

### Cálculo o lógica de la medida
- **Qué expresa:** No depende de una medida agregada; actúa como elemento de filtrado y visualización de atributos maestros del cliente.
- **Lógica:**  
  1. Muestra los registros de clientes disponibles en el modelo junto a la empresa asociada.  
  2. La selección de una fila aplica filtros contextuales al resto de visualizaciones del informe (ventas, plantas, artículos, representantes).  
  3. Campos de dirección y estado (bloqueado) se usan para comprobaciones operativas y segmentación.

---

## Visual: Evolución mensual de facturación
- **Tipo:** gráfico (serie temporal: línea o columnas)
- **Qué muestra:** Importe total facturado por mes a lo largo del periodo seleccionado, usando el nombre del mes para el eje temporal.
- **Funcionalidad:** Permite analizar tendencias mensuales de facturación, localizar picos o caídas y comparar periodos. También actúa como selector temporal para filtrar otras visualizaciones por mes.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe facturado por las ventas en el periodo/mes seleccionado.
- **Lógica:**  
  1. Agrega el importe de facturación de todas las filas de ventas asociadas al mes.  
  2. Respecta los filtros aplicados en la página (cliente, planta, artículo, representante, etc.).  
  3. Se presenta por orden cronológico según el calendario (nombre de mes).

---

## Visual: Facturación por planta (resumen)
- **Tipo:** gráfico (barras/columnas)
- **Qué muestra:** Total facturado por cada planta/productora para el conjunto de datos filtrado.
- **Funcionalidad:** Permite comparar la contribución de cada planta a la facturación total y detectar centros con mayor o menor volumen comercial. Sirve como base para análisis de rendimiento por ubicación.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe facturado agregado por planta.
- **Lógica:**  
  1. Agrupa las ventas por planta y suma el importe facturado por cada una.  
  2. Considera los filtros globales de la página (clientes, periodo, familias de artículo, representantes, etc.).  
  3. La interacción (clic en una planta) filtra el resto de visualizaciones al contexto de esa planta.

---

## Visual: Facturación por planta (detalle con filtros intermedios)
- **Tipo:** gráfico (barras/columnas con filtros aplicados)
- **Qué muestra:** Total facturado por planta para un subconjunto filtrado por múltiples dimensiones de negocio.
- **Funcionalidad:** Ofrece un análisis más granular de la facturación por planta cuando se aplican criterios adicionales (por ejemplo: familias de artículo, marcas, estado de pedidos, representante). Se utiliza para comparar plantas dentro de condiciones específicas de producto o estado comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe facturado por planta condicionada por un conjunto de filtros intermedios.
- **Lógica:**  
  1. Filtra el conjunto de ventas según los criterios activos (múltiples filtros aplicados en la visualización).  
  2. Suma el importe facturado por planta dentro de ese subconjunto.  
  3. Permite identificar diferencias de desempeño cuando se considera sólo una porción del negocio.

---

## Visual: Facturación por planta (detalle avanzado con filtros extendidos)
- **Tipo:** gráfico (barras/columnas con filtros avanzados)
- **Qué muestra:** Total facturado por planta para un subconjunto altamente segmentado, con un número elevado de filtros aplicados.
- **Funcionalidad:** Diseñado para análisis de alta especificidad (por ejemplo: familia de producto a varios niveles, marca, representante, estado de pedido y otras dimensiones). Facilita la identificación de oportunidades y problemas en segmentos concretos por planta.

### Cálculo o lógica de la medida
- **Qué expresa:** Agregado del importe facturado por planta considerando un conjunto amplio de condiciones y segmentaciones.
- **Lógica:**  
  1. Aplica un conjunto extenso de filtros que restringen el universo de ventas.  
  2. Calcula la suma del importe facturado por planta dentro de ese universo restringido.  
  3. Soporta comparativas entre plantas bajo condiciones comerciales muy concretas.

---

## Visual: Filas dinámicas (parámetro de filas)
- **Tipo:** selector (parámetro de dimensión)
- **Qué muestra:** Opciones de dimensiones disponibles para usar como filas en tablas o matrices dinámicas (por ejemplo: cliente, planta, familia de artículo, representante).
- **Funcionalidad:** Permite al usuario elegir de forma interactiva qué dimensión se utiliza como eje fila en la matriz o en informes dinámicos, cambiando la granularidad del análisis sin modificar el diseño del informe.

### Cálculo o lógica de la medida
- **Qué expresa:** Controla la dimensión de fila vigente en visualizaciones dinámicas vinculadas.
- **Lógica:**  
  1. Contiene una lista de dimensiones predefinidas.  
  2. La selección reemplaza la dimensión de fila en las tablas/matrices enlazadas, recalculando los agregados según la nueva dimensión.  
  3. Mantiene el contexto de los filtros ya aplicados en la página.

---

## Visual: Columnas dinámicas (parámetro de columnas)
- **Tipo:** selector (parámetro de dimensión)
- **Qué muestra:** Opciones de dimensiones disponibles para usar como columnas en tablas o matrices dinámicas (por ejemplo: año, trimestre, mes, familia de artículo).
- **Funcionalidad:** Permite pivotar la vista del informe cambiando la dimensión empleada como columna en la matriz o en visualizaciones de tabla, facilitando comparativas temporales o por categoría sin rehacer la visualización.

### Cálculo o lógica de la medida
- **Qué expresa:** Controla la dimensión de columna vigente en visualizaciones dinámicas vinculadas.
- **Lógica:**  
  1. Proporciona varias dimensiones posibles para la columna.  
  2. Al seleccionar una opción, la matriz o tabla actualiza sus columnas y recalcula los agregados según la nueva dimensión.  
  3. Funciona de forma combinada con las filas dinámicas para configurar pivotes ad hoc del análisis.