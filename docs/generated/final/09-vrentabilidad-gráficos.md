## Página: Rentabilidad — Gráficos

---

## Visual: Distribución por provincia
- **Tipo:** Selector (filtro por provincia)
- **Qué muestra:** Lista de provincias para filtrar el resto del informe por ámbito geográfico.
- **Funcionalidad:** Permite restringir todos los gráficos y KPIs de la página al conjunto de datos correspondiente a una o varias provincias seleccionadas. Es útil para comparar rentabilidad y facturación por territorio.

---

## Visual: Selector de cliente
- **Tipo:** Selector (filtro por cliente)
- **Qué muestra:** Listado de clientes disponibles en el modelo.
- **Funcionalidad:** Filtra las visualizaciones de la página al cliente seleccionado. Facilita el análisis de rentabilidad y ventas a nivel de cliente individual.

---

## Visual: Filtro por tipo de factura
- **Tipo:** Selector (filtro por tipo de documento)
- **Qué muestra:** Tipos de factura (por ejemplo: factura, abono, rectificativa).
- **Funcionalidad:** Permite incluir o excluir tipos de documento en los cálculos de ventas y rentabilidad, afectando directamente medidas como facturación, coste y margen.

---

## Visual: Rentabilidad por representante (desglose por cliente)
- **Tipo:** Gráfico (barras agrupadas o columnas)
- **Qué muestra:** Rentabilidad asociada a cada representante, con posible desagregación por cliente.
- **Funcionalidad:** Permite comparar el rendimiento comercial de los representantes y valorar qué clientes contribuyen más o menos a la rentabilidad por representante. Puede usarse para priorizar acciones comerciales o revisiones de condiciones comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad por cliente representada en el contexto del representante (beneficio o margen atribuible al cliente/representante).
- **Lógica:**
  1. Sumar las ventas netas correspondientes al cliente/representante.
  2. Sumar el coste asociado a esas ventas en el mismo periodo.
  3. Calcular beneficio = Ventas netas − Coste.
  4. Calcular margen relativo = Beneficio / Ventas netas (gestionar división por cero).
  5. Agregación por representante y, opcionalmente, desagregación por cliente.

---

## Visual: Rentabilidad por familia de artículo
- **Tipo:** Gráfico (barras o columnas)
- **Qué muestra:** Rentabilidad agregada para cada *familia de artículos* de primer nivel.
- **Funcionalidad:** Identifica qué familias de producto son más o menos rentables, ayudando a decisiones de surtido, precios y promociones.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad agregada a nivel de familia de artículo.
- **Lógica:**
  1. Agregar ventas y costes por familia de artículo.
  2. Calcular beneficio = Ventas − Coste.
  3. Obtener margen relativo = Beneficio / Ventas.
  4. Ordenar o filtrar por margen o por volumen de ventas según el análisis requerido.

---

## Visual: Selector por planta
- **Tipo:** Selector (filtro por planta)
- **Qué muestra:** Lista de plantas o centros productivos/operativos.
- **Funcionalidad:** Filtra las métricas de ventas y coste según la planta seleccionada, permitiendo aislar la rentabilidad por centro operativo.

---

## Visual: Facturación total (importe facturado)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total facturado en el periodo o selección actual.
- **Funcionalidad:** Indicador principal de volumen comercial; sirve como referencia para comparar con coste y margen y para evaluar la contribución al resultado.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe acumulado facturado.
- **Lógica:**
  1. Sumar las líneas de factura o totales de factura según el modelo de datos.
  2. Aplicar filtros temporales y de selección (cliente, provincia, planta, etc.).
  3. Mostrar valor agregado (puede presentar tendencia YTD si se combina con el control temporal).

---

## Visual: Selector de representante
- **Tipo:** Selector (filtro por representante)
- **Qué muestra:** Lista de representantes comerciales.
- **Funcionalidad:** Permite filtrar las visualizaciones por representante seleccionado para ver su facturación y rentabilidad individuales.

---

## Visual: Acumulado año a fecha (YTD)
- **Tipo:** Selector / control temporal (indicador de agregación temporal)
- **Qué muestra:** Estado de acumulado desde inicio de año hasta la fecha seleccionada (YTD).
- **Funcionalidad:** Activa la agregación año a fecha en las medidas temporales, transformando series mensuales en valores acumulados desde el comienzo del año vigente hasta la fecha final del periodo seleccionado.

