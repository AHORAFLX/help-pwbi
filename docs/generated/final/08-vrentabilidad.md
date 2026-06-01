# Página: V.RENTABILIDAD

## Visual: Crecimiento de la rentabilidad
- **Tipo:** gráfico (línea o barras de evolución)
- **Qué muestra:** Evolución temporal del crecimiento de la rentabilidad (variación interanual o periodo a periodo) para el conjunto de ventas.
- **Funcionalidad:** Permite analizar tendencias de mejora o deterioro de la rentabilidad a lo largo del tiempo y detectar periodos con crecimiento positivo o negativo.

### Cálculo o lógica de la medida
- **Qué expresa:** Tasa de crecimiento de la rentabilidad entre periodos comparados.
- **Lógica:** 
  1. Calcula la rentabilidad total en el periodo actual.
  2. Calcula la rentabilidad total en el periodo de comparación (p.ej., año anterior).
  3. Aplica la fórmula de variación: (RentabilidadActual - RentabilidadAnterior) / RentabilidadAnterior.
  4. Presenta el resultado en porcentaje, con manejo de divisiones por cero para periodos sin datos.

---

## Visual: Rentabilidad por año y cliente
- **Tipo:** gráfico combinado / tabla dinámica (eje año + dimensión cliente)
- **Qué muestra:** Rentabilidad, facturación, coste y margen desglosados por año y por cliente.
- **Funcionalidad:** Permite comparar la contribución de cada cliente a la rentabilidad en distintos años y filtrar por plantas o representantes si se aplica interacción con el informe.

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales disponibles para filtrar el informe.
- **Funcionalidad:** Filtra todas las visualizaciones de la página por el representante seleccionado para analizar su impacto en facturación, coste y rentabilidad.

---

## Visual: Rentabilidad - año anterior (KPI)
- **Tipo:** KPI
- **Qué muestra:** Valor total de rentabilidad correspondiente al año anterior.
- **Funcionalidad:** Indicador rápido para comparar la rentabilidad histórica frente al año actual u otros periodos.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad acumulada correspondiente al año calendario anterior.
- **Lógica:** 
  1. Suma de rentabilidad para el rango de fechas correspondiente al año anterior.
  2. Correcciones por filtros aplicados (cliente, planta, representante).
  3. Presentación como importe monetario.

---

## Visual: Rentabilidad - año actual (KPI)
- **Tipo:** KPI
- **Qué muestra:** Valor total de rentabilidad acumulada en el año en curso.
- **Funcionalidad:** Permite evaluar el rendimiento actual del negocio y medir el progreso respecto al objetivo o al año anterior.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad acumulada desde el inicio del año actual hasta la fecha seleccionada.
- **Lógica:** 
  1. Suma de rentabilidad para el rango de fechas dentro del año actual (posible uso de YTD).
  2. Ajuste por filtros de contexto.
  3. Puede compararse con la misma medida del año anterior para obtener variaciones.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario del modelo.
- **Funcionalidad:** Filtra las visualizaciones de la página por el año seleccionado para centrar el análisis en periodos concretos.

---

## Visual: Tabla de pedidos y líneas (detallada)
- **Tipo:** tabla detallada
- **Qué muestra:** Listado de pedidos y líneas con información relevante: empresa, identificador de pedido, descripción, fechas (pedido, albarán, factura), cliente, planta, importes, coste, rentabilidad, margen, estado de línea y cabecera, artículo y descripciones adicionales, cantidad, descuentos y referencias de facturación.
- **Funcionalidad:** Proporciona trazabilidad a nivel de línea de pedido para auditoría y análisis detalaldo de la rentabilidad por pedido, permitiendo localizar partidas con márgenes atípicos o descuentos que impactan la rentabilidad.

---

## Visual: Indicador de facturación (Facturada)
- **Tipo:** KPI / indicador
- **Qué muestra:** Importes facturados totales en el periodo seleccionado.
- **Funcionalidad:** Mide la generación de ingresos efectivamente facturados, útil para comparar con coste y rentabilidad y para control del cumplimiento comercial.

---

## Visual: Ventas por representante (con importes)
- **Tipo:** gráfico (barras horizontales o columna)
- **Qué muestra:** Facturación por representante junto con coste y rentabilidad agregada; incluye margen porcentual como referencia.
- **Funcionalidad:** Identifica los representantes que aportan mayor facturación y rentabilidad, y aquellos con alto volumen pero bajo margen para acciones comerciales o de pricing.

---

## Visual: Rentabilidad por familia de artículo y año
- **Tipo:** gráfico de barras apiladas o matriz
- **Qué muestra:** Facturación, coste, rentabilidad y margen por familia de artículo (nivel 1) desglosadas por año, con posibilidad de profundizar a nivel de familia secundaria o artículo.
- **Funcionalidad:** Permite priorizar familias de producto con mayor contribución a la rentabilidad y detectar familias con problemas de margen en determinados años.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar el informe.
- **Funcionalidad:** Filtra las métricas de rentabilidad y ventas para el cliente seleccionado, facilitando análisis cliente-céntricos.

---

## Visual: Distribución por tipo de factura
- **Tipo:** gráfico (tarta o barras)
- **Qué muestra:** Reparto de la facturación o número de transacciones por tipo de factura (p.ej., factura normal, rectificativa, proforma).
- **Funcionalidad:** Ayuda a entender la composición de facturación y detectar tipos de documento que pueden afectar a la rentabilidad o al reconocimiento de ingresos.

---

## Visual: Mapa o desglose por provincia
- **Tipo:** mapa o gráfico geográfico / selector
- **Qué muestra:** Distribución geográfica de la facturación y rentabilidad por provincia.
- **Funcionalidad:** Localiza áreas geográficas con mayor o menor rentabilidad y soporta decisiones comerciales regionales.

---

## Visual: Ranking de artículos por año
- **Tipo:** gráfico (ranking / tabla)
- **Qué muestra:** Facturación, coste y rentabilidad por artículo, filtrado por año, con la posibilidad de ver familias asociadas.
- **Funcionalidad:** Identifica artículos con mayor volumen y contribución a la rentabilidad, y facilita decisiones de cartera y catálogo.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o entidades del grupo disponibles en el modelo.
- **Funcionalidad:** Filtra datos por la empresa seleccionada para análisis por entidad legal.

---

## Visual: Indicador YTD (Año a la fecha)
- **Tipo:** KPI / indicador temporal
- **Qué muestra:** Métrica acumulada *Year To Date* (facturación, coste o rentabilidad) según el periodo actual.
- **Funcionalidad:** Evaluación del desempeño parcial del año en curso frente a objetivos o años anteriores.

---

## Visual: Selector de tipo de registro
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de registro de ventas (p.ej., pedido, albarán, factura, devolución).
- **Funcionalidad:** Permite segmentar el análisis según el flujo documental y entender cómo cada tipo afecta a la rentabilidad.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Plantas o centros logísticos/productivos para filtrar la información.
- **Funcionalidad:** Aísla la rentabilidad y costes por centro de producción o almacén para análisis de eficiencia operativa.

---

## Visual: Eje mensual (Nombre de mes)
- **Tipo:** eje temporal / gráfico (serie temporal por mes)
- **Qué muestra:** Distribución mensual de las métricas principales (facturación, coste, rentabilidad, margen) usando el nombre del mes.
- **Funcionalidad:** Visualizar estacionalidad y comportamiento por mes para detectar picos o caídas periódicas en rentabilidad.

---