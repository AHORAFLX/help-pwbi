## Visual: Facturación total
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total facturado en el contexto temporal y filtros aplicados.
- **Funcionalidad:** Permite monitorizar el volumen de ventas en el periodo seleccionado y actúa como punto de referencia para comparar con otras métricas del informe. Al seleccionar el KPI se aplican filtros cruzados al resto de visualizaciones.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes facturados en el contexto seleccionado.
- **Lógica:** 
  1. Agrega los importes de las facturas que cumplen los criterios de filtros (empresa, planta, cliente, periodo, tipo de factura).
  2. Respeta el contexto de tiempo seleccionado (mes, año o YTD).
  3. Devuelve un valor único que se muestra como KPI.

---

## Visual: Selector de cliente
- **Tipo:** selector (lista)
- **Qué muestra:** Listado de clientes disponibles en el modelo.
- **Funcionalidad:** Filtro de informe por cliente. Permite seleccionar uno o varios clientes para filtrar todas las visualizaciones relacionadas y analizar métricas específicas por cliente.

---

## Visual: Selector de representante
- **Tipo:** selector (lista)
- **Qué muestra:** Listado de representantes comerciales.
- **Funcionalidad:** Permite filtrar el informe por representante para analizar la facturación, actividad y comportamiento de clientes gestionados por cada representante.

---

## Visual: Tabla cliente–planta con métricas de facturación y recencia
- **Tipo:** tabla/matriz detallada
- **Qué muestra:** Por combinación cliente–planta: fecha de última compra, facturación del año actual, facturación del año anterior, diferencia de facturación y crecimiento (%).
- **Funcionalidad:** Proporciona una vista granular para comparar la evolución de la facturación por cliente y por planta, identificar clientes con caída o crecimiento y evaluar recencia de compra.

### Cálculo o lógica de las medidas
- **Fecha de última compra**
  - **Qué expresa:** Fecha de la última transacción registrada para el cliente en el contexto planta.
  - **Lógica:** Se muestra la fecha registrada como última compra agregada al nivel cliente–planta según la lógica de agregación del modelo.
- **Facturación año actual**
  - **Qué expresa:** Importe facturado en el año en curso para ese cliente–planta.
  - **Lógica:** Suma de importes filtrada por el rango temporal correspondiente al año actual según el calendario seleccionado.
- **Facturación año anterior**
  - **Qué expresa:** Importe facturado en el año anterior al periodo actual.
  - **Lógica:** Suma de importes en el periodo equivalente del año anterior para permitir comparaciones interanuales.
- **Diferencia de facturación**
  - **Qué expresa:** Variación absoluta entre facturación del año actual y del año anterior.
  - **Lógica:** Restar facturación año anterior de facturación año actual.
- **Crecimiento (%)**
  - **Qué expresa:** Variación porcentual interanual de la facturación.
  - **Lógica:** (Facturación año actual − Facturación año anterior) / Facturación año anterior. Cuando la facturación del año anterior es cero se gestiona el divisor para evitar errores y mostrar un indicador coherente (por ejemplo, definición de crecimiento como 100% o como no aplicable según la configuración del modelo).

---

## Visual: Selector de mes (Nombre de mes)
- **Tipo:** selector (lista desplegable por mes)
- **Qué muestra:** Nombres de los meses (enero, febrero, ...).
- **Funcionalidad:** Filtra el informe por mes calendario, permitiendo ver datos mensuales concretos o comparar meses distintos. Afecta a todas las medidas temporales del informe.

---

## Visual: Distribución por tipo de factura
- **Tipo:** gráfico (barras o pastel)
- **Qué muestra:** Distribución de la facturación o del número de documentos según el tipo de factura.
- **Funcionalidad:** Permite analizar qué tipos de facturación (por ejemplo, factura normal, abono, rectificativa) explican el volumen total. Sirve para segmentar la facturación y filtrar por tipo de factura para análisis detallados.

---

## Visual: Evolución anual de la fecha de última compra
- **Tipo:** gráfico de líneas o barras (serie temporal anual)
- **Qué muestra:** Variación por año asociada a la fecha de última compra de clientes —por ejemplo, número de clientes cuya última compra corresponde a cada año o una métrica de recencia agregada por año.
- **Funcionalidad:** Detecta tendencias en la recencia de compra de la base de clientes, identifica años con mayor o menor actividad y ayuda a definir acciones comerciales por cohortes temporales.

