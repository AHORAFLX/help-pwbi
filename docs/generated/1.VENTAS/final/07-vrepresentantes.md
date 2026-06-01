## Página: Representantes

Esta página ofrece un conjunto de visualizaciones orientadas al análisis de rendimiento por representante comercial: evolución temporal, comparativas año a año, métricas medias por representante, crecimiento en clientes y pedidos, y segmentación por cliente, provincia, empresa y planta. A continuación se documenta cada visual con su propósito, uso y, cuando procede, la lógica de cálculo.

---

## Visual: Selector de mes y representante (serie temporal por mes)
- **Tipo:** gráfico (serie temporal) + selector
- **Qué muestra:** Evolución mensual para cada representante, permitiendo comparar valores a lo largo de los meses del año.
- **Funcionalidad:** Filtrar y visualizar la serie temporal por representante y por mes; útil para identificar estacionalidad y tendencias mensuales en métricas seleccionadas (por ejemplo, facturación, número de pedidos o cantidad).

---

## Visual: Crecimiento en número de clientes por representante
- **Tipo:** gráfico / KPI (crecimiento)
- **Qué muestra:** Variación del número de clientes atendidos por representante respecto al periodo anterior (porcentaje o valor absoluto).
- **Funcionalidad:** Detectar representantes con mayor ganancia o pérdida de clientes y priorizar acciones comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Cambio relativo o absoluto del número de clientes en el periodo actual frente al precedente.
- **Lógica:**
  1. Sumar clientes únicos en el periodo actual por representante.
  2. Sumar clientes únicos en el periodo de comparación (mes anterior, trimestre anterior, o año anterior según contexto).
  3. Calcular diferencia y/o porcentaje: (Actual - Anterior) / Anterior.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de plantas operativas.
- **Funcionalidad:** Filtrar todas las visualizaciones de la página por planta, para analizar el rendimiento de representantes o métricas asociadas a cada ubicación de producción/distribución.

---

## Visual: Volumen por representante por mes (unidades año actual)
- **Tipo:** gráfico (serie temporal)
- **Qué muestra:** Cantidad de unidades vendidas por representante desglosada por mes para el año en curso.
- **Funcionalidad:** Analizar la contribución mensual de cada representante en unidades físicas y detectar picos o caídas en volumen.

---

## Visual: Crecimiento de pedidos por representante
- **Tipo:** gráfico / KPI (crecimiento)
- **Qué muestra:** Variación en el número de pedidos gestionados por representante respecto a un periodo anterior.
- **Funcionalidad:** Identificar representantes con incrementos o decrementos en actividad de pedidos para seguimiento operativo o comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Cambio en la cantidad de pedidos entre dos periodos.
- **Lógica:**
  1. Contar pedidos en el periodo actual por representante.
  2. Contar pedidos en el periodo de comparación.
  3. Calcular diferencia y/o porcentaje relativo.

---

## Visual: Media de clientes por representante
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Promedio de clientes asignados o activos por representante en el periodo seleccionado.
- **Funcionalidad:** Comparar la carga media de cartera entre representantes y detectar disparidades en cobertura.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio (media aritmética) del número de clientes por representante.
- **Lógica:**
  1. Sumar clientes únicos por representante en el periodo.
  2. Calcular la media sobre todos los representantes o sobre el subconjunto filtrado.

---

## Visual: Tabla representantes vs número de pedidos facturados
- **Tipo:** tabla / matriz
- **Qué muestra:** Listado de representantes con el número de pedidos facturados asociados a cada uno.
- **Funcionalidad:** Permite ordenar y filtrar para detectar representantes con mayor o menor intensidad de facturación en términos de pedidos.

---

## Visual: Media de cantidad por representante
- **Tipo:** KPI / métrica
- **Qué muestra:** Promedio de unidades vendidas por representante en el periodo seleccionado.
- **Funcionalidad:** Evaluar eficiencia comercial en términos de volumen medio gestionado por representante.

---

## Visual: Facturación total
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe facturado total en el periodo seleccionado.
- **Funcionalidad:** Métrica principal para seguimiento de ingresos; sirve como referencia para ratios por representante o media por pedido.

---

## Visual: Representantes vs cantidad (año actual)
- **Tipo:** gráfico / barras
- **Qué muestra:** Comparativa entre representantes mostrando la cantidad (unidades) vendida durante el año en curso.
- **Funcionalidad:** Clasificar representantes por volumen vendido y priorizar acciones comerciales sobre los top performers o los de menor rendimiento.

---

## Visual: Media de cantidad por representante — año anterior (KPI)
- **Tipo:** KPI comparativo
- **Qué muestra:** Media de unidades por representante correspondiente al año anterior, presentada como indicador para comparación con el año actual.
- **Funcionalidad:** Evaluación histórica rápida del rendimiento medio por representante y referencia para análisis de tendencia anual.

---

## Visual: Media de facturación por representante — año anterior (KPI)
- **Tipo:** KPI comparativo
- **Qué muestra:** Media de facturación por representante del año anterior.
- **Funcionalidad:** Punto de referencia para comparar la evolución de ingresos medios por representante entre años.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de provincias geográficas.
- **Funcionalidad:** Filtrar las visualizaciones de la página por provincia para analizar cobertura y rendimiento geográfico de la fuerza comercial.

---

## Visual: Selector de meses
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de meses (nombre de mes).
- **Funcionalidad:** Restringir la vista a meses concretos para análisis estacional o comparativo mes a mes.

