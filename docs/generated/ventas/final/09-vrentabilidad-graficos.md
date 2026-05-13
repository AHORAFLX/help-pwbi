---

## Visual: Selector de Provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de provincias para filtrar el resto de visualizaciones del informe.
- **Funcionalidad:** Permite segmentar los datos por provincia. Al seleccionar una o varias provincias, se actualizan tablas, gráficos y KPIs para mostrar solo la información correspondiente a la(s) provincia(s) elegida(s).

---

## Visual: Selector de Cliente (compacto)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes disponibles para filtrar el informe.
- **Funcionalidad:** Filtra todas las visualizaciones a nivel de cliente. Se utiliza para analizar rentabilidad, ventas y costes para uno o varios clientes concretos.

---

## Visual: Selector de Tipo de Factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de documento comercial (por ejemplo: factura, abono, proforma) para segmentar la información.
- **Funcionalidad:** Permite excluir o incluir tipos de factura en el análisis de ventas y rentabilidad, afectando cálculos agregados como facturación y margen.

---

## Visual: Rentabilidad por Representante
- **Tipo:** gráfico (barra o columna)
- **Qué muestra:** Rentabilidad agregada por representante comercial, permitiendo comparar desempeño entre representantes.
- **Funcionalidad:** Identifica qué representantes generan mayor margen (en porcentaje y/o en importe). Al seleccionar una barra se filtran el resto de visualizaciones al representante elegido.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad por representante como margen sobre ventas (porcentaje) y su importe absoluto.
- **Lógica:**
  1. Sumar las ventas realizadas por los clientes asignados a cada representante (Vendido total).
  2. Sumar los costes asociados a esas ventas (Coste total).
  3. Calcular margen absoluto = Vendido total − Coste total.
  4. Calcular margen porcentual = (Vendido total − Coste total) / Vendido total.  
  5. Si Vendido total = 0, devolver 0 para evitar división por cero.
  6. Agregar por representante antes de calcular el porcentaje para reflejar correctamente la contribución global.

---

## Visual: Rentabilidad por Familia de Artículo
- **Tipo:** gráfico (barra o columna)
- **Qué muestra:** Rentabilidad (margen) agrupada por familia de producto de primer nivel.
- **Funcionalidad:** Permite identificar qué familias de producto aportan mayor margen y priorizar análisis de catálogo o decisiones comerciales/operativas.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad por familia como margen absoluto y porcentaje sobre ventas.
- **Lógica:**
  1. Agregar ventas y costes por familia de artículo.
  2. Calcular margen absoluto = Ventas agregadas − Costes agregados.
  3. Calcular margen porcentual = (Ventas agregadas − Costes agregados) / Ventas agregadas.
  4. Manejar casos con ventas = 0 retornando 0 en el porcentaje.

---

## Visual: Selector de Planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de plantas o centros productivos/logísticos.
- **Funcionalidad:** Filtra análisis de ventas y costes por planta, útil para separar rentabilidades por ubicación de producción o expedición.

---

## Visual: KPI — Total Facturado
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Importe total facturado en el periodo seleccionado.
- **Funcionalidad:** Indicador principal de volumen de negocio sobre el que se analiza la rentabilidad. Sirve como referencia rápida y se actualiza con los distintos filtros de la página.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe acumulado facturado en moneda local para el contexto de filtros aplicado.
- **Lógica:**
  1. Sumar los importes de las líneas/documentos que se consideran "facturados".
  2. Aplicar los filtros de periodo, cliente, provincia, planta, representante, etc.
  3. Mostrar el resultado como valor absoluto con formato monetario.

---

## Visual: Selector de Representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes para filtrar el informe.
- **Funcionalidad:** Permite seleccionar uno o varios representantes para focalizar el análisis de rentabilidad y ventas.

---

