## Visual: Clientes activos — evolución mensual por representante
- **Tipo:** gráfico (eje temporal)
- **Qué muestra:** Evolución mensual del número de clientes activos por representante para el periodo seleccionado.
- **Funcionalidad:** Permite analizar la tendencia mensual de clientes activos por representante; sirve para detectar meses con alta o baja actividad y comparar representantes a lo largo del año.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de clientes considerados activos en cada mes.
- **Lógica:**
  1. Contar clientes que tienen al menos una transacción dentro del mes.
  2. Agrupar por mes del calendario y por representante.
  3. Aplicar el filtro de periodo actual según el contexto temporal seleccionado.

---

## Visual: Crecimiento en número de clientes por representante
- **Tipo:** KPI / gráfico de variación
- **Qué muestra:** Variación (absoluta y/o porcentual) del número de clientes por representante respecto al periodo anterior (generalmente año anterior o periodo comparativo).
- **Funcionalidad:** Identificar representantes con aumento o descenso en la captación o retención de clientes; usar como métrica de desempeño comparativa.

### Cálculo o lógica de la medida
- **Qué expresa:** Incremento o decremento del número de clientes respecto al periodo de comparación.
- **Lógica:**
  1. Calcular clientes del periodo actual.
  2. Calcular clientes del periodo de comparación (por ejemplo, año anterior).
  3. Obtener diferencia absoluta y porcentaje de cambio ((actual - previo) / previo * 100).

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de plantas disponibles para filtrar el informe.
- **Funcionalidad:** Filtrar todos los visuales del informe por la planta seleccionada, permitiendo análisis por ubicación de producción o distribución.

---

## Visual: Cantidad vendida — evolución mensual por representante (año actual)
- **Tipo:** gráfico (eje temporal)
- **Qué muestra:** Volumen o cantidad de unidades vendidas por mes para cada representante durante el año actual.
- **Funcionalidad:** Evaluar la estacionalidad de las ventas en unidades por representante y detectar meses de mayor o menor actividad en términos de cantidades.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de unidades vendidas en el periodo actual.
- **Lógica:**
  1. Sumar la cantidad de unidades de las líneas de venta dentro del periodo del año actual.
  2. Desglosar por mes y representante.
  3. Aplicar filtros de contexto (planta, provincia, empresa, etc.).

---

## Visual: Crecimiento de pedidos por representante
- **Tipo:** KPI / gráfico de variación
- **Qué muestra:** Variación en el número de pedidos gestionados por cada representante respecto al periodo de comparación.
- **Funcionalidad:** Detectar cambios en la actividad de pedidos por representante y evaluar eficiencia o volumen comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Cambio en la cantidad de pedidos entre periodos comparativos.
- **Lógica:**
  1. Contar pedidos del periodo actual por representante.
  2. Contar pedidos del periodo de comparación.
  3. Calcular diferencia absoluta y porcentaje de cambio.

---

## Visual: Promedio de clientes por representante
- **Tipo:** KPI
- **Qué muestra:** Media del número de clientes atendidos por representante en el periodo seleccionado.
- **Funcionalidad:** Facilita comparar la carga media de clientes entre representantes y monitorizar si se mantiene la cobertura comercial esperada.

### Cálculo o lógica de la medida
- **Qué expresa:** Valor medio de clientes asociados a cada representante.
- **Lógica:**
  1. Calcular el total de clientes activos en el periodo.
  2. Dividir por el número de representantes considerados en el periodo.

---

## Visual: Pedidos facturados por representante (detalle)
- **Tipo:** tabla o gráfico por categoría
- **Qué muestra:** Número de pedidos facturados por cada representante, listado o visualizado por filas/barras.
- **Funcionalidad:** Permite identificar representantes con mayor número de pedidos facturados y ordenar/filtrar para análisis detallado.

---

## Visual: Media de cantidad por representante
- **Tipo:** KPI / indicador
- **Qué muestra:** Media de unidades vendidas por representante en el periodo seleccionado.
- **Funcionalidad:** Evaluar el comportamiento medio de ventas en unidades por representante y detectar outliers.