---

## Visual: Facturación año actual por representante
- **Tipo:** gráfico / barras o columnas
- **Qué muestra:** Facturación acumulada en el año actual para cada representante.
- **Funcionalidad:** Comparar desempeño de ingresos entre representantes durante el año en curso; facilita identificar líderes y rezagados.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas clientes (razón social o cuenta).
- **Funcionalidad:** Filtrar el resto del informe para analizar el comportamiento por empresa cliente específica.

---

## Visual: Distribución por tipo de factura
- **Tipo:** gráfico (segmentación)
- **Qué muestra:** Reparto de la facturación o número de operaciones según tipo de factura (por ejemplo, ordinaria, rectificativa, proforma).
- **Funcionalidad:** Analizar la composición de la actividad comercial según tipos de documento y detectar incidencias administrativas o comerciales.

---

## Visual: Evolución por mes y representante (facturación)
- **Tipo:** gráfico (serie temporal)
- **Qué muestra:** Evolución mensual de la facturación por representante.
- **Funcionalidad:** Monitorizar la dinámica de ingresos a lo largo del año por representante; útil para campañas, incentivos o detección de tendencias.

---

## Visual: Crecimiento agregado por representante
- **Tipo:** gráfico / KPI (crecimiento)
- **Qué muestra:** Crecimiento global de las métricas clave (facturación, pedidos o clientes) por representante respecto al periodo anterior.
- **Funcionalidad:** Indicador consolidado para evaluar la evolución de cada representante en un único dato comparativo.

### Cálculo o lógica de la medida
- **Qué expresa:** Variación consolidada entre periodos.
- **Lógica:**
  1. Seleccionar la métrica principal (facturación, pedidos o clientes).
  2. Calcular la suma por representante en periodo actual y periodo anterior.
  3. Derivar diferencia absoluta y relativa.

---

## Visual: Media de clientes por representante — periodo pasado
- **Tipo:** KPI histórico
- **Qué muestra:** Media de clientes por representante en el periodo pasado (p. ej. año anterior o periodo comparable).
- **Funcionalidad:** Comparación histórica para entender cambio en cobertura de cartera.

---

## Visual: Media de pedidos por representante
- **Tipo:** KPI / métrica
- **Qué muestra:** Promedio de pedidos gestionados por representante en el periodo seleccionado.
- **Funcionalidad:** Evaluación de actividad operativa media por representante, útil para detectar desviaciones en eficiencia.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes.
- **Funcionalidad:** Filtrar el informe para ver métricas asociadas a clientes concretos y relacionarlas con el representante responsable.

---

## Visual: Serie temporal de pedidos facturados por mes y representante
- **Tipo:** gráfico (serie temporal)
- **Qué muestra:** Número de pedidos facturados distribuido por mes y por representante.
- **Funcionalidad:** Seguimiento mensual de la actividad de facturación por representante y detección de tendencias o anomalías.

---

## Visual: Lista de representantes (selector)
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Listado de representantes disponibles para filtrar la página.
- **Funcionalidad:** Permite seleccionar uno o varios representantes para focalizar el resto de visualizaciones en su rendimiento.

---

## Visual: Media de pedidos por representante — año pasado
- **Tipo:** KPI histórico
- **Qué muestra:** Promedio de pedidos por representante correspondiente al año pasado.
- **Funcionalidad:** Referencia para comparar la evolución de la actividad de pedidos entre años.

---

## Visual: Media de facturación por representante
- **Tipo:** KPI / métrica
- **Qué muestra:** Facturación media por representante en el periodo seleccionado.
- **Funcionalidad:** Indicador de rendimiento medio en ingresos por representante; base para programas de comisiones o análisis de productividad.

---

## Visual: Crecimiento de clientes por representante
- **Tipo:** gráfico / KPI (crecimiento)
- **Qué muestra:** Variación en el número de clientes por representante entre periodos.
- **Funcionalidad:** Evaluar captación o pérdida de clientes por representante y priorizar acciones comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Incremento o decremento en la cartera de clientes.
- **Lógica:**
  1. Contabilizar clientes únicos por representante en el periodo actual y en el periodo de comparación.
  2. Calcular diferencia y porcentaje.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles en el calendario.
- **Funcionalidad:** Cambiar el ámbito temporal del análisis para comparar años o seleccionar un año concreto.

---

## Visual: Representantes vs clientes activos
- **Tipo:** gráfico / barras o tabla
- **Qué muestra:** Número de clientes activos asignados a cada representante en el periodo seleccionado.
- **Funcionalidad:** Evaluar la cartera activa por representante y medir la ocupación comercial.

---

## Visual: Indicador Year-to-Date (YTD)
- **Tipo:** selector / KPI
- **Qué muestra:** Estado acumulado del año hasta la fecha para las métricas principales (facturación, pedidos, cantidad).
- **Funcionalidad:** Proporcionar una visión acumulada del desempeño anual actual, útil para seguimiento de objetivos y forecasting.

---

Notas de uso general
- Los selectores (mes, año, representante, planta, provincia, empresa y cliente) se combinan para segmentar todas las visualizaciones de la página y permiten análisis transversales por dimensión.
- Las métricas de *crecimiento* se interpretan como comparativas entre periodos (actual vs anterior) y suelen ofrecer tanto valor absoluto como porcentaje.
- Las métricas de *media* reflejan promedios por representante y sirven para normalizar el análisis entre representantes con carteras de distinto tamaño.