## Visual: Selector Tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite filtrar el informe por el tipo de factura (por ejemplo, factura, abono, proforma).
- **Funcionalidad:** Filtra todas las visualizaciones de la página para analizar facturación, número de facturas y clientes activos en función del tipo de documento seleccionado.

---

## Visual: KPI Facturación año anterior
- **Tipo:** KPI
- **Qué muestra:** Importe total facturado en el año anterior al periodo seleccionado.
- **Funcionalidad:** Referencia para comparar la evolución de la facturación respecto al año en curso y para calcular variaciones absolutas y porcentuales.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de facturación en el año anterior.
- **Lógica:**
  1. Sumar los importes facturados cuyo periodo corresponde al año anterior al año seleccionado.
  2. Respetar los filtros de cliente, representante, planta, empresa y tipo de factura aplicados en la página.

---

## Visual: Card Facturado (periodo seleccionado)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total facturado en el periodo actualmente seleccionado (puede ser mes, YTD o año según filtros).
- **Funcionalidad:** Valor principal para medir volumen de negocio en el contexto de los filtros aplicados; sirve como input para KPIs relativos (crecimiento, rentabilidad).

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de los importes facturados en el periodo activo.
- **Lógica:**
  1. Agregar importes de facturación aplicando el contexto temporal (mes, YTD, año) y demás slicers.
  2. Excluir documentos no considerados como facturación según el selector de tipo de factura.

---

## Visual: Selector Representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales.
- **Funcionalidad:** Filtra todas las visualizaciones para analizar facturación, pedidos y clientes por representante.

---

## Visual: Selector Planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Plantas o centros de expedición/producción.
- **Funcionalidad:** Permite focalizar el análisis en la facturación y operaciones vinculadas a una planta concreta.

---

## Visual: KPI Crecimiento de facturación
- **Tipo:** KPI / indicador
- **Qué muestra:** Variación relativa (porcentaje) de la facturación respecto al periodo comparable anterior (por ejemplo, año anterior).
- **Funcionalidad:** Indica la evolución comercial y permite identificar tendencias positivas o negativas de negocio.

### Cálculo o lógica de la medida
- **Qué expresa:** Porcentaje de cambio entre facturación del periodo actual y del periodo anterior comparable.
- **Lógica:**
  1. Calcular facturación en el periodo actual.
  2. Calcular facturación en el periodo comparable (p. ej., año anterior).
  3. Aplicar fórmula: (Actual - Anterior) / Anterior * 100.
  4. Manejar división por cero mostrando 0% o indicador definido cuando la base es cero.

---

## Visual: Card Facturación año actual
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total facturado en el año en curso (hasta la fecha o periodo seleccionado según YTD).
- **Funcionalidad:** Valor central para comparar contra objetivos, año anterior y para calcular ratios como crecimiento y rentabilidad.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de facturación para el año actual.
- **Lógica:**
  1. Agregar importes filtrando por el año en curso o por YTD si está activado.
  2. Respetar slicers de cliente, empresa, representante, planta y tipo de factura.

---

## Visual: KPI Clientes activos (año actual)
- **Tipo:** KPI
- **Qué muestra:** Número de clientes que han registrado ventas en el año actual.
- **Funcionalidad:** Indicador de la base de clientes activos y punto de comparación para analizar retención y crecimiento de cartera.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de clientes con al menos una factura en el periodo definido como año actual.
- **Lógica:**
  1. Contar clientes distintos con facturas dentro del año actual.
  2. Aplicar los mismos filtros de la página (empresa, representante, planta, tipo de factura).

---

## Visual: Gráfico mensual de rentabilidad (año actual vs año anterior)
- **Tipo:** gráfico (líneas o columnas comparativas)
- **Qué muestra:** Rentabilidad por mes para el año actual comparada con el año anterior.
- **Funcionalidad:** Permite identificar meses con mejor o peor margen y comparar la evolución de la rentabilidad interanual.

### Cálculo o lógica de la medida
- **Qué expresa:** Margen o porcentaje de rentabilidad por mes para cada año.
- **Lógica:**
  1. Calcular margen (por ejemplo, beneficio / facturación) por mes para el año actual.
  2. Calcular el mismo indicador para el año anterior.
  3. Representar ambas series por mes respetando el orden de meses cronológico.
  4. Aplicar el filtro de mes cuando corresponda (visual tiene 1 filtro aplicado).

---

## Visual: Selector Empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas o unidades legales.
- **Funcionalidad:** Filtra todo el informe para analizar facturación, rentabilidad y clientes por empresa.

---

