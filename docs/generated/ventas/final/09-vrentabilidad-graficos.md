## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de provincias para filtrar los datos del informe por ubicación geográfica.
- **Funcionalidad:** Permite segmentar todas las visualizaciones de la página por provincia, facilitando el análisis de rentabilidad y ventas por área geográfica.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar el conjunto de datos por cliente específico.
- **Funcionalidad:** Filtra la página por cliente seleccionado para analizar su contribución a ventas, costes y rentabilidad. Es el control principal para análisis centrados en cuentas.

---

## Visual: Selector de tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de factura disponibles (por ejemplo, factura normal, rectificativa, proforma) para segmentar las transacciones.
- **Funcionalidad:** Permite excluir o incluir tipos de documento concretos y ver el impacto en importes facturados y márgenes.

---

## Visual: Rentabilidad por representante (ranking)
- **Tipo:** gráfico (gráfico de barras/columnas)
- **Qué muestra:** Ranking de representantes mostrando la rentabilidad atribuida a cada representante.
- **Funcionalidad:** Identifica qué representantes generan mayor o menor rentabilidad; admite ordenar y comparar fácilmente para priorizar acciones comerciales o revisar comisiones.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad atribuida al representante, expresada como porcentaje o valor monetario que mide la diferencia entre ventas y coste atribuible.
- **Lógica:**  
  1. Suma del importe vendido asociado a las ventas gestionadas por el representante.  
  2. Resta del coste asociado a esas mismas ventas.  
  3. Cálculo del ratio de rentabilidad como diferencia entre vendido y coste, dividido por el vendido (para porcentaje) o presentación directa en valor monetario.

---

## Visual: Rentabilidad por familia de artículo
- **Tipo:** gráfico (gráfico de barras/columnas)
- **Qué muestra:** Rentabilidad agregada por familia de artículo (nivel 1), mostrando qué familias aportan más margen.
- **Funcionalidad:** Facilita la identificación de familias de producto rentables y de aquellas que requieren revisión de precios o costes.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad por familia de producto, mostrando la contribución de cada familia al margen total.
- **Lógica:**  
  1. Agregación de importe vendido por familia.  
  2. Agregación de coste asociado por familia.  
  3. Cálculo de la diferencia (margen) y/o del porcentaje de margen respecto al vendido.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Plantas o centros productivos/logísticos desde donde se han originado las ventas o costes.
- **Funcionalidad:** Filtra el análisis de ventas y rentabilidad por planta, útil para evaluar eficiencia y márgenes por centro.

---

## Visual: Indicador de facturación total
- **Tipo:** KPI
- **Qué muestra:** Importe total facturado en el periodo aplicado por los filtros presentes en la página.
- **Funcionalidad:** Proporciona una cifra resumen inmediata del volumen de negocio facturado; interactúa con rango temporal y demás selectores para contextualizar resultados.

---

## Visual: Selector de representante (filtro global)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes para filtrar la página por responsable comercial.
- **Funcionalidad:** Alternativa al ranking: permite seleccionar uno o varios representantes y actualizar el resto de visualizaciones para análisis detallado por persona.

---

## Visual: Indicador Año a la Fecha (YTD)
- **Tipo:** selector / KPI (control YTD)
- **Qué muestra:** Estado Año a la Fecha que permite comparar o activar el cálculo acumulado hasta la fecha dentro del año seleccionado.
- **Funcionalidad:** Activa o indica el contexto "Year-to-Date" para que las medidas acumuladas muestren valores desde inicio de año hasta la fecha seleccionada; impacta a las métricas de ventas y margen.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o unidades legales presentes en el modelo.
- **Funcionalidad:** Permite filtrar todo el informe por empresa, imprescindible en entornos multiempresa para aislar resultados por entidad contable.

---

## Visual: Rentabilidad por cliente (detalle/ranking)
- **Tipo:** gráfico (gráfico de barras/tabla)
- **Qué muestra:** Rentabilidad asignada a cada cliente, mostrando qué clientes aportan mayor margen o pérdidas.
- **Funcionalidad:** Prioriza clientes según su impacto en la rentabilidad; útil para segmentación de cartera, precios y acciones comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad por cliente, expresada en valor monetario y/o porcentaje sobre ventas.
- **Lógica:**  
  1. Suma del importe vendido por cliente.  
  2. Suma del coste asociado a las ventas de ese cliente.  
  3. Cálculo del margen (vendido − coste) y del porcentaje respecto al vendido.

---

## Visual: Evolución temporal de margen, ventas y coste (Año y Mes)
- **Tipo:** gráfico (gráfico combinado: columnas y línea)
- **Qué muestra:** Serie temporal por año y mes que compara el importe vendido total, el coste en el momento y el margen sobre coste en el momento.
- **Funcionalidad:** Analiza la evolución mensual de ventas y costes junto con el margen relativo. Normalmente presenta columnas para importes monetarios (vendido y coste) y una línea para el margen porcentual, facilitando la detección de tendencias estacionales o cambios de rentabilidad.

### Cálculo o lógica de la medida
- **Qué expresa:**  
  - *Importe vendido total:* volumen de ventas por periodo.  
  - *Coste en el momento:* coste aplicado a las ventas en el mismo periodo.  
  - *Margen sobre coste:* margen relativo calculado respecto al coste o respecto al importe vendido según la definición del indicador.
- **Lógica:**  
  1. Agrupación por año y mes.  
  2. Agregación de vendido y de coste para cada periodo.  
  3. Cálculo del margen como diferencia entre vendido y coste.  
  4. Cálculo del indicador de margen porcentual como relación entre margen y referencia (vendido o coste según la definición adoptada).

---

## Visual: Selector de mes (nombre de mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de mes para filtrar periodos por mes dentro del año.
- **Funcionalidad:** Permite seleccionar uno o varios meses para comparar periodos concretos o aislar estacionalidad en ventas y margen.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario para filtrar el periodo de análisis.
- **Funcionalidad:** Controla el ámbito temporal del informe; combinado con el selector de mes permite análisis por rango temporal preciso.

---

## Visual: Rentabilidad por artículo (detalle/ranking)
- **Tipo:** gráfico / tabla (gráfico de barras o tabla detallada)
- **Qué muestra:** Rentabilidad asociada a cada artículo, permitiendo identificar productos con mayor o menor margen.
- **Funcionalidad:** Ayuda a decidir políticas de precio, promociones o discontinuidad de referencias poco rentables. Soporta filtrado por familia, planta, representante o cliente para análisis cruzado.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad por artículo, en valor monetario y/o porcentaje sobre ventas del artículo.
- **Lógica:**  
  1. Agregación de importe vendido por artículo.  
  2. Agregación de coste asociado por artículo.  
  3. Cálculo de margen (vendido − coste) y del porcentaje de rentabilidad respecto al vendido.

---