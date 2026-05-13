## Visual: Selector de provincia
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de provincias disponibles para filtrar el resto de visualizaciones de la página.
- **Funcionalidad:** Permite segmentar el análisis de rentabilidad por área geográfica; al seleccionar una o varias provincias se actualizan todos los gráficos y tablas dependientes.

---

## Visual: Selector de cliente (general)
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de clientes para filtrar los datos del informe.
- **Funcionalidad:** Filtra análisis por cliente concreto o grupos de clientes; utilizado tanto para ver rentabilidad por cliente como para acotar tablas y gráficos agregados.

---

## Visual: Selector de tipo de factura
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Tipos de documento/factura (por ejemplo: factura, abono, rectificativa) para filtrar las transacciones incluidas en los cálculos.
- **Funcionalidad:** Permite incluir o excluir tipos de factura específicos para aislar su impacto en la facturación, coste y rentabilidad.

---

## Visual: Rentabilidad por representante (detalle por cliente)
- **Tipo:** *gráfico / tabla*
- **Qué muestra:** Rentabilidad asociada a cada representante, con desglose por cliente cuando se solicita; compara el rendimiento entre representantes.
- **Funcionalidad:** Identificar representantes con mejor o peor rentabilidad, localizar clientes que afectan la rentabilidad por representante y servir como punto de entrada para análisis de acciones comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** *Rentabilidad por cliente* y su agregado por representante: margen absoluto y margen relativo sobre ventas.
- **Lógica:**
  1. Sumar importe vendido por cliente (periodo seleccionado).
  2. Sumar coste asociado a esas ventas en el mismo periodo.
  3. Calcular margen absoluto = importe vendido − coste.
  4. Calcular rentabilidad (%) = margen absoluto ÷ importe vendido (manejar ventas = 0 evitando división por cero).
  5. Agregar por representante (suma de margenes y cálculo de porcentaje a nivel agregado o media ponderada según visualización).

---

## Visual: Rentabilidad por familia de artículos
- **Tipo:** *gráfico (barras)*
- **Qué muestra:** Rentabilidad agregada por familia de producto (nivel 1), mostrando qué familias aportan mayor o menor margen.
- **Funcionalidad:** Priorizar familias para acciones comerciales o de coste; detectar familias con bajo margen que puedan requerir revisión de precios o costes.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad por familia de artículo en valor y en porcentaje sobre ventas.
- **Lógica:**
  1. Agregar ventas por familia en el periodo seleccionado.
  2. Agregar costes correspondientes por familia.
  3. Margen absoluto = ventas − costes.
  4. Rentabilidad (%) = margen absoluto ÷ ventas (controlando divisiones por cero).
  5. Ordenar y comparar familias por margen absoluto o por porcentaje según foco del análisis.

---

## Visual: Selector de planta
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de plantas/centros (orígenes de mercancía o centros logísticos) presentes en los datos.
- **Funcionalidad:** Filtra los análisis de facturación, coste y rentabilidad por planta para identificar variaciones entre centros.

---

## Visual: Indicador de facturación
- **Tipo:** *KPI*
- **Qué muestra:** Importe total facturado en el periodo seleccionado.
- **Funcionalidad:** Indicador clave de desempeño que resume rápidamente la facturación; sirve como referencia para comparar con coste y margen.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe facturado neto en el periodo.
- **Lógica:**
  1. Sumar las bases/impor­tes facturados válidos según filtro de tipo de documento.
  2. Aplicar filtros de cliente, provincia, planta, empresa y periodo.
  3. Si está activo el modo YTD, acumular desde inicio de año hasta la fecha seleccionada.

---

## Visual: Selector de representante
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de representantes comerciales para filtrar los análisis.
- **Funcionalidad:** Permite focalizar el informe en uno o varios representantes para ver su impacto en ventas, costes y rentabilidad.

---