## Visual: Gráfico mensual de facturación (año actual vs año anterior)
- **Tipo:** gráfico (líneas o columnas comparativas)
- **Qué muestra:** Facturación por mes para el año actual y el año anterior.
- **Funcionalidad:** Visualizar la tendencia de ventas mes a mes y comparar la estacionalidad o variaciones interanuales.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe facturado por mes para cada año comparado.
- **Lógica:**
  1. Sumar facturación por mes para el año actual.
  2. Sumar facturación por mes para el año anterior.
  3. Presentar ambas series en el eje temporal mensual.
  4. Respetar el filtro de mes aplicado en la visual (1 filtro).

---

## Visual: KPI Clientes nuevos (año actual)
- **Tipo:** KPI
- **Qué muestra:** Número de clientes dados de alta o con primera compra en el año actual.
- **Funcionalidad:** Indicador de adquisición de clientes y eficacia comercial en captar nuevos clientes.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de clientes cuya primera fecha de compra cae dentro del año actual.
- **Lógica:**
  1. Determinar la primera fecha de compra por cliente.
  2. Contar aquellos cuya primera compra corresponde al año en curso.
  3. Aplicar filtros de la página (empresa, representante, planta, tipo de factura).

---

## Visual: Selector Año
- **Tipo:** selector (slicer)
- **Qué muestra:** Selector del año fiscal o calendario.
- **Funcionalidad:** Define el contexto temporal principal del informe para comparar años y activar cálculos como YTD y comparativos interanuales.

---

## Visual: Selector Cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de clientes.
- **Funcionalidad:** Permite filtrar y analizar métricas de facturación, rentabilidad y actividad por cliente individual o grupo de clientes.

---

## Visual: Selector Mes
- **Tipo:** selector (slicer) / eje temporal
- **Qué muestra:** Selección de mes por nombre.
- **Funcionalidad:** Filtra las visualizaciones por mes concreto; también se usa como eje en gráficos mensuales para comparar años.

---

## Visual: Card Pedidos totales (último periodo)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de pedidos en el último periodo relevante (puede ser último mes o último intervalo definido).
- **Funcionalidad:** Mide actividad comercial reciente y sirve para comparar con periodos anteriores o con facturación.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma o conteo de pedidos en el último periodo.
- **Lógica:**
  1. Identificar el periodo "último" según calendario del informe.
  2. Contar o sumar los pedidos en ese periodo.
  3. Aplicar el filtro existente en la visual (1 filtro configurado).

---

## Visual: Tabla/Lista de Clientes con facturación año actual
- **Tipo:** tabla
- **Qué muestra:** Clientes y su facturación en el año actual.
- **Funcionalidad:** Permite analizar contribución por cliente, identificar principales cuentas y facilitar drill-through hacia detalle de cliente.

---

## Visual: Selector Provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Provincias geográficas de los clientes o centros.
- **Funcionalidad:** Filtra la facturación y actividad por área geográfica para análisis territorial.

---

## Visual: Card Número de facturas este año
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número total de facturas registradas en el año en curso.
- **Funcionalidad:** Indicador operativo del volumen de documentación emitida; útil para comparar actividad administrativa y media de importe por factura.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de facturas emitidas en el año actual.
- **Lógica:**
  1. Contar documentos considerados facturas dentro del año actual.
  2. Aplicar cualquier filtro de tipo de factura si está activo.
  3. La visual tiene 1 filtro aplicado que restringe el conjunto.

---

## Visual: KPI Crecimiento de clientes (escala)
- **Tipo:** KPI / indicador
- **Qué muestra:** Variación en número de clientes activos o nuevos expresada en porcentaje.
- **Funcionalidad:** Mide la expansión de la base de clientes y ayuda a cuantificar la efectividad comercial en periodo comparativo.

### Cálculo o lógica de la medida
- **Qué expresa:** Porcentaje de cambio en el número de clientes entre dos periodos (ej. año actual vs año anterior).
- **Lógica:**
  1. Contar clientes en el periodo actual.
  2. Contar clientes en el periodo anterior comparable.
  3. Calcular (Actual - Anterior) / Anterior * 100 y gestionar división por cero.

---

## Visual: KPI Clientes activos (año pasado)
- **Tipo:** KPI
- **Qué muestra:** Número de clientes activos en el periodo del año anterior.
- **Funcionalidad:** Contrapunto para comparar la evolución de la base de clientes con el año actual; la visual tiene 1 filtro aplicado que restringe su contexto.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de clientes con actividad en el año anterior.
- **Lógica:**
  1. Contar clientes distintos con facturación en el año anterior.
  2. Aplicar mismos filtros que en la página para asegurar comparabilidad.

---