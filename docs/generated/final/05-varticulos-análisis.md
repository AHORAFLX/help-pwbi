## V.ARTICULOS ANÁLISIS

Descripción general: Página destinada al análisis comparativo de artículos y comportamiento de clientes entre dos conjuntos de artículos (A y B). Incluye filtros por familia y artículo para ambos conjuntos, selectores temporales y geográficos, y visualizaciones de facturación y volumen por familia. Las segmentaciones de clientes permiten identificar clientes que compran solo A, solo B o ambos.

---

## Visual: Segmentación de clientes por patrón de compra (clientes que compran A/no B, B/no A, A y B)
- **Tipo:** visual (segmentación / tabla categorizada)
- **Qué muestra:** Distribución de clientes según su comportamiento de compra relativo a los conjuntos de artículos A y B: clientes que compran A y no B, que compran B y no A, y que compran ambos.
- **Funcionalidad:** Permite identificar y filtrar clientes por patrón de compra para comparar rendimiento, targeting comercial y análisis de canibalización entre familias A y B. Al seleccionar una categoría se filtran el resto de visuales de la página para ver detalle de ventas y volúmenes de ese segmento de clientes.
  
### Cálculo o lógica de la medida
- **Qué expresa:** Segmento de pertenencia del cliente respecto a los conjuntos A y B.
- **Lógica:** 
  1. Se evalúa si el cliente ha comprado artículos pertenecientes al conjunto A en el periodo seleccionado.
  2. Se evalúa si el cliente ha comprado artículos pertenecientes al conjunto B en el periodo seleccionado.
  3. Se asigna una categoría: *Compra A y no B*, *Compra B y no A* o *Compra A y B* en función de las dos condiciones anteriores.

---

## Visual: Tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de tipos de documento de venta (por ejemplo, factura, abono, nota) disponibles en el conjunto de datos para el periodo y filtros activos.
- **Funcionalidad:** Filtra todas las visualizaciones de la página por el tipo de documento seleccionado, permitiendo aislar análisis sobre facturas emitidas, devoluciones o documentos específicos.

---

## Visual: Filtro de familias (Grupo A) — niveles jerárquicos
- **Tipo:** selector jerárquico (slicer)
- **Qué muestra:** Árbol o listas desplegables con niveles de familia de producto (nivel 1 a nivel 5) para el conjunto A.
- **Funcionalidad:** Permite seleccionar familias o subfamilias específicas del conjunto A para comparar su comportamiento frente al conjunto B. Soporta selección múltiple y filtrado por nivel jerárquico.

---

## Visual: Filtro de artículos (Grupo A)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos pertenecientes al conjunto A.
- **Funcionalidad:** Permite filtrar el análisis al/los artículos concretos del grupo A, afectando los cálculos de facturación y cantidades en el resto de visuales.

---

## Visual: Selector de cliente (lista)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de clientes disponibles para filtrar el informe.
- **Funcionalidad:** Filtra todas las visualizaciones por cliente seleccionado, útil para análisis 1:1 de clientes y seguimiento de comportamiento individual dentro de los segmentos A y B.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años del calendario disponibles en el modelo.
- **Funcionalidad:** Restringe el periodo analizado al año seleccionado. Afecta cálculos de facturación, volúmenes y segmentos dependientes del periodo.

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales.
- **Funcionalidad:** Permite segmentar el análisis por responsable comercial para evaluar rendimiento por persona y ver su contribución en ventas de los conjuntos A y B.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o cuentas jurídicas del modelo.
- **Funcionalidad:** Filtra el informe por empresa, permitiendo comparar comportamiento entre distintas entidades legales o divisiones.

---

## Visual: Filtro de familias (Grupo B) — niveles jerárquicos
- **Tipo:** selector jerárquico (slicer)
- **Qué muestra:** Niveles de familia de producto (nivel 1 a nivel 5) para el conjunto B.
- **Funcionalidad:** Selección de familias/subfamilias del conjunto B para comparativa directa con el conjunto A. Soporta selección múltiple y filtrado por jerarquía.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Plantas o centros logísticos/fábricas.
- **Funcionalidad:** Permite filtrar datos de venta por origen de suministro o planta, útil para análisis de disponibilidad, logística y coste por planta.

---

## Visual: Filtro de artículos (Grupo B)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos pertenecientes al conjunto B.
- **Funcionalidad:** Filtra el análisis al/los artículos concretos del grupo B, afectando los totales de facturación y unidades en las visualizaciones comparativas.

---

## Visual: Selector de mes (nombre)
- **Tipo:** selector (slicer)
- **Qué muestra:** Meses del año por nombre (enero, febrero, ...).
- **Funcionalidad:** Permite filtrar el análisis por mes natural, útil para comparar estacionalidad y ver evolución mensual dentro del año seleccionado.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Provincias o territorios geográficos.
- **Funcionalidad:** Segmenta el análisis por ubicación geográfica del cliente o entrega, útil para análisis territorial de penetración de los conjuntos A y B.

---

## Visual: Estado facturada (sí/no)
- **Tipo:** selector (slicer / booleano)
- **Qué muestra:** Indicador de si los registros de venta están efectivamente facturados o no.
- **Funcionalidad:** Filtra entre ventas facturadas y no facturadas para excluir provisionales o analizar únicamente importe ya facturado.

---

## Visual: Ingresos y unidades por familia de artículo
- **Tipo:** gráfico (barra / columnas)
- **Qué muestra:** Facturación total y cantidad total vendida agrupadas por la familia de artículo (nivel 1). Presenta comparativa entre las familias seleccionadas en los filtros A y B.
- **Funcionalidad:** Identifica qué familias aportan mayor facturación y volumen, permite comparar la contribución relativa entre familias y detectar familias con alta facturación pero bajo volumen (o viceversa). También sirve para priorizar foco comercial o acciones de marketing por familia.
  
### Cálculo o lógica de la medida
- **Qué expresa:** 
  - *Facturación total:* Suma de importes facturados por familia en el periodo y filtros activos.
  - *Cantidad total:* Suma de unidades vendidas por familia en el periodo y filtros activos.
- **Lógica:** 
  1. Aplicar filtros de periodo, familia/artículo (A o B), cliente, representante, empresa, provincia y tipo de factura.
  2. Agregar por familia de nivel 1:
     - Sumar el importe de las líneas consideradas como facturadas (según el filtro de facturada).
     - Sumar las unidades correspondientes.
  3. Mostrar barras separadas o apiladas para facturación y cantidad; ordenar por valor o volumen según configuración visual.

---

## Visual: YTD (Year-to-Date) — activador temporal
- **Tipo:** selector / indicador temporal
- **Qué muestra:** Indicador/toggle para activar el modo *Year-to-Date* (acumulado desde inicio de año hasta la fecha seleccionada).
- **Funcionalidad:** Al activar YTD, todas las medidas temporales se calculan como acumulado desde el inicio del año hasta la fecha final del periodo seleccionado, facilitando comparativas interanuales y seguimiento de objetivos acumulados.

---