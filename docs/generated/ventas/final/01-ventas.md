## Visual: Selector de tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite filtrar el informe por el tipo de factura (por ejemplo: factura, nota de crédito, proforma).
- **Funcionalidad:** Al seleccionar uno o varios tipos de factura se actualizan todas las visualizaciones de la página para analizar la facturación, número de facturas y métricas asociadas sólo para los tipos elegidos.

---

## Visual: KPI — Facturación año anterior
- **Tipo:** KPI
- **Qué muestra:** Importe total facturado en el año anterior.
- **Funcionalidad:** Indicador rápido para comparar el desempeño histórico frente al año actual y como referencia en cálculos de variación interanual.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de facturación acumulada correspondiente al año anterior al seleccionado.
- **Lógica:**  
  1. Sumar los importes de facturación correspondientes al periodo anual anterior.  
  2. Respetar los filtros de entidad aplicados (cliente, representante, planta, tipo de factura).

---

## Visual: KPI — Facturación total (actual)
- **Tipo:** KPI
- **Qué muestra:** Importe total facturado en el periodo actualmente seleccionado (por defecto año en curso).
- **Funcionalidad:** Valor principal del informe para medir ventas en el periodo seleccionado y comparar con objetivos o años previos.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de ventas facturadas en el periodo activo del informe.
- **Lógica:**  
  1. Sumar los importes de las facturas dentro del rango temporal seleccionado.  
  2. Aplicar los filtros de segmento (cliente, empresa, etc.) definidos por el usuario.

---

## Visual: Selector de representante comercial
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales para filtrar datos por vendedor.
- **Funcionalidad:** Permite analizar facturación, pedidos y clientes por responsable comercial. Seleccionar un representante limita todas las visualizaciones al ámbito de ese vendedor.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Plantas o centros logísticos para filtrar la información por origen de la venta.
- **Funcionalidad:** Útil para desglosar facturación y rentabilidad por ubicación de producción o envío.

---

## Visual: KPI — Crecimiento de facturación
- **Tipo:** KPI (porcentaje)
- **Qué muestra:** Variación porcentual de la facturación respecto al periodo de comparación (normalmente interanual).
- **Funcionalidad:** Mide la evolución de las ventas en términos relativos y destaca tendencias de crecimiento o contracción.

### Cálculo o lógica de la medida
- **Qué expresa:** Porcentaje de variación entre la facturación del periodo seleccionado y la facturación del periodo de referencia (p. ej. año anterior).
- **Lógica:**  
  1. Calcular facturación del periodo actual.  
  2. Calcular facturación del periodo de comparación.  
  3. Aplicar fórmula: (Facturación actual - Facturación comparación) / Facturación comparación.  
  4. Mostrar con formato porcentual y, opcionalmente, con semáforo de variación.

---

## Visual: KPI — Facturación este año
- **Tipo:** KPI
- **Qué muestra:** Total facturado en el año en curso hasta la fecha o hasta el filtro temporal activo.
- **Funcionalidad:** Permite seguir la evolución acumulada del año y sirve como base para comparativas YTD y objetivos.

### Cálculo o lógica de la medida
- **Qué expresa:** Sumatorio de la facturación para el año corriente según el calendario seleccionado.
- **Lógica:**  
  1. Filtrar datos al año corriente.  
  2. Sumar importes de facturación respetando filtros adicionales.

---

## Visual: KPI — Clientes activos (año actual)
- **Tipo:** KPI
- **Qué muestra:** Número de clientes con actividad (facturación o pedidos) en el periodo del año actual.
- **Funcionalidad:** Métrica de base para evaluar penetración comercial y retención en el periodo vigente.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de clientes únicos que han generado al menos una transacción en el año actual.
- **Lógica:**  
  1. Identificar transacciones dentro del año actual.  
  2. Contar clientes distintos asociados a esas transacciones.

---

## Visual: Gráfico comparativo mensualmente — Rentabilidad (año actual vs año anterior)
- **Tipo:** gráfico (líneas/columnas comparativas)
- **Qué muestra:** Evolución mensual de la rentabilidad para el año actual comparada con el año anterior.
- **Funcionalidad:** Permite analizar la estacionalidad y comparar la eficiencia (margen/rentabilidad) mes a mes entre ambos años. El visual contiene 1 filtro activo (probablemente selección de rango de meses o YTD).

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad mensual calculada por periodo para cada año.
- **Lógica:**  
  1. Calcular margen o ratio de rentabilidad por mes (p. ej. margen bruto / facturación).  
  2. Mostrar series separadas para año actual y año anterior.  
  3. Respetar el filtro de meses o acumulado aplicado.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas o unidades de negocio para filtrar los datos.
- **Funcionalidad:** Cambiar el alcance del análisis al seleccionar una o varias empresas, actualizando todas las métricas y gráficos.

---

## Visual: Gráfico comparativo mensualmente — Facturación (año actual vs año anterior)
- **Tipo:** gráfico (líneas/columnas comparativas)
- **Qué muestra:** Evolución mensual de la facturación del año actual frente al año anterior.
- **Funcionalidad:** Permite visualizar tendencias de ventas, identificar meses de mayor actividad y comparar desempeño anual. El visual tiene 1 filtro activo (p. ej. selección de meses o acumulado).

