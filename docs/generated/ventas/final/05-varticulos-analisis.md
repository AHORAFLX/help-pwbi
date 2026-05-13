## Visual: Clientes y comportamiento de compra (segmentación A/B)
- **Tipo:** gráfico (tabla/matriz)
- **Qué muestra:** listado de clientes junto con su clasificación según comportamiento de compra: *compran solo A*, *compran solo B* o *compran A y B*.
- **Funcionalidad:** permite identificar y segmentar clientes por su patrón de compra entre dos conjuntos de artículos (A vs B). Se utiliza para filtrar el resto del informe sobre clientes concretos según su comportamiento y para analizar si determinadas familias o artículos generan clientes exclusivos o compartidos.

### Cálculo o lógica de la medida
- **Qué expresa:** clasificación binaria de relación cliente–artículo (exclusivo A, exclusivo B, ambos).
- **Lógica:**
  1. Evaluar, por cliente, la existencia de compras en el conjunto A y en el conjunto B.
  2. Asignar categoría:
     - *Compran A no B* si hay compras en A y ninguna en B.
     - *Compran B no A* si hay compras en B y ninguna en A.
     - *Compran A y B* si existen compras en ambos conjuntos.

---

## Visual: Tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** los distintos tipos de factura disponibles (por ejemplo: factura, abono, proforma) para filtrar los datos de ventas.
- **Funcionalidad:** controlar el alcance del análisis configurando qué tipos de documento se consideran en los cálculos de importe y cantidad. Útil para excluir abonos o incluir solo facturas cerradas.

---

## Visual: Filtro A — Niveles de familia (Familia A)
- **Tipo:** selector (slicer)
- **Qué muestra:** jerarquía de familias de producto (nivel 1 a nivel 5) para la selección del conjunto A.
- **Funcionalidad:** permite definir el conjunto A de productos mediante selección por niveles de familia, desde el nivel más general hasta categorías muy concretas. Afecta comparaciones y segmentaciones basadas en la selección A.

---

## Visual: Filtro A — Artículo (Artículo A)
- **Tipo:** selector (slicer)
- **Qué muestra:** listado de artículos disponibles para asignar al conjunto A.
- **Funcionalidad:** seleccionar uno o varios artículos concretos que constituyen el subconjunto A para comparar frente al subconjunto B o para filtrar métricas de ventas por artículo.

---

## Visual: Selector de clientes (lista de clientes)
- **Tipo:** selector (slicer)
- **Qué muestra:** listado completo de clientes para filtrar el análisis.
- **Funcionalidad:** limitar el informe a clientes concretos para análisis individual o a grupos de clientes seleccionados manualmente.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** años disponibles en el calendario de ventas.
- **Funcionalidad:** seleccionar el año o años a analizar. Afecta a todas las medidas temporales del informe (importe facturado, cantidad, comparativas YTD, etc.).

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** lista de representantes comerciales.
- **Funcionalidad:** filtrar datos por representante para analizar desempeño por fuerza comercial o para comparar territorios y carteras de clientes.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** empresas o sociedades del grupo.
- **Funcionalidad:** seleccionar la unidad legal o empresa para aislar análisis por entidad y comparar comportamiento entre empresas.

---

## Visual: Filtro B — Niveles de familia (Familia B)
- **Tipo:** selector (slicer)
- **Qué muestra:** jerarquía de familias de producto (nivel 1 a nivel 5) para la selección del conjunto B.
- **Funcionalidad:** permite definir el conjunto B de productos mediante selección por niveles de familia, usado en comparativas A vs B y en análisis de solapamiento de clientes.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** listado de plantas o centros productivos/logísticos.
- **Funcionalidad:** filtrar las ventas y disponibilidad por planta para analizar origen de suministro o rendimiento por centro.

---

## Visual: Filtro B — Artículo (Artículo B)
- **Tipo:** selector (slicer)
- **Qué muestra:** listado de artículos disponibles para asignar al conjunto B.
- **Funcionalidad:** seleccionar artículos que forman el subconjunto B para comparativas directas con el subconjunto A.

---

## Visual: Selector de mes (Nombre de mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** nombres de los meses para filtrar por período mensual.
- **Funcionalidad:** acotar el análisis a meses concretos para comparar estacionalidad, campañas o periodos de promoción.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** provincias geográficas de clientes o entregas.
- **Funcionalidad:** segmentar ventas por área geográfica para análisis territorial y detección de zonas con mayor penetración de A/B.

---

## Visual: Estado de facturación (Facturada)
- **Tipo:** selector (slicer)
- **Qué muestra:** estado de las líneas/ documentos indicando si están facturados o no.
- **Funcionalidad:** incluir o excluir del análisis solo las transacciones efectivamente facturadas, evitando considerar documentos en curso o no facturados.

---

## Visual: Ventas por familia (Importe y cantidad)
- **Tipo:** gráfico (barra/columna con líneas auxiliares)
- **Qué muestra:** comparación del *importe total facturado* y de la *cantidad total vendida* por *familia de artículos (nivel 1)*.
- **Funcionalidad:** identificar qué familias generan mayor facturación y volumen. Sirve para priorizar familias, detectar mix de producto y comparar rendimiento en importe vs unidades.

### Cálculo o lógica de la medida
- **Qué expresa:** magnitudes agregadas de ventas por familia.
- **Lógica:**
  1. *Importe total facturado*: suma del importe de las líneas de venta que cumplen los filtros de fecha, tipo de documento y estado (facturado).
  2. *Cantidad total*: suma de unidades vendidas en las mismas líneas consideradas.
  3. Las series se segmentan por familia de nivel 1 y respetan las selecciones de filtros A y B, cliente, representante y periodo.

---

## Visual: Toggle YTD (Acumulado año hasta la fecha)
- **Tipo:** selector (slicer)
- **Qué muestra:** opción para activar o desactivar el cálculo *Year-To-Date* (acumulado desde inicio de año hasta la fecha seleccionada).
- **Funcionalidad:** alternar entre valores periódicos (mes, año completo) y valores acumulados YTD para comparar rendimiento acumulado versus periodo equivalente. Cuando está activo, las métricas se muestran acumuladas desde el inicio del año seleccionado hasta la fecha final del periodo.