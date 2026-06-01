## Página: V.ARTICULOS ANÁLISIS

---

## Visual: Clientes según comportamiento de compra (A vs B)
- **Tipo:** gráfico / segmentación por categoría
- **Qué muestra:** Clasificación de clientes según su comportamiento de compra entre dos grupos de artículos (clientes que compran solo A, solo B, ambos).
- **Funcionalidad:** Permite identificar segmentos de clientes por patrón de compra para comparar comportamientos y filtrar el resto del informe por cada segmento. Al seleccionar una categoría se actualizan las demás visualizaciones del informe para ese subconjunto de clientes.

---

## Visual: Tipo de factura
- **Tipo:** selector (slicer) / gráfico de categoría
- **Qué muestra:** Distribución por tipo de documento comercial (por ejemplo: factura, abono, rectificativa).
- **Funcionalidad:** Filtra el análisis por tipo de documento, permitiendo incluir o excluir ciertos tipos de registro en las métricas de ventas y cantidades. Útil para comparar solo facturas frente a todos los documentos.

---

## Visual: Filtro de familia de producto (Conjunto A: niveles 1 y 2)
- **Tipo:** selector (slicer) jerárquico
- **Qué muestra:** Niveles superiores de la jerarquía de familia de producto para el conjunto A (nivel 1 y nivel 2, con soporte para niveles adicionales).
- **Funcionalidad:** Permite filtrar el informe por ramas de la clasificación de producto en el conjunto A. Soporta selección por nivel para analizar agregados por familias completas o por subfamilias concretas.

---

## Visual: Selector de artículo (Conjunto A)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos pertenecientes al conjunto A.
- **Funcionalidad:** Filtra el informe al nivel de artículo para analizar ventas y cantidades específicas de un producto concreto en el conjunto A.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de clientes disponibles en el informe.
- **Funcionalidad:** Permite seleccionar uno o varios clientes para segmentar las métricas de ventas, cantidades y comportamiento. Sirve para análisis por cuenta cliente.

---

## Visual: Selector de año
- **Tipo:** selector (slicer) temporal
- **Qué muestra:** Años disponibles en la dimensión calendario.
- **Funcionalidad:** Filtra el análisis por año natural. Es el control principal para comparar periodos anuales o para activar cálculos acumulados por año.

---

## Visual: Selector de representante comercial
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes o comerciales responsables de cuentas.
- **Funcionalidad:** Permite segmentar ventas y comportamiento de clientes por responsable comercial para evaluar desempeño por representante.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o sociedades que forman parte del ámbito del informe.
- **Funcionalidad:** Filtra los datos por empresa, permitiendo comparar resultados entre diferentes entidades jurídicas o unidades de negocio.

---

## Visual: Filtro de familia de producto (Conjunto B: niveles 1 y 2)
- **Tipo:** selector (slicer) jerárquico
- **Qué muestra:** Niveles superiores de la jerarquía de familia de producto para el conjunto B (nivel 1 y nivel 2, con soporte para niveles adicionales).
- **Funcionalidad:** Permite filtrar el informe por familias del conjunto B de productos, facilitando la comparación entre los conjuntos A y B o análisis aislado del conjunto B.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Plantas o centros productivos/almacenes implicados en la operativa.
- **Funcionalidad:** Filtra las métricas por ubicación física de fabricación o distribución, útil para analizar rendimiento por planta.

---

## Visual: Selector de artículo (Conjunto B)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos pertenecientes al conjunto B.
- **Funcionalidad:** Filtra el informe al nivel de artículo para analizar ventas y cantidades específicas del conjunto B.

---

## Visual: Selector de mes (nombre)
- **Tipo:** selector (slicer) temporal / eje temporal
- **Qué muestra:** Meses del año en formato de nombre (enero, febrero, ...).
- **Funcionalidad:** Permite filtrar por mes natural o utilizarse como eje para visualizaciones temporales que muestran tendencias mensuales. Facilita análisis estacional y comparaciones mes a mes.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer) geográfico
- **Qué muestra:** Provincias de los clientes o de la operativa comercial.
- **Funcionalidad:** Filtra las métricas por ámbito geográfico subnacional para análisis territorial de ventas y penetración de producto.

---

## Visual: Indicador de facturación efectiva (facturada / no facturada)
- **Tipo:** selector (slicer) binario
- **Qué muestra:** Indica si los registros de ventas están marcados como facturados o no.
- **Funcionalidad:** Permite incluir o excluir del análisis las operaciones todavía no facturadas. Es útil para separar facturación realizada de pedidos o entregas pendientes de factura.

---

## Visual: Ventas por familia de artículo (importe y cantidad)
- **Tipo:** gráfico (barra o columna con medida doble)
- **Qué muestra:** Comparativa de *importe total facturado* y *cantidad total* por nivel 1 de la familia de artículos.
- **Funcionalidad:** Permite identificar qué familias generan mayor facturación y en qué volumen físico se venden. Soporta ordenación, selección de una familia para filtrar el resto del informe y drill-down mediante los filtros de jerarquía de familias.

### Cálculo o lógica de la medida
- **Qué expresa:**  
  - *Facturación total:* suma monetaria de los importes facturados en el periodo y contexto seleccionados.  
  - *Cantidad total:* suma de las unidades vendidas en el periodo y contexto seleccionados.
- **Lógica:**  
  1. Agregar los registros de ventas en el contexto de filtros aplicados (cliente, artículo, fecha, empresa, etc.).  
  2. Sumar el importe de cada línea para obtener la facturación total.  
  3. Sumar las unidades de cada línea para obtener la cantidad total.  
  4. Presentar ambas métricas por familia de producto (nivel 1) usando la jerarquía de familias para el agrupamiento.

---

## Visual: Indicador YTD (Año acumulado)
- **Tipo:** selector / indicador temporal
- **Qué muestra:** Estado o filtro de acumulado hasta la fecha (Year-To-Date) según el año seleccionado.
- **Funcionalidad:** Activa o interpreta las medidas en modo acumulado desde el inicio del año hasta la fecha seleccionada. Se utiliza para comparar rendimiento acumulado frente a periodos completos o como base para ratios que requieren acumulado.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado de las métricas (por ejemplo facturación o cantidad) desde el inicio del año hasta la fecha final del contexto.
- **Lógica:**  
  1. Determinar el primer día del año en el contexto del calendario seleccionado.  
  2. Agregar valores desde ese día hasta la fecha de corte seleccionada (o hasta la fecha actual si procede).  
  3. Presentar el total acumulado para las métricas relevantes en el contexto aplicado.

---