### Cálculo o lógica de la medida
- **Qué expresa:** Importe facturado por mes para cada año comparado.
- **Lógica:**  
  1. Agrupar facturación por mes y año.  
  2. Mostrar dos series: año actual y año anterior.  
  3. Aplicar filtros de selección de periodo o YTD según corresponda.

---

## Visual: KPI — Clientes nuevos (año actual)
- **Tipo:** KPI
- **Qué muestra:** Número de clientes que han realizado su primera compra en el año actual.
- **Funcionalidad:** Indicador de captación que ayuda a medir la eficacia comercial y de marketing en el periodo.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de clientes cuya primera transacción registrada corresponde al año actual.
- **Lógica:**  
  1. Determinar la fecha de primera transacción por cliente.  
  2. Contar aquellos cuya fecha inicial cae en el año actual.

---

## Visual: Selector acumulado año (YTD)
- **Tipo:** selector (slicer / toggle)
- **Qué muestra:** Opción para activar o desactivar el cálculo acumulado hasta la fecha (Year To Date).
- **Funcionalidad:** Al activar YTD, varias visualizaciones cambian a mostrar valores acumulados desde inicio de año hasta la fecha seleccionada; si está desactivado, muestran valores por periodo (por ejemplo, mes).

### Cálculo o lógica de la medida
- **Qué expresa:** Selección que controla si las medidas se calculan como acumulado desde el inicio del año.
- **Lógica:**  
  1. Si YTD activo, sumar valores desde 1 de enero hasta la fecha seleccionada.  
  2. Si YTD inactivo, mostrar valores del periodo exacto seleccionado (p. ej. mes).

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario para filtrar los datos.
- **Funcionalidad:** Cambiar el año de análisis para todas las métricas y comparativas interanuales.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar el informe por cliente específico.
- **Funcionalidad:** Permite analizar facturación, rentabilidad y pedidos a nivel de cliente. Al seleccionar un cliente, se actualizan las tablas y KPI relacionados.

---

## Visual: Selector de mes (por nombre)
- **Tipo:** selector (slicer)
- **Qué muestra:** Meses del año por su nombre para filtrar visualizaciones mensuales.
- **Funcionalidad:** Filtrar análisis por mes concreto o por rango de meses para comparar periodos dentro del año.

---

## Visual: KPI — Pedidos totales (último periodo)
- **Tipo:** KPI
- **Qué muestra:** Número total de pedidos registrados en el último periodo disponible o en el periodo seleccionado.
- **Funcionalidad:** Indica la carga operativa reciente y sirve como referencia para correlacionar con facturación. El visual tiene 1 filtro activo (probablemente ligado a la selección temporal o a un segmento específico).

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de pedidos en el último periodo definido por el informe.
- **Lógica:**  
  1. Identificar el periodo más reciente o el periodo seleccionado.  
  2. Contar todas las órdenes/pedidos emitidos en ese periodo.

---

## Visual: Tabla — Clientes y facturación del año actual
- **Tipo:** tabla (detalle)
- **Qué muestra:** Lista de clientes con su importe facturado en el año actual.
- **Funcionalidad:** Permite analizar contribución por cliente, ordenar por importe y detectar grandes cuentas o clientes con facturación baja. Es útil para exportar o profundizar en la cartera.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Provincias para filtrar los datos geográficamente.
- **Funcionalidad:** Analizar facturación y clientes por área geográfica, útil para distribución y logística.

---

## Visual: KPI — Número de facturas este año
- **Tipo:** KPI
- **Qué muestra:** Cantidad de facturas emitidas en el año en curso (o en el periodo seleccionado).
- **Funcionalidad:** Métrica operativa para evaluar volumen de transacciones y definir ratios promedio por factura.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de documentos de facturación emitidos en el año actual.
- **Lógica:**  
  1. Filtrar registros de facturas por el año en curso.  
  2. Contar las facturas válidas según criterios de negocio (p. ej. excluir anuladas).

---

## Visual: KPI — Crecimiento de clientes (escala)
- **Tipo:** KPI (porcentaje)
- **Qué muestra:** Variación porcentual del número de clientes respecto al periodo de comparación, con posible escalado/segmentación.
- **Funcionalidad:** Mide la evolución de la base de clientes y permite identificar tasas de crecimiento o pérdida por segmentación.

### Cálculo o lógica de la medida
- **Qué expresa:** Porcentaje de cambio en el número de clientes entre dos periodos comparados.
- **Lógica:**  
  1. Contar clientes en periodo actual.  
  2. Contar clientes en periodo de comparación.  
  3. Calcular (Actual - Comparación) / Comparación y aplicar formato porcentual.

---

## Visual: KPI — Clientes activos (año anterior)
- **Tipo:** KPI
- **Qué muestra:** Número de clientes con actividad en el año anterior.
- **Funcionalidad:** Referencia histórica para comparar retención y actividad con respecto al año actual. El visual dispone de 1 filtro activo (por ejemplo, segmentación por tipo de cliente).

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de clientes activos en el año precedente al seleccionado.
- **Lógica:**  
  1. Filtrar transacciones al año anterior.  
  2. Contar clientes únicos con transacciones en ese periodo.