---

## Visual: Selección de tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de los distintos *tipos de factura* disponibles en el modelo (por ejemplo: factura normal, factura rectificativa, proforma) para filtrar el resto del informe.
- **Funcionalidad:** Permite segmentar todas las visualizaciones de la página por el tipo de documento facturado; actúa como filtro global para analizar sólo las facturas de interés.

---

## Visual: Facturación año anterior (KPI)
- **Tipo:** KPI
- **Qué muestra:** Importe total facturado correspondiente al *año anterior* respecto al periodo seleccionado.
- **Funcionalidad:** Indicador rápido para comparar el rendimiento del año anterior con el actual y servir de referencia para el análisis de evolución temporal.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de facturación agregada en el periodo que corresponde al año natural anterior.
- **Lógica:** 
  1. Sumar los importes de facturación dentro del intervalo de fechas que comprende el año anterior al año activo en el contexto.
  2. Respetar los filtros aplicados en la página (cliente, representante, planta, etc.).

---

## Visual: Facturación (total periodo seleccionado)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe facturado acumulado para el *periodo actualmente seleccionado* en el informe.
- **Funcionalidad:** Valor principal de referencia para el análisis financiero; se utiliza como base para comparativas y cálculos de variación.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de todos los importes facturados en el contexto de filtros activo.
- **Lógica:** Sumar los importes de las facturas filtradas por las selecciones de usuario (fecha, cliente, empresa, etc.).

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *representantes comerciales* para filtrar los datos.
- **Funcionalidad:** Permite segmentar ventas y KPIs por responsable comercial, facilitando análisis por cartera o desempeño individual.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *plantas* (centros de producción/almacen) disponibles en el modelo.
- **Funcionalidad:** Filtra todas las visualizaciones para analizar la facturación, pedidos y rentabilidad por planta.

---

## Visual: Crecimiento de facturación (porcentaje)
- **Tipo:** KPI / indicador de cambio
- **Qué muestra:** Porcentaje de *crecimiento o decrecimiento* de la facturación respecto al periodo de comparación (normalmente año anterior).
- **Funcionalidad:** Mide la variación relativa de facturación; usado para detectar tendencias y valorar objetivos comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Tasa de variación porcentual entre la facturación del periodo actual y la del periodo de comparación.
- **Lógica:** 
  1. Obtener facturación del periodo actual.
  2. Obtener facturación del periodo de comparación (habitualmente año anterior).
  3. Calcular ((Actual - Comparación) / Comparación) * 100.
  4. Manejar casos de comparación cero para evitar divisiones por cero.

---

## Visual: Facturación año actual (KPI)
- **Tipo:** KPI
- **Qué muestra:** Importe total facturado durante el *año en curso* (según la selección de año/periodo).
- **Funcionalidad:** Indicador de rendimiento acumulado del año vigente para seguimiento de objetivos y comparativas.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de importes facturados dentro del año natural activo.
- **Lógica:** Sumar importes facturados filtrados al año en curso y demás filtros aplicados en la página.

---

## Visual: Clientes activos (año actual) — KPI
- **Tipo:** KPI
- **Qué muestra:** Número de *clientes activos* en el año actual (clientes con al menos una operación/sale en el periodo).
- **Funcionalidad:** Indicador de alcance comercial y base de clientes que han generado actividad en el año vigente.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de clientes con operaciones registradas en el periodo del año actual.
- **Lógica:** 
  1. Identificar clientes con facturación/pedidos en el año en curso.
  2. Contar clientes distintos dentro de ese conjunto.
  3. Respetar segmentaciones aplicadas (empresa, representante, provincia, etc.).

---

## Visual: Rentabilidad mensual — Actual vs Anterior
- **Tipo:** gráfico (líneas/columnas comparativas)
- **Qué muestra:** Evolución mensual de la *rentabilidad* para el año actual frente al año anterior, con eje de meses.
- **Funcionalidad:** Permite comparar mes a mes la rentabilidad entre años para identificar estacionalidad y meses con mejor/mayor margen.

### Cálculo o lógica de la medida
- **Qué expresa:** Margen o rentabilidad (normalmente en porcentaje) calculada para cada mes del año.
- **Lógica:** 
  1. Calcular rentabilidad como relación entre resultado (beneficio) y facturación para cada mes.
  2. Agregar por mes separando año actual y año anterior.
  3. Mostrar ambas series en el mismo eje temporal para comparación.
  4. La visual cuenta con un filtro de año para controlar el periodo mostrado.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *empresas* (entidades legales/centros) dentro del grupo.
- **Funcionalidad:** Filtra el informe para analizar ventas, rentabilidad y clientes por empresa.

---

