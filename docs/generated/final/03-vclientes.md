## Página: V.CLIENTES

---

## Visual: Facturación (importe facturado)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total facturado en el periodo activo del informe.
- **Funcionalidad:** Proporciona un indicador rápido del volumen de ventas actual para contextualizar el resto de análisis. Sirve como referencia para comparaciones temporales y segmentadas por clientes, planta o representante.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Lista de clientes disponibles para filtrar el resto de visualizaciones de la página.
- **Funcionalidad:** Permite seleccionar uno o varios clientes para centrar el análisis en entidades concretas. Al elegir clientes, se actualizan tablas, gráficos y KPI asociados.

---

## Visual: Selector de representante
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Lista de representantes comerciales para filtrar los datos.
- **Funcionalidad:** Filtra el informe por responsable comercial, facilitando análisis de desempeño por representante y comparativas entre su cartera de clientes.

---

## Visual: Clientes por planta con histórico y crecimiento
- **Tipo:** tabla / matriz con métricas numéricas
- **Qué muestra:** Relación entre cliente y planta que incluye fecha de última compra, facturación del año actual, facturación del año anterior, diferencia de facturación y tasa de crecimiento.
- **Funcionalidad:** Permite analizar la evolución de la facturación por cliente y por planta, identificar clientes con caída o aumento de ventas y detectar oportunidades de reactivación según la fecha de última compra.

### Cálculo o lógica de las medidas
- **Qué expresa:**  
  - *Facturación del año actual:* importe total facturado en el año en curso.  
  - *Facturación del año anterior:* importe total facturado en el año anterior al actual.  
  - *Diferencia de facturación:* variación absoluta entre año actual y anterior.  
  - *Crecimiento:* variación porcentual entre año actual y año anterior.  
  - *Fecha de última compra:* fecha más reciente en la que el cliente registró una venta.
- **Lógica:**  
  1. Calcular la suma de importes por cliente y planta para el año activo.  
  2. Calcular la suma de importes por cliente y planta para el año anterior.  
  3. Diferencia = Facturación año actual − Facturación año anterior.  
  4. Crecimiento (%) = (Diferencia / Facturación año anterior) × 100; gestionar casos en los que el denominador sea cero para evitar divisiones por cero.  
  5. Fecha de última compra = valor mínimo/último de la fecha de compra según modelado (se muestra como referencia de actividad del cliente).

---

## Visual: Selector de mes (Nombre del mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombre de los meses para filtrar el periodo mensual del análisis.
- **Funcionalidad:** Permite aislar datos por mes calendario, útil para comparar periodos mensuales o analizar estacionalidad.

---

## Visual: Distribución por tipo de factura
- **Tipo:** gráfico (barra o pastel)
- **Qué muestra:** Distribución del importe facturado desglosado por tipo de factura (por ejemplo: factura normal, abono, rectificación).
- **Funcionalidad:** Permite evaluar la composición de la facturación por tipo de documento y detectar impactos de abonos o ajustes en el volumen facturado.

---

## Visual: Variación anual de la fecha de última compra de cliente
- **Tipo:** gráfico (serie temporal / columna por año)
- **Qué muestra:** Variación anual de la métrica relacionada con la fecha de última compra de clientes (por ejemplo, número de clientes cuya última compra corresponde a cada año o cambio interanual de esa fecha).
- **Funcionalidad:** Permite analizar tendencias en la recencia de compras de la cartera de clientes y detectar años con mayor o menor actividad de clientes.

### Cálculo o lógica de la medida
- **Qué expresa:** Cuenta o porcentaje de clientes agrupados por año según su fecha de última compra; además muestra la variación interanual.
- **Lógica:**  
  1. Para cada cliente, determinar el año de su última compra.  
  2. Contabilizar clientes por año.  
  3. Calcular variación interanual = (Valor año actual − Valor año anterior) / Valor año anterior × 100; gestionar divisiones por cero.

---

## Visual: Curva de Pareto / Ranking de clientes
- **Tipo:** gráfico combinado (barras + línea acumulada)
- **Qué muestra:** Ranking de clientes por facturación (orden descendente), porcentaje de clientes acumulado, importe total facturado y porcentaje del importe acumulado; incluye clasificación ABC de clientes.
- **Funcionalidad:** Identifica los clientes más relevantes por aportación a la facturación, facilita la definición de segmentos ABC (p. ej. A: clientes top que concentran la mayor parte de la facturación) y apoya decisiones comerciales sobre focalización y recursos.

### Cálculo o lógica de las medidas
- **Qué expresa:**  
  - *Rank de cliente:* posición del cliente ordenado por facturación.  
  - *% clientes acumulado:* proporción acumulada de clientes relativa al total del conjunto evaluado.  
  - *Importe facturado y facturado acumulado:* suma por cliente y su acumulado ordenado.  
  - *% facturado acumulado:* contribución acumulada de la facturación respecto al total.  
  - *Clasificación ABC:* segmentación basada en umbrales del % facturado acumulado.
- **Lógica:**  
  1. Ordenar clientes por facturación descendente.  
  2. Calcular suma acumulada de facturación y su proporción respecto al total.  
  3. Calcular % de clientes acumulado según el índice de orden.  
  4. Asignar clasificación ABC con reglas predefinidas (por ejemplo: A = hasta 80% acumulado, B = siguiente hasta 95%, C = resto), adaptando los umbrales según la política comercial.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas (entidades legales / compañías) disponibles en el modelo.
- **Funcionalidad:** Filtra el informe por empresa para analizar facturación y clientes por entidad.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de plantas o centros logísticos/producción.
- **Funcionalidad:** Permite filtrar por planta para analizar la facturación, clientes y actividad por ubicación física o centro operativo.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años del calendario disponibles en el modelo.
- **Funcionalidad:** Cambia el contexto temporal del informe entre años, afectando métricas anuales y comparativas.

---

## Visual: Indicador Year-to-Date (YTD)
- **Tipo:** KPI / tarjeta o medida temporal
- **Qué muestra:** Valor acumulado de la facturación desde el inicio del año hasta la fecha seleccionada en el calendario.
- **Funcionalidad:** Permite conocer el desempeño acumulado en el año en curso y compararlo con periodos anteriores o objetivos.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma acumulada de la facturación desde el primer día del año hasta la fecha de corte seleccionada.
- **Lógica:**  
  1. Definir el rango desde 1 de enero del año seleccionado hasta la fecha final del contexto (por ejemplo, fecha seleccionada o hoy).  
  2. Sumar importes de facturación dentro de ese rango temporal.  
  3. Si procede, comparar con YTD del año anterior para obtener delta absoluto o porcentaje.

---