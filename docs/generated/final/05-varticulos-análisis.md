## Página: V.ARTICULOS ANÁLISIS

Descripción: Esta página permite el análisis comparativo de artículos/productos mediante filtros laterales y selecciones duales (conjuntos A y B). Facilita la comparación de familias y artículos, así como la segmentación por cliente, representante, empresa, planta, provincia y periodo temporal (año/mes/YTD). Todas las visualizaciones actúan como filtros cruzados para acotar el análisis por los criterios seleccionados.

---

## Visual: Segmento de clientes por comportamiento de compra (A vs B)

- **Tipo:** visual (segmentación/agrupación de clientes)
- **Qué muestra:** Distribución de clientes según su comportamiento relativo a dos conjuntos de artículos o familias: clientes que compran solo el conjunto A, solo el conjunto B y los que compran ambos.
- **Funcionalidad:** Permite filtrar el resto del informe por el segmento de clientes seleccionado para comparar cómo responden distintos grupos de clientes a las selecciones A y B.

### Cálculo o lógica de la medida
- **Qué expresa:** Clasificación de clientes en tres grupos mutuamente excluyentes: compran A y no B; compran B y no A; compran A y B.
- **Lógica:** 
  1. Evaluación booleana por cliente de compra en el conjunto A.
  2. Evaluación booleana por cliente de compra en el conjunto B.
  3. Asignación de categoría según combinación de las evaluaciones:
     - Solo A: compra A = verdadero, compra B = falso.
     - Solo B: compra A = falso, compra B = verdadero.
     - A y B: compra A = verdadero, compra B = verdadero.

---

## Visual: Tipo de documento de venta

- **Tipo:** visual (selector/segmento)
- **Qué muestra:** Tipos de factura o documento de venta presentes en los datos (por ejemplo: factura, abono, proforma u otros tipos definidos en el sistema).
- **Funcionalidad:** Filtra las métricas del informe según el tipo de documento seleccionado para aislar análisis sobre facturación, abonos u otros documentos.

---

## Visual: Selector de familia (conjunto A) — Niveles jerárquicos

- **Tipo:** visual (filtro jerárquico / slicer)
- **Qué muestra:** Jerarquía de familias de producto para la selección del conjunto A, desde nivel 1 hasta nivel 5.
- **Funcionalidad:** Permite seleccionar uno o varios niveles/familias para definir el subconjunto A que se comparará en el análisis.

---

## Visual: Selector de artículo (conjunto A)

- **Tipo:** visual (filtro / slicer)
- **Qué muestra:** Lista de artículos disponibles para elegir como parte del conjunto A.
- **Funcionalidad:** Selección directa de artículo(s) para el conjunto A; afecta todas las visualizaciones de la página para comparar contra el conjunto B.

---

## Visual: Selector de clientes (lista)

- **Tipo:** visual (filtro / slicer)
- **Qué muestra:** Listado de clientes atendidos en los datos del informe.
- **Funcionalidad:** Filtra el análisis para enfocarlo en uno o varios clientes concretos.

---

## Visual: Selector de año

- **Tipo:** visual (filtro temporal / slicer)
- **Qué muestra:** Años disponibles en el calendario de datos.
- **Funcionalidad:** Acota el periodo analizado al año o años seleccionados; combinación con YTD activa permite vistas acumuladas por año.

---

## Visual: Selector de representante

- **Tipo:** visual (filtro / slicer)
- **Qué muestra:** Lista de representantes comerciales.
- **Funcionalidad:** Filtra los datos por responsable comercial para analizar rendimiento por representante.

---

## Visual: Selector de empresa

- **Tipo:** visual (filtro / slicer)
- **Qué muestra:** Entidades empresariales o empresas del grupo incluidas en los datos.
- **Funcionalidad:** Permite segmentar el análisis por empresa (útil en entornos multiempresa).

---

## Visual: Selector de familia (conjunto B) — Niveles jerárquicos

- **Tipo:** visual (filtro jerárquico / slicer)
- **Qué muestra:** Jerarquía de familias de producto para la selección del conjunto B, desde nivel 1 hasta nivel 5.
- **Funcionalidad:** Define el subconjunto B para la comparación contra el conjunto A.

---

## Visual: Selector de planta

- **Tipo:** visual (filtro / slicer)
- **Qué muestra:** Centros de producción o almacenes (plantas) asociados a las ventas.
- **Funcionalidad:** Filtra el análisis por planta para evaluar impacto geográfico o por centro logístico.

---

## Visual: Selector de artículo (conjunto B)

- **Tipo:** visual (filtro / slicer)
- **Qué muestra:** Lista de artículos disponibles para elegir como parte del conjunto B.
- **Funcionalidad:** Selección de artículo(s) para el conjunto B; se usa en la comparación A vs B.

---

## Visual: Selector de mes por nombre

- **Tipo:** visual (filtro temporal / slicer o eje temporal)
- **Qué muestra:** Nombres de mes (enero… diciembre) para filtrar o navegar por meses.
- **Funcionalidad:** Permite analizar periodos mensuales o acotar el análisis a meses concretos; se combina con el selector de año y el modo YTD.

---

## Visual: Selector de provincia

- **Tipo:** visual (filtro geográfico / slicer)
- **Qué muestra:** Provincias asociadas a las direcciones de clientes o ventas.
- **Funcionalidad:** Filtra datos por provincia para análisis geográfico de ventas y comportamiento de artículos.

---

## Visual: Filtrado por estado de facturación

- **Tipo:** visual (filtro / segmentador)
- **Qué muestra:** Estado de si la venta está facturada o no.
- **Funcionalidad:** Permite incluir o excluir transacciones no facturadas en los totales y comparativas; útil para distinguir entre pedidos/presupuestos y ventas efectivas.

---

## Visual: Facturación por familia de artículo (importe y cantidad)

- **Tipo:** visual (gráfico de barras/columnas o tabla gráfica)
- **Qué muestra:** Comparativa de *importe total facturado* y *cantidad total vendida* por familia de producto en el nivel 1.
- **Funcionalidad:** Visual central para identificar qué familias generan mayor facturación y volumen; soporta ordenación y selección para filtrar el resto del informe.

### Cálculo o lógica de la medida
- **Qué expresa:** 
  - *Importe total facturado*: volumen económico acumulado asociado a documentos de venta considerados facturados.
  - *Cantidad total*: unidades vendidas agregadas por familia.
- **Lógica:** 
  1. Sumar importes de las líneas de venta para registros marcados como facturados.
  2. Agregar unidades vendidas por familia en el periodo y filtros activos.
  3. Respetar los filtros aplicados por cliente, representante, empresa, planta, provincia, tipo de documento, año/mes y las selecciones A/B.

---

## Visual: Modo YTD (Acumulado año a la fecha)

- **Tipo:** visual (interruptor/selector temporal)
- **Qué muestra:** Indicador que activa la presentación de datos acumulados desde el inicio del año hasta la fecha o periodo seleccionado.
- **Funcionalidad:** Transforma las métricas temporales en valores acumulados año a la fecha; afecta principalmente a gráficas y KPIs temporales.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado de las métricas principales desde el primer día del año en curso hasta la fecha final del periodo seleccionado.
- **Lógica:** 
  1. Determinar fecha inicial: 1 de enero del año seleccionado.
  2. Agregar valores (importe, cantidad, etc.) para todas las fechas entre la fecha inicial y la fecha final del periodo activo.
  3. Aplicar los mismos filtros que rigen el informe (familias A/B, clientes, región, etc.).

---