## Visual: Evolución mensual de facturación — Actual vs Anterior
- **Tipo:** gráfico (líneas/columnas comparativas)
- **Qué muestra:** Facturación por mes del *año actual* frente al *año anterior*, con eje de meses.
- **Funcionalidad:** Visual de comparación temporal para detectar tendencias, estacionalidad y desviaciones entre años.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe facturado por mes para cada año comparado.
- **Lógica:** 
  1. Agrupar la facturación por mes.
  2. Separar series por año (actual y anterior).
  3. Respetar filtros de contexto (empresa, planta, representante).  
  4. La visual dispone de al menos un filtro de contexto activo (por ejemplo, selección de año).

---

## Visual: Clientes nuevos este año (KPI)
- **Tipo:** KPI
- **Qué muestra:** Número de *clientes nuevos* que han hecho su primera compra durante el año actual.
- **Funcionalidad:** Indicador de captación que muestra la eficacia comercial en incorporación de nuevos clientes durante el ejercicio.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de clientes cuya primera fecha de operación coincide con el año en curso.
- **Lógica:** 
  1. Identificar la fecha de primera operación por cliente.
  2. Contar los clientes cuya primera operación cae dentro del año en curso.
  3. Considerar filtros de segmento si se aplican.

---

## Visual: Selector de tipo de acumulado (YTD)
- **Tipo:** selector (slicer / toggle)
- **Qué muestra:** Opción para alternar la vista entre valores acumulados *Year-to-Date* y valores por periodo completo.
- **Funcionalidad:** Cambia el comportamiento temporal de las medidas para mostrar acumulados hasta la fecha o valores periódicos.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *años* disponibles en el calendario para filtrar el análisis.
- **Funcionalidad:** Determina el año en contexto para las medidas (KPI y series temporales) y para las comparativas interanuales.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *clientes* para filtrar los datos.
- **Funcionalidad:** Permite focalizar el análisis en un cliente concreto o en un conjunto de clientes seleccionados.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *meses* para filtrar las visualizaciones por periodo mensual.
- **Funcionalidad:** Filtra gráficos y KPIs al mes seleccionado, útil para análisis puntual o comparaciones mensuales.

---

## Visual: Pedidos totales (último periodo)
- **Tipo:** KPI
- **Qué muestra:** Número total de *pedidos* registrados en el *último periodo* definido (por ejemplo, último mes o última semana según configuración).
- **Funcionalidad:** Indicador operativo para seguimiento inmediato del volumen de pedidos en el periodo más reciente.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de pedidos en el último periodo de referencia.
- **Lógica:** 
  1. Determinar el último periodo completo en el calendario (definido por la configuración del informe).
  2. Contar pedidos asociados a ese periodo.
  3. Aplicar filtros contextuales activos.

---

## Visual: Tabla / gráfico de facturación por cliente (año actual)
- **Tipo:** tabla o gráfico (lista/ranking)
- **Qué muestra:** Facturación del *año actual* desglosada por cliente, mostrando importes por cliente en el periodo.
- **Funcionalidad:** Permite identificar clientes con mayor volumen de facturación, ordenar, y profundizar para análisis de cartera y gestión comercial.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *provincias* para segmentación geográfica.
- **Funcionalidad:** Filtra las métricas y series por ubicación geográfica del cliente o punto de venta.

---

## Visual: Número de facturas este año (KPI)
- **Tipo:** KPI
- **Qué muestra:** Cantidad total de *facturas emitidas* durante el año en curso.
- **Funcionalidad:** Métrica de actividad operativa que complementa la facturación económica con el volumen de documentos emitidos.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de facturas registradas en el año natural actual.
- **Lógica:** 
  1. Contar facturas cuyo fecha de emisión pertenezca al año en curso.
  2. Respetar filtros (empresa, planta, tipo de factura).

---

## Visual: Crecimiento de clientes (índice escalado)
- **Tipo:** KPI / indicador de crecimiento
- **Qué muestra:** Variación o crecimiento del *número de clientes* en formato escalado o índice (por ejemplo, puntos o porcentaje).
- **Funcionalidad:** Monitorea la evolución de la base de clientes y facilita la comparación de crecimiento en periodos consecutivos.

### Cálculo o lógica de la medida
- **Qué expresa:** Tasa o índice de crecimiento de la base de clientes entre dos periodos comparados.
- **Lógica:** 
  1. Calcular número de clientes en periodo actual y periodo de referencia.
  2. Calcular la variación absoluta y/o porcentual.
  3. Aplicar escala o normalización si es necesario para la visualización.

---

## Visual: Clientes activos (año anterior) — KPI
- **Tipo:** KPI
- **Qué muestra:** Número de *clientes activos* durante el año anterior.
- **Funcionalidad:** Referencia histórica que permite comparar la base de clientes activos año contra año.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de clientes con actividad en el año anterior.
- **Lógica:** 
  1. Identificar clientes con operaciones en el año natural anterior.
  2. Contar clientes distintos y aplicar los filtros de contexto.

---