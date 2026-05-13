## Visual: Selector Tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite filtrar el informe por el tipo de factura (por ejemplo: factura, abono, nota de crédito).
- **Funcionalidad:** Filtra todas las visualizaciones de la página para analizar únicamente las transacciones del tipo de documento seleccionado.

---

## Visual: KPI Facturación año anterior
- **Tipo:** KPI
- **Qué muestra:** Valor agregado de la facturación correspondiente al año anterior.
- **Funcionalidad:** Indicador rápido para comparar el desempeño del año anterior respecto al año actual o periodos seleccionados.

### Cálculo o lógica de la medida
- **Qué expresa:** Total facturado durante el año natural anterior al seleccionado.
- **Lógica:** 
  1. Sumar importes facturados en el rango de fechas que abarca el año completo anterior.
  2. Respetar los filtros activos (cliente, representante, planta, etc.).
  3. Mostrar el resultado como cifra única.

---

## Visual: Total facturado
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total facturado en el contexto de filtros aplicados (puede ser año, YTD, cliente, etc.).
- **Funcionalidad:** Muestra la facturación acumulada para el contexto actual como referencia principal del rendimiento comercial.

---

## Visual: Selector Representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales para filtrar datos por responsable de venta.
- **Funcionalidad:** Permite segmentar todas las métricas de ventas por representante para análisis de rendimiento individual.

---

## Visual: Selector Planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de plantas o centros productivos/expedición para filtrar datos.
- **Funcionalidad:** Segmentar facturación, pedidos y rentabilidad por planta para análisis operativos y logísticos.

---

## Visual: KPI Crecimiento de facturación
- **Tipo:** KPI
- **Qué muestra:** Porcentaje de crecimiento (o decrecimiento) de la facturación respecto al periodo comparativo (normalmente año anterior).
- **Funcionalidad:** Indicador inmediato del ritmo de crecimiento de ingresos; sirve para detectar tendencias positivas o negativas.

### Cálculo o lógica de la medida
- **Qué expresa:** Variación relativa entre facturación del periodo actual y del periodo comparativo.
- **Lógica:** 
  1. Calcular facturación en periodo actual.
  2. Calcular facturación en periodo comparativo (habitualmente mismo periodo del año anterior).
  3. Aplicar fórmula de crecimiento: (Actual − Comparativo) / Comparativo.
  4. Manejar casos de comparativo igual a cero (evitar división por cero).

---

## Visual: Facturación año actual
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total facturado en el año en curso, considerando los filtros aplicados.
- **Funcionalidad:** Valor de referencia para seguimiento anual; sirve de base para comparativos y cálculos de cumplimiento.

---

## Visual: KPI Clientes activos (año actual)
- **Tipo:** KPI
- **Qué muestra:** Número de clientes que han generado facturación en el año actual.
- **Funcionalidad:** Métrica de actividad comercial para valorar la base de clientes activos y su evolución.

### Cálculo o lógica de la medida
- **Qué expresa:** Cuenta de clientes con al menos una factura en el periodo del año actual.
- **Lógica:** 
  1. Identificar facturas dentro del año actual.
  2. Contar clientes únicos asociados a esas facturas.
  3. Aplicar filtros contextuales (empresa, provincia, representante).

---

## Visual: Gráfico de rentabilidad mensual (año actual vs año anterior)
- **Tipo:** gráfico (líneas/columnas comparativo)
- **Qué muestra:** Rentabilidad por mes para el año actual y el año anterior, mostrando la evolución mensual y comparación entre años.
- **Funcionalidad:** Permite analizar estacionalidad y cambios en margen o rentabilidad mes a mes, identificar meses con mejor o peor desempeño.

### Cálculo o lógica de la medida
- **Qué expresa:** Margen o rentabilidad calculada por periodo mensual para cada año comparado.
- **Lógica:** 
  1. Calcular resultado (por ejemplo, beneficio o margen) por mes para el año actual y el anterior.
  2. Normalizar por mismas unidades temporales (enero–diciembre).
  3. Mostrar ambas series superpuestas para facilitar la comparación.

---

## Visual: Selector Empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas / unidades legales para filtrar el informe.
- **Funcionalidad:** Cambiar el ámbito de análisis al seleccionar una o varias empresas, afectando todas las visualizaciones.

---

## Visual: Gráfico de facturación mensual (año actual vs año anterior)
- **Tipo:** gráfico (columnas/línea comparativo)
- **Qué muestra:** Facturación por mes para el año actual y el año anterior, comparativa mes a mes.
- **Funcionalidad:** Analizar tendencia de ingresos y detectar meses de crecimiento o caída relativa entre años.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de facturación desagregada por mes y año.
- **Lógica:** 
  1. Agregar importes por mes para el año actual.
  2. Agregar importes por mes para el año anterior.
  3. Representar ambas series en el eje temporal mensual.