### Cálculo o lógica de la medida
- **Qué expresa:** Cantidad promedio de unidades vendidas por representante.
- **Lógica:**
  1. Sumar unidades vendidas por representante en el periodo.
  2. Dividir por el número de transacciones o por el número de representantes según la definición de media deseada.

---

## Visual: Facturación total
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total facturado en el periodo seleccionado.
- **Funcionalidad:** Medir el volumen de negocio generado; sirve de referencia principal para objetivos comerciales y para comparar con periodos anteriores.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma monetaria de todas las facturas dentro del periodo.
- **Lógica:**
  1. Sumar el importe neto de facturación de todas las líneas/facturas.
  2. Aplicar filtros de contexto (representante, planta, provincia, empresa, periodo).

---

## Visual: Cantidad año actual por representante (tabla)
- **Tipo:** tabla / matriz
- **Qué muestra:** Cantidad total (unidades) vendida durante el año actual, desglosada por representante.
- **Funcionalidad:** Permite comparar rendimiento en unidades entre representantes en el periodo anual corriente.

---

## Visual: Media de cantidad por representante — año anterior (KPI)
- **Tipo:** KPI
- **Qué muestra:** Media de unidades vendidas por representante correspondiente al año anterior.
- **Funcionalidad:** Comparar la media anterior con la media actual para medir tendencias y evolución.

### Cálculo o lógica de la medida
- **Qué expresa:** Media histórica de unidades por representante en el año anterior.
- **Lógica:**
  1. Filtrar datos al año anterior.
  2. Calcular media de unidades por representante como suma unidades / número de representantes.

---

## Visual: Media de facturación por representante — año anterior (KPI)
- **Tipo:** KPI
- **Qué muestra:** Media del importe facturado por representante en el año anterior.
- **Funcionalidad:** Referencia histórica para comparar la facturación media actual por representante.

### Cálculo o lógica de la medida
- **Qué expresa:** Facturación media por representante en el periodo anterior.
- **Lógica:**
  1. Filtrar datos al año anterior.
  2. Sumar facturación y dividir por el número de representantes.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de provincias para filtrar el informe.
- **Funcionalidad:** Acotar el análisis geográficamente para ver desempeño por provincia.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer) / eje temporal
- **Qué muestra:** Despliegue de los meses del año para filtrar o navegar por periodos mensuales.
- **Funcionalidad:** Permite seleccionar meses concretos o recorrer la serie temporal para ajustar los visuales a periodos mensuales.

---

## Visual: Facturación año actual por representante
- **Tipo:** gráfico (barras o columnas)
- **Qué muestra:** Facturación acumulada del año actual, desglosada por representante.
- **Funcionalidad:** Comparar la contribución de cada representante al total facturado en el año en curso.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe facturado durante el año actual por cada representante.
- **Lógica:**
  1. Filtrar al año actual.
  2. Sumar importes por representante.
  3. Mostrar en eje por representante.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas (o razones sociales) disponibles en el modelo.
- **Funcionalidad:** Filtrar el informe por empresa para análisis multiempresa o por entidad legal.

---

## Visual: Distribución por tipo de factura
- **Tipo:** gráfico (pie/columnas)
- **Qué muestra:** Reparto de la actividad según el tipo de factura (por ejemplo, normal, rectificativa, proforma).
- **Funcionalidad:** Analizar la composición por tipo de factura y detectar incidencias en facturación o anomalías por tipo.

---

## Visual: Evolución mensual de facturación por representante (gráfico alternativo)
- **Tipo:** gráfico (línea/columnas)
- **Qué muestra:** Evolución mensual de la facturación por representante (otra vista del mismo KPI temporal).
- **Funcionalidad:** Proporciona una vista temporal alternativa para comparar patrones mensuales entre representantes.

---