### Cálculo o lógica de la medida
- **Qué expresa:** Valor acumulado desde el 1 de enero del año seleccionado hasta la fecha final del contexto.
- **Lógica:**
  1. Definir rango temporal desde el primer día del año actual hasta la fecha de corte.
  2. Sumar la medida (ventas, coste, margen) dentro de ese rango.
  3. Aplicar filtros adicionales (empresa, cliente, planta, etc.).

---

## Visual: Selector de empresa
- **Tipo:** Selector (filtro por empresa)
- **Qué muestra:** Empresa o entidad legal dentro del grupo/modelo.
- **Funcionalidad:** Filtra todas las métricas por la empresa seleccionada, esencial en modelos multiempresa para comparar resultados entre entidades.

---

## Visual: Rentabilidad por cliente (detalle)
- **Tipo:** Tabla o gráfico de barras horizontales
- **Qué muestra:** Lista de clientes con su rentabilidad asociada (beneficio absoluto y/o margen relativo).
- **Funcionalidad:** Permite clasificar clientes por contribución a la rentabilidad, detectar clientes con bajo margen y priorizar acciones comerciales o renegociaciones.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad atribuida a cada cliente.
- **Lógica:**
  1. Calcular ventas netas por cliente.
  2. Calcular coste asociado por cliente.
  3. Derivar beneficio y margen por cliente.
  4. Ordenar o aplicar umbrales para detectar clientes críticos.

---

## Visual: Evolución mensual — margen, ventas y coste
- **Tipo:** Gráfico temporal (línea o columnas apiladas)
- **Qué muestra:** Series temporales mensuales de:
  - *Margen basado en coste del momento*,
  - *Ventas totales vendidas*,
  - *Coste del momento total*.
- **Funcionalidad:** Permite analizar la evolución a nivel mensual de ventas, costes y margen, comparar años y detectar tendencias estacionales o desviaciones en coste que impacten la rentabilidad.

### Cálculo o lógica de las medidas
- **Qué expresa (Vendido total):** Volumen monetario total de ventas en el periodo.
- **Qué expresa (Coste del momento total):** Coste valorado con la valoración vigente en el momento del análisis.
- **Qué expresa (Margen por coste del momento):** Margen derivado de la diferencia entre ventas y coste del momento, expresado en valor absoluto o relativo.
- **Lógica:**
  1. Agregar Vendido total por mes.
  2. Agregar Coste del momento total por mes.
  3. Calcular Margen = Vendido total − Coste del momento total.
  4. Calcular Margen relativo = Margen / Vendido total (gestionar casos de ventas cero).
  5. Permitir filtrar por año para comparar series anuales.

---

## Visual: Selector de mes (eje mensual)
- **Tipo:** Selector / eje temporal (mes)
- **Qué muestra:** Nombre de mes para usar como eje o filtro (enero, febrero, ...).
- **Funcionalidad:** Sirve como eje en gráficos temporales o como filtro para aislar meses concretos en el análisis mensual.

---

## Visual: Selector de año
- **Tipo:** Selector (filtro por año)
- **Qué muestra:** Años disponibles en el calendario del modelo.
- **Funcionalidad:** Filtra las series temporales y KPIs por año, permitiendo comparativas interanuales y activar el contexto para el cálculo YTD.

---

## Visual: Rentabilidad por artículo (detalle)
- **Tipo:** Tabla o gráfico (detalle por artículo)
- **Qué muestra:** Rentabilidad a nivel de artículo individual (beneficio y/o margen por artículo).
- **Funcionalidad:** Identifica productos con mayor o menor rentabilidad, ayuda en decisiones de pricing, promociones y gestión de catálogo.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad asociada a cada artículo (valor y porcentaje).
- **Lógica:**
  1. Agregar ventas por artículo.
  2. Agregar coste por artículo (coste del momento o coste histórico según política).
  3. Calcular beneficio = Ventas − Coste.
  4. Calcular margen relativo = Beneficio / Ventas.
  5. Permitir ordenar y filtrar por familia, planta o representante para análisis cruzados.