### Cálculo o lógica de la medida
- **Qué expresa:** Variación anual de la métrica de recencia o del conteo de clientes por año de última compra.
- **Lógica:** 
  1. Agrupa clientes por año de su última compra.
  2. Calcula el valor de interés por año (conteo de clientes o promedio de recencia).
  3. Calcula la variación interanual para mostrar crecimiento o decrecimiento año a año.

---

## Visual: Análisis ABC y curva acumulada por cliente
- **Tipo:** gráfico combinado (barras por cliente + línea de % acumulado / gráfico de Pareto)
- **Qué muestra:** Ranking de clientes por facturación, porcentaje acumulado de clientes, importe total facturado por cliente, facturado acumulado y clasificación ABC.
- **Funcionalidad:** Identifica los clientes más relevantes para la facturación (top clientes), evalúa la concentración de ventas y clasifica clientes en categorías A/B/C para priorización comercial.

### Cálculo o lógica de las medidas
- **Rank de cliente**
  - **Qué expresa:** Posición del cliente ordenado por facturación descendente.
  - **Lógica:** Orden descendente por importe facturado agregado; asignación de posición numérica.
- **% Clientes acumulado**
  - **Qué expresa:** Proporción acumulada de clientes respecto al total para el ranking mostrado.
  - **Lógica:** Conteo acumulado de clientes dividido por el total de clientes del conjunto.
- **Importe total facturado / Facturado acumulado**
  - **Qué expresa:** Importe por cliente y la suma acumulada en el orden del ranking.
  - **Lógica:** Suma de importe por cliente; cálculo de la suma acumulada según el orden de facturación.
- **% Facturado acumulado**
  - **Qué expresa:** Porcentaje acumulado del total de facturación explicado por los clientes ordenados.
  - **Lógica:** Suma acumulada de facturación dividida por la facturación total.
- **Clasificación ABC**
  - **Qué expresa:** Segmentación de clientes en A/B/C según su contribución acumulada a la facturación.
  - **Lógica:** Asignación de categoría en función de umbrales sobre el % facturado acumulado definidos en el modelo (por ejemplo, top contribuyentes como A, siguientes como B, resto como C; umbrales configurables).

---

## Visual: Selector de empresa
- **Tipo:** selector (lista)
- **Qué muestra:** Listado de empresas o unidades legales disponibles en el modelo.
- **Funcionalidad:** Filtra el informe por empresa para analizar la facturación y actividad por entidad.

---

## Visual: Selector de planta
- **Tipo:** selector (lista)
- **Qué muestra:** Listado de plantas o centros logísticos.
- **Funcionalidad:** Permite segmentar el análisis por planta, útil para comparar rendimiento por ubicación o centro de fabricación/distribución.

---

## Visual: Selector de año
- **Tipo:** selector (lista)
- **Qué muestra:** Años disponibles en el calendario del modelo.
- **Funcionalidad:** Filtra el informe por año completo, ajustando todas las medidas temporales al año seleccionado para facilitar comparaciones anuales.

---

## Visual: Indicador Year-to-Date (YTD)
- **Tipo:** selector / indicador lógico (YTD)
- **Qué muestra:** Estado o filtro que aplica la lógica Year-to-Date (acumulado desde el inicio del año hasta la fecha seleccionada).
- **Funcionalidad:** Activa o aplica cálculos acumulados desde el 1 de enero del año seleccionado hasta la fecha de corte. Afecta a las medidas acumuladas y a las comparaciones parciales del año en curso frente a periodos completos anteriores.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma acumulada de las métricas desde el inicio del año hasta la fecha final del contexto.
- **Lógica:** 
  1. Define el rango de fechas desde el 1 de enero del año seleccionado hasta la fecha de corte (hoy o la fecha seleccionada en el slicer).
  2. Agrega las medidas (por ejemplo, facturación) dentro de ese rango.
  3. Devuelve el acumulado YTD para su uso en comparaciones y en la visualización de tendencias parciales del año.