## Visual: Crecimiento por representante (facturación)
- **Tipo:** KPI / gráfico
- **Qué muestra:** Variación de la facturación por representante respecto al periodo anterior.
- **Funcionalidad:** Identificar representantes con mejor o peor evolución en facturación y priorizar acciones comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Cambio porcentual o absoluto en facturación entre periodos.
- **Lógica:**
  1. Calcular facturación periodo actual por representante.
  2. Calcular facturación periodo previo por representante.
  3. Calcular diferencia y porcentaje de cambio.

---

## Visual: Promedio de clientes por representante — periodo pasado
- **Tipo:** KPI
- **Qué muestra:** Media de clientes por representante correspondiente al periodo pasado (normalmente año anterior).
- **Funcionalidad:** Referencia histórica para evaluar cambios en cobertura de clientes por representante.

---

## Visual: Promedio de pedidos por representante
- **Tipo:** KPI
- **Qué muestra:** Media del número de pedidos asignados o gestionados por representante en el periodo seleccionado.
- **Funcionalidad:** Medir la carga operativa media por representante y comparar eficiencia entre equipos.

### Cálculo o lógica de la medida
- **Qué expresa:** Número medio de pedidos por representante.
- **Lógica:**
  1. Contar pedidos por representante en el periodo.
  2. Calcular la media entre los representantes considerados.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar el informe.
- **Funcionalidad:** Permite analizar métricas centradas en uno o varios clientes concretos.

---

## Visual: Nº pedidos facturados — evolución mensual por representante
- **Tipo:** gráfico (eje temporal)
- **Qué muestra:** Evolución mensual del número de pedidos facturados por representante.
- **Funcionalidad:** Detectar meses con mayor volumen de facturación en número de pedidos y comparar la cadencia de pedidos entre representantes.

---

## Visual: Selector de representante (lista)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes disponibles para filtrar el informe.
- **Funcionalidad:** Permite centrar el análisis en uno o varios representantes específicos y actualizar todos los visuales relacionados.

---

## Visual: Promedio de pedidos por representante — año pasado
- **Tipo:** KPI
- **Qué muestra:** Media de pedidos por representante correspondiente al año pasado.
- **Funcionalidad:** Punto de referencia histórico para comparar la media actual de pedidos.

---

## Visual: Media de facturación por representante
- **Tipo:** KPI
- **Qué muestra:** Facturación media por representante en el periodo seleccionado.
- **Funcionalidad:** Indicar la contribución promedio por representante y facilitar identificaciones de desviaciones.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe medio facturado por representante.
- **Lógica:**
  1. Sumar facturación por representante.
  2. Dividir por el número de representantes activos en el periodo.

---

## Visual: Crecimiento de clientes por representante
- **Tipo:** KPI / gráfico de variación
- **Qué muestra:** Cambio en el número de clientes por representante respecto al periodo anterior.
- **Funcionalidad:** Medir la capacidad de cada representante para ganar o perder clientes en comparación con el periodo anterior.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años del calendario para cambiar el contexto temporal del informe.
- **Funcionalidad:** Permite comparar periodos anuales y fijar el año de análisis.

---

## Visual: Clientes activos por representante (detalle)
- **Tipo:** tabla / gráfico por categoría
- **Qué muestra:** Número de clientes activos por representante en el periodo seleccionado (no sólo año actual).
- **Funcionalidad:** Ofrece detalle por representante del estado de su cartera activa para planes de acción comerciales.

---

## Visual: Selector YTD (Year-To-Date)
- **Tipo:** selector / Kpi temporal
- **Qué muestra:** Indicador o control para seleccionar el modo YTD (acumulado desde inicio de año hasta la fecha).
- **Funcionalidad:** Cambiar el contexto temporal a acumulado del año en curso para ver valores Year-To-Date en todos los visuales.

---

Notas de uso general
- Los selectores de planta, provincia, empresa, cliente y representante filtran de forma cruzada los gráficos y KPIs de la página.
- Las métricas de crecimiento, medias y KPls comparativos están definidas como indicadores de variación temporal (periodo actual vs periodo previo) y se deben interpretar siempre en el contexto temporal seleccionado (meses, año, YTD).