## Visual: Selector modo YTD (Acumulado año a la fecha)
- **Tipo:** *selector (slicer) / interruptor de periodo*
- **Qué muestra:** Opción para activar o desactivar el cálculo en modo *Año a la fecha*.
- **Funcionalidad:** Cuando está activado, las medidas se presentan acumuladas desde el inicio del año hasta la fecha seleccionada; cuando está desactivado, las medidas muestran valores del periodo exacto seleccionado.

### Cálculo o lógica de la medida
- **Qué expresa:** Cambio de contexto temporal de las medidas hacia un acumulado anual.
- **Lógica:**
  1. Si YTD = activo, las medidas suman desde 1 de enero del año en curso hasta la fecha de corte.
  2. Si YTD = inactivo, las medidas respetan el filtro temporal granular (mes, trimestre, día) aplicado en la página.

---

## Visual: Selector de empresa
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Empresas legales o unidades de negocio dentro del dataset.
- **Funcionalidad:** Filtra el informe por empresa para análisis multiempresa o consolidado por entidad.

---

## Visual: Rentabilidad por cliente (tabla de detalle)
- **Tipo:** *gráfico / tabla*
- **Qué muestra:** Listado detallado de clientes con su rentabilidad (valor y %) y métricas complementarias (ventas y costes).
- **Funcionalidad:** Permite identificar clientes que aportan mayor margen y aquellos que generan pérdidas o muy bajo margen; facilita la priorización de acciones comerciales o revisión contractual.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad a nivel cliente en términos absolutos y relativos.
- **Lógica:** Igual que en la sección de rentabilidad por representante pero calculado por cliente:
  1. Agregar ventas por cliente.
  2. Agregar costes por cliente.
  3. Calcular margen absoluto y porcentaje sobre ventas.
  4. Ordenar y filtrar para detectar outliers.

---

## Visual: Evolución mensual — Ventas, Coste y Margen
- **Tipo:** *gráfico (columnas/líneas temporal)*
- **Qué muestra:** Series temporales por mes (con posibilidad de comparar años) de importe vendido total, coste total y margen (valor o porcentaje sobre coste/ventas).
- **Funcionalidad:** Analizar tendencias mensuales, detectar estacionalidad, comparar años y medir variaciones en margen respecto a coste o ventas.

### Cálculo o lógica de las medidas mostradas
- **Qué expresa:** Evolución temporal de las tres dimensiones claves: ventas, costes y margen.
- **Lógica:**
  - *Importe vendido total:*
    1. Sumar importes de venta netos por periodo (mes).
  - *Coste en el momento:*
    1. Sumar costes imputados a las ventas en el mismo periodo.
  - *Margen sobre coste (momento):*
    1. Margen absoluto = importe vendido − coste.
    2. Margen relativo sobre coste = margen absoluto ÷ coste (gestionar casos con coste = 0).
  - Aplicar filtro de año y mes para segmentar la serie; permitir comparación entre años (desagregar por año).

---

## Visual: Selector de mes (nombre)
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Meses por nombre para filtrar la visualización temporal o para seleccionar meses concretos dentro de un año.
- **Funcionalidad:** Permite ver datos de meses concretos sin afectar el año seleccionado; útil para comparativas mes a mes.

---

## Visual: Selector de año
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Años disponibles en el calendario de datos.
- **Funcionalidad:** Cambia el contexto temporal del informe para ver periodos anuales o comparar años distintos.

---

## Visual: Rentabilidad por artículo (detalle)
- **Tipo:** *gráfico / tabla*
- **Qué muestra:** Listado de artículos con su rentabilidad individual, ventas y costes asociados.
- **Funcionalidad:** Identificar artículos con alta o baja rentabilidad, detectar productos no rentables y priorizar acciones de pricing, compras o discontinuación.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad por unidad de producto en valor y porcentaje sobre ventas.
- **Lógica:**
  1. Agregar ventas por artículo en el periodo seleccionado.
  2. Agregar costes por artículo.
  3. Calcular margen absoluto y rentabilidad (%) = margen ÷ ventas.
  4. Posibilidad de ordenar por margen absoluto o relativo para análisis operativo.