---

## Visual: KPI Nuevos clientes (año actual)
- **Tipo:** KPI
- **Qué muestra:** Número de clientes dados de alta o que realizaron su primera compra en el año actual.
- **Funcionalidad:** Indicador de captación comercial para medir la capacidad de captar nuevos clientes.

### Cálculo o lógica de la medida
- **Qué expresa:** Clientes cuya primera fecha de compra cae dentro del año actual.
- **Lógica:** 
  1. Identificar la primera fecha de factura por cliente.
  2. Contar aquellos cuya primera factura está en el año actual.
  3. Respetar filtros de contexto (si se selecciona empresa, representante, etc.).

---

## Visual: Selector Year-to-Date (YTD)
- **Tipo:** selector / interrupor temporal
- **Qué muestra:** Opción para aplicar o quitar la lógica Year-to-Date en las visualizaciones (acumular desde inicio de año hasta fecha seleccionada).
- **Funcionalidad:** Cambia el cálculo temporal de gráficos y KPIs entre acumulado YTD y periodo completo o granular.

---

## Visual: Selector Año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles para filtrar las visualizaciones por ejercicio.
- **Funcionalidad:** Permite comparar ejercicios y seleccionar el año de análisis principal.

---

## Visual: Selector Cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar todas las métricas por cliente.
- **Funcionalidad:** Facilita el análisis detallado por cliente (facturación, rentabilidad, número de facturas).

---

## Visual: Selector Mes
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de meses para filtrar o focalizar el análisis en un mes concreto.
- **Funcionalidad:** Permite ajustar la granularidad temporal de los gráficos y KPIs a un mes específico.

---

## Visual: KPI Últimos pedidos totales
- **Tipo:** KPI
- **Qué muestra:** Total de pedidos registrados en el último periodo considerado (por ejemplo, último mes o última semana según filtro).
- **Funcionalidad:** Indicador operativo que muestra la actividad de pedidos más reciente para evaluar demanda inmediata.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de pedidos en el último periodo disponible según filtros aplicados.
- **Lógica:** 
  1. Determinar el último periodo relevante (p. ej. último mes con datos).
  2. Agregar cantidad o importe de pedidos en ese periodo.
  3. Considerar filtros adicionales (planta, representante, etc.).

---

## Visual: Tabla/Detalle de facturación por cliente (cliente vs facturación año actual)
- **Tipo:** tabla / matriz
- **Qué muestra:** Lista de clientes con la facturación correspondiente al año actual, ordenable y filtrable.
- **Funcionalidad:** Permite analizar nivel detalle por cliente, identificar grandes clientes y verificar contribución individual al total.

---

## Visual: Selector Provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de provincias para filtrar las ventas por ubicación geográfica del cliente o entrega.
- **Funcionalidad:** Segmentar análisis comercial y logístico por región para identificar foco de demanda o áreas con oportunidad.

---

## Visual: KPI Número de facturas este año
- **Tipo:** KPI
- **Qué muestra:** Cantidad total de facturas registradas durante el año en curso.
- **Funcionalidad:** Métrica de actividad transaccional que complementa la facturación monetaria para medir frecuencia de facturación.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de documentos facturados en el año actual.
- **Lógica:** 
  1. Contar facturas emitidas cuyo periodo pertenezca al año actual.
  2. Excluir tipos de documento si el filtro de tipo de factura aplica (por ejemplo, excluir abonos si procede).
  3. Aplicar filtros de contexto.

---

## Visual: KPI Crecimiento de clientes (escala)
- **Tipo:** KPI
- **Qué muestra:** Porcentaje de crecimiento de la base de clientes en un periodo determinado, posiblemente escalado o ponderado.
- **Funcionalidad:** Mide la evolución de la base de clientes en términos relativos para valorar la expansión comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Variación relativa del número de clientes entre dos periodos comparativos.
- **Lógica:** 
  1. Contar clientes en periodo actual.
  2. Contar clientes en periodo comparativo.
  3. Calcular (Actual − Comparativo) / Comparativo.
  4. Considerar reglas de escalado si se aplica ponderación por tamaño de cliente.

---

## Visual: KPI Clientes activos (año anterior)
- **Tipo:** KPI
- **Qué muestra:** Número de clientes que generaron facturación en el año anterior.
- **Funcionalidad:** Valor de referencia para comparar la base de clientes activa entre el año anterior y el actual, útil para medir retención.

### Cálculo o lógica de la medida
- **Qué expresa:** Cuenta de clientes con actividad comercial en el año anterior.
- **Lógica:** 
  1. Identificar facturación correspondiente al año anterior.
  2. Contar clientes únicos en ese periodo.
  3. Aplicar filtros contextuales.

---