## Visual: Selector YTD (Año a Fecha)
- **Tipo:** selector / control temporal
- **Qué muestra:** Opción para activar el filtro Año a Fecha (YTD) que restringe los datos al acumulado desde el inicio del año hasta la fecha seleccionada.
- **Funcionalidad:** Alterna entre mostrar valores acumulados hasta la fecha actual (YTD) y valores del periodo completo seleccionado. Afecta a KPIs y gráficos temporales.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado desde el 1 de enero del año en curso hasta la fecha final del contexto.
- **Lógica:**
  1. Determinar la fecha de corte según el contexto/slicer de fecha.
  2. Incluir todas las transacciones cuya fecha sea >= 1-ene-del-año-de-la-fecha-de-corte y <= fecha de corte.
  3. Sumar métricas (ventas, costes, margen) en ese rango.

---

## Visual: Selector de Empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas/entidades jurídicas disponibles en el modelo.
- **Funcionalidad:** Filtra el informe por empresa, útil en escenarios multi-empresa para aislar resultados por entidad.

---

## Visual: Rentabilidad por Cliente (detalle)
- **Tipo:** tabla o gráfico (lista/tabla con métricas)
- **Qué muestra:** Rentabilidad por cliente, mostrando para cada cliente el importe vendido, coste y margen resultante.
- **Funcionalidad:** Permite identificar clientes rentables y no rentables. Facilita acciones comerciales y decisiones sobre condiciones comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad por cliente en importe y porcentaje.
- **Lógica:**
  1. Para cada cliente sumar ventas y costes.
  2. Margen absoluto = Ventas − Costes.
  3. Margen porcentual = (Ventas − Costes) / Ventas; si Ventas = 0 devolver 0.
  4. Ordenable y filtrable para facilitar análisis por top/bottom clientes.

---

## Visual: Evolución Mensual de Ventas y Margen
- **Tipo:** gráfico (líneas/columnas apiladas por mes y año)
- **Qué muestra:** Evolución temporal por mes (y por año cuando se selecciona) de:
  - Venta total vendida.
  - Coste en el momento.
  - Margen (o margen porcentual por mes).
- **Funcionalidad:** Muestra tendencias temporales y comparaciones interanuales. Permite detectar estacionalidad, picos de ventas y variaciones de margen mes a mes. Al seleccionar un año o mes, filtra el resto del informe.

### Cálculo o lógica de las medidas
- **Qué expresa:**  
  - *Vendido total:* importe total vendido por periodo.  
  - *Coste en el momento:* coste asociado a ventas en el periodo considerado.  
  - *Margen de coste (momento):* medida que refleja la relación entre ventas y coste en el momento.
- **Lógica:**
  1. Agregar valores por mes (y por año si aplica) según el contexto temporal.
  2. Vendido total = SUM de importes facturados por mes.
  3. Coste en el momento = SUM de costes imputados a esas ventas en el mismo mes.
  4. Margen absoluto = Vendido total − Coste en el momento.
  5. Margen porcentual = (Vendido total − Coste en el momento) / Vendido total; si Vendido total = 0 devolver 0.
  6. Visualizar líneas/columnas separadas para ventas y coste y una línea secundaria para el margen porcentual si procede.

---

## Visual: Selector de Mes (nombre de mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de los meses para filtrar datos por mes calendario.
- **Funcionalidad:** Filtra temporalmente el informe por mes(s) concretos, compatible con el selector de año para segmentación combinada.

---

## Visual: Selector de Año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles en el calendario.
- **Funcionalidad:** Permite comparar periodos anuales y activar la vista por año en los gráficos temporales.

---

## Visual: Rentabilidad por Artículo (detalle)
- **Tipo:** tabla o gráfico (lista/tabla con métricas)
- **Qué muestra:** Rentabilidad a nivel de artículo individual, con ventas, costes y margen por artículo.
- **Funcionalidad:** Identifica artículos con mayor o menor rentabilidad para decisiones de surtido, precios y promociones. Soporta ordenación y filtrado por familia, planta o representante.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad por artículo en importe y porcentaje.
- **Lógica:**
  1. Agregar ventas y costes por artículo.
  2. Margen absoluto = Ventas agregadas − Costes agregados.
  3. Margen porcentual = (Ventas agregadas − Costes agregadas) / Ventas agregadas; si Ventas = 0 devolver 0.
  4. Permitir agrupación por familia o filtrado por planta/periodo para análisis granular.

---