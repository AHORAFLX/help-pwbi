## Página: V.RENTABILIDAD GRÁFICOS

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de provincias disponibles para filtrar el informe.
- **Funcionalidad:** Permite segmentar todos los gráficos de la página por provincia. Al seleccionar una o varias provincias, se actualizan las visualizaciones relacionadas con ventas, coste y rentabilidad para mostrar únicamente los datos correspondientes a esas ubicaciones.

---

## Visual: Selector de cliente (listado)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes disponibles para filtrar el análisis.
- **Funcionalidad:** Filtra el resto de visualizaciones por cliente o conjunto de clientes. Útil para aislar la rentabilidad, facturación y coste asociados a clientes concretos y para realizar análisis comparativos entre clientes seleccionados.

---

## Visual: Selector de tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de factura (por ejemplo: factura normal, rectificativa, abono) disponibles en el conjunto de datos.
- **Funcionalidad:** Permite incluir o excluir tipos de documento en el cálculo de facturación y rentabilidad, afectando a medidas de importe facturado, coste y margen.

---

## Visual: Rentabilidad por representante
- **Tipo:** gráfico (probablemente barras)
- **Qué muestra:** Rentabilidad por representante comercial, expresada como porcentaje de margen sobre ventas.
- **Funcionalidad:** Permite comparar el rendimiento comercial de los representantes. Al seleccionar una barra (representante) se filtran las demás visualizaciones por ese representante para analizar clientes, artículos y medidas asociadas a su cartera.
### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad por representante como *margen sobre ventas (%)*, indicando la proporción de beneficio respecto a la facturación generada por cada representante.
- **Lógica:**
  1. Suma de importe vendido para las ventas atribuidas al representante.
  2. Suma del coste asociado a esas ventas en el momento de análisis.
  3. Cálculo del margen = (VendidoTotal − CosteMomentoTotal).
  4. Conversión a porcentaje = (margen / VendidoTotal) * 100.

---

## Visual: Rentabilidad por familia de artículo
- **Tipo:** gráfico (probablemente barras o columnas agrupadas)
- **Qué muestra:** Rentabilidad agregada por la primera familia de producto (nivel 1), expresada como porcentaje de margen sobre ventas.
- **Funcionalidad:** Identifica qué familias de producto aportan más o menos margen. Sirve para priorizar gestión de surtido, acciones comerciales o revisión de precios por familia.
### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad de la familia como *margen sobre ventas (%)* por familia de producto.
- **Lógica:**
  1. Agregación de ventas por familia.
  2. Agregación de costes asociados por familia.
  3. Cálculo del margen absoluto y conversión a porcentaje respecto a las ventas de la familia.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de plantas o centros logísticos/fábricas.
- **Funcionalidad:** Filtra las ventas y costes por planta, permitiendo analizar la rentabilidad por centro de producción o distribución.

---

## Visual: Indicador de importe facturado
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total facturado (valor monetario) en el periodo filtrado.
- **Funcionalidad:** Muestra de forma inmediata el volumen de facturación actual según los filtros aplicados (cliente, provincia, representante, planta, periodo). Sirve como referencia para comparar con coste y margen.

---

## Visual: Selector de representante (slicer)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales para selección.
- **Funcionalidad:** Alternativa al gráfico de representantes para filtrar por representante sin seleccionar una barra; afecta a todas las visualizaciones que soportan contexto de representante.

---

## Visual: Indicador acumulado año hasta la fecha (YTD)
- **Tipo:** KPI / tarjeta (Year-to-Date)
- **Qué muestra:** Total acumulado del indicador principal (por ejemplo facturación o margen) desde el inicio del año hasta la fecha seleccionada.
- **Funcionalidad:** Permite comparar rendimiento actual con periodos anuales; al activar el YTD se obtiene una visión acumulada que facilita seguimiento de objetivos y tendencias anuales.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empresas o sociedades del grupo.
- **Funcionalidad:** Filtra datos por empresa para comparar rendimientos entre sociedades o consolidados.

---

## Visual: Tabla / gráfico de rentabilidad por cliente
- **Tipo:** gráfico o tabla (lista ordenada)
- **Qué muestra:** Rentabilidad por cliente, mostrando clientes y su rentabilidad asociada, probablemente con importe vendido y margen.
- **Funcionalidad:** Permite detectar clientes más y menos rentables, y sirve para priorizar acciones comerciales o análisis de pricing por cliente. Se puede ordenar por facturación, margen absoluto o porcentaje de rentabilidad.

---

## Visual: Serie temporal de margen y ventas por año/mes
- **Tipo:** gráfico (líneas o columnas apiladas por tiempo)
- **Qué muestra:** Evolución mensual y anual de:
  - *Margen sobre coste en el momento* (MargenCostoMomento),
  - *Importe vendido total*,
  - *Coste en el momento total*.
  La dimensión temporal está formada por año y nombre de mes.
- **Funcionalidad:** Muestra la tendencia temporal de ventas, coste y margen. Permite comparar años y ver estacionalidad por mes. Al seleccionar un año o mes, el resto de visualizaciones se ajustan al periodo elegido.
### Cálculo o lógica de las medidas mostradas
- **Qué expresa cada medida:**
  - *Margen sobre coste en el momento:* Margen calculado tomando el coste vigente en el momento de análisis; expresado como valor monetario o porcentaje.
  - *Importe vendido total:* Suma de ventas facturadas en el periodo.
  - *Coste en el momento total:* Coste agregado de las ventas según el coste actual registrado.
- **Lógica:**
  1. Agrupar datos por año y mes.
  2. Calcular VendidoTotal y CosteMomentoTotal por periodo.
  3. Derivar el margen = VendidoTotal − CosteMomentoTotal.
  4. Opcional: convertir margen a porcentaje respecto a VendidoTotal.

---

## Visual: Selector de mes (nombre del mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de meses por su nombre (enero, febrero, ...).
- **Funcionalidad:** Filtra las visualizaciones por mes específico, útil para comparar meses entre años o para analizar un mes concreto en términos de facturación, coste y rentabilidad.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles en los datos.
- **Funcionalidad:** Filtra todas las visualizaciones por año; combinado con el selector de mes o la serie temporal permite comparar años completos o periodos específicos.

---

## Visual: Rentabilidad por artículo (detalle)
- **Tipo:** gráfico o tabla (detalle por artículo)
- **Qué muestra:** Rentabilidad por artículo individual, mostrando artículo y su rentabilidad asociada (porcentaje y/o margen absoluto).
- **Funcionalidad:** Permite identificar artículos con alta o baja rentabilidad a nivel SKU. Útil para decisiones de surtido, promociones y revisión de costes o precios por artículo.
### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad por artículo como *margen sobre ventas (%)* por unidad o SKU.
- **Lógica:**
  1. Sumar ventas por artículo en el periodo filtrado.
  2. Sumar coste por artículo según coste en el momento.
  3. Calcular margen absoluto y porcentaje respecto a las ventas del artículo.

---