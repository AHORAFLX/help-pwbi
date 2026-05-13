## Visual: Selector de cliente y empresa
- **Tipo:** *selector (filtro avanzado)*
- **Qué muestra:** Listado y campos identificativos de clientes y empresas (nombre de cliente/empresa, dirección, provincia, comunidad autónoma, código postal, país, tipo de cliente, estado de bloqueo, representante asignado, planta y almacén asociados).
- **Funcionalidad:** Permite filtrar todo el informe por cliente o por empresa. Se usa para acotar el análisis a uno o varios clientes/empresas concretos; al seleccionar un elemento, el resto de visualizaciones se actualizan por contexto de cliente/empresa seleccionado.

### Notas de uso
- Soporta selección múltiple para comparar clientes o agrupar la información por empresa.
- Incluye metadatos del cliente (tipo, representante, estado) para aplicar filtros compuestos desde este visual.

---

## Visual: Evolución mensual de facturación
- **Tipo:** *gráfico (serie temporal por mes)*
- **Qué muestra:** Importe total facturado agregado por mes a lo largo del periodo disponible.
- **Funcionalidad:** Analizar tendencias temporales, identificar estacionalidad y comparar meses. Permite interactuar (hover para ver importe por mes) y usar la selección de meses como filtro para el resto de visualizaciones.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de facturación en el periodo y granularidad mensual.
- **Lógica:**
  1. Agregación: suma del importe facturado a nivel de venta.
  2. Contexto temporal: desagregación por el nombre del mes según el calendario.
  3. Aplicación de filtros: respeta filtros de página (cliente, planta, artículo, etc.) para mostrar la serie correspondiente al subconjunto seleccionado.

---

## Visual: Facturación por planta (ranking)
- **Tipo:** *gráfico (barras de ranking)*
- **Qué muestra:** Importe total facturado por cada planta, ordenado para comparar la contribución de cada centro productivo/logístico.
- **Funcionalidad:** Identificar las plantas con mayor y menor facturación. Seleccionar una barra filtra el informe al contexto de esa planta para análisis detallado.

### Cálculo o lógica de la medida
- **Qué expresa:** Contribución de cada planta a la facturación total.
- **Lógica:**
  1. Suma del importe facturado por planta.
  2. Orden descendente para visualizar el ranking.
  3. Respeta los filtros de contexto (fecha, cliente, familia de artículo, etc.).

---

## Visual: Facturación por planta con segmentación avanzada
- **Tipo:** *gráfico (por planta con segmentaciones / filtros avanzados)*
- **Qué muestra:** Importe total facturado por planta con posibilidad de segmentar y filtrar por numerosas dimensiones (familias de artículo, marca, representante, estado de pedido, margen, etc.).
- **Funcionalidad:** Permite análisis multilayer por planta: por ejemplo, comparar la facturación de una planta por familia de producto o por representante. Sirve para aislar comportamientos por combinación de filtros complejos.

### Notas de uso
- Este visual incorpora muchos criterios de filtrado para explorar cortes finos de la facturación por planta.
- Útil para detectar variaciones por producto/marca dentro de la misma planta.

---

## Visual: Detalle de facturación por planta (tabla detallada)
- **Tipo:** *tabla / visualización tabular detallada*
- **Qué muestra:** Listado detallado de registros de facturación agrupados o filtrados por planta, con atributos extendidos (artículo y sus niveles de familia, marca, representante, estado del pedido, margen en el momento, etc.).
- **Funcionalidad:** Obtener el detalle transaccional o por línea para análisis, depuración o exportación. Permite aplicar una elevada cantidad de filtros para aislar las filas de interés.

### Notas de uso
- Diseñada para exportar datos o para inspección granular de la facturación por planta.
- Soporta ordenación por columnas y filtrar por múltiples dimensiones simultáneamente.

### Cálculo o lógica de la medida
- **Qué expresa:** Valores desagregados de facturación por las diferentes dimensiones mostradas.
- **Lógica:**
  1. Agregación o detalle según el nivel de visualización (suma por combinación de dimensiones o línea a línea).
  2. Aplicación de los filtros seleccionados en el informe.
  3. Muestra columnas informativas para identificar el contexto de cada registro (producto, familia, representante, estado).

---

## Visual: Selector de filas dinámicas (Filas Dinámicas)
- **Tipo:** *selector / control de configuración de matriz*
- **Qué muestra:** Opciones de dimensiones disponibles para usar como filas en una matriz o tabla dinámica del informe.
- **Funcionalidad:** Cambiar dinámicamente la dimensión que actúa como fila en la matriz de análisis sin necesidad de editar el informe. Facilita explorar la facturación por diferentes cortes (cliente, artículo, planta, representante, etc.).

---

## Visual: Selector de columnas dinámicas (Columnas Dinámicas)
- **Tipo:** *selector / control de configuración de matriz*
- **Qué muestra:** Opciones de dimensiones disponibles para usar como columnas en una matriz o tabla dinámica del informe.
- **Funcionalidad:** Permite pivotar la vista del informe cambiando qué dimensión aparece como columna (por ejemplo, periodo, familia de producto, estado del pedido). Facilita comparativas cruzadas sin modificar la estructura del informe.