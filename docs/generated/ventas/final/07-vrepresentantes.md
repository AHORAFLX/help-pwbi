---

## Visual: Evolución mensual de clientes activos (año actual) por representante
- **Tipo:** Gráfico de líneas / serie temporal.
- **Qué muestra:** Número de clientes activos durante el año en curso, desglosado por *representante* y por *mes*.
- **Funcionalidad:** Permite identificar la tendencia mensual de clientes activos por cada representante, comparar comportamiento entre representantes y detectar meses con alta o baja actividad.

### Cálculo o lógica de la medida
- **Qué expresa:** Clientes activos en el año actual por mes.
- **Lógica:** Conteo de clientes marcados como activos filtrado al año en curso y agrupado por mes y representante.

---

## Visual: Crecimiento en número de clientes por representante
- **Tipo:** KPI / gráfico de variación.
- **Qué muestra:** Variación porcentual o absoluta del número de clientes de cada representante respecto al periodo anterior (habitualmente año anterior o periodo comparable).
- **Funcionalidad:** Permite evaluar qué representantes ganan o pierden clientes y priorizar acciones comerciales en función del crecimiento.

### Cálculo o lógica de la medida
- **Qué expresa:** Incremento o decrecimiento del número de clientes por representante entre periodos comparables.
- **Lógica:** (Clientes en periodo actual − Clientes en periodo anterior) / Clientes en periodo anterior; presentado como porcentaje y/o valor absoluto.

---

## Visual: Selector de planta
- **Tipo:** Selector (slicer).
- **Qué muestra:** Lista de plantas productivas o centros (filtro por planta).
- **Funcionalidad:** Filtra el resto de visualizaciones del informe por la planta seleccionada, útil para segmentar ventas y actividad por centro.

---

## Visual: Evolución mensual de unidades vendidas (año actual) por representante
- **Tipo:** Gráfico de columnas o de líneas.
- **Qué muestra:** Cantidad de unidades vendidas durante el año en curso, por mes y por representante.
- **Funcionalidad:** Analiza la estacionalidad y la contribución mensual de cada representante al volumen de ventas.

### Cálculo o lógica de la medida
- **Qué expresa:** Unidades vendidas en el año actual por mes y representante.
- **Lógica:** Suma de cantidades vendidas filtrada al año actual, agrupada por mes y representante.

---

## Visual: Crecimiento en número de pedidos por representante
- **Tipo:** KPI / gráfico de variación.
- **Qué muestra:** Cambio en el número de pedidos gestionados por cada representante respecto a un periodo anterior.
- **Funcionalidad:** Detecta representantes con incremento o descenso en la actividad de pedidos para priorizar seguimiento operativo o comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Evolución del número de pedidos por representante entre periodos.
- **Lógica:** (Pedidos en periodo actual − Pedidos en periodo anterior) / Pedidos en periodo anterior, presentado en % y/o valor absoluto.

---

## Visual: Media de clientes por representante (periodo seleccionado)
- **Tipo:** KPI / tarjeta o indicador.
- **Qué muestra:** Número medio de clientes asociados por representante en el periodo seleccionado.
- **Funcionalidad:** Indicador de cobertura de cartera por representante; útil para detectar desequilibrios en asignación de clientes.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de clientes por representante en el contexto del filtro aplicado.
- **Lógica:** Total de clientes activos en el periodo / número de representantes considerados.

---

## Visual: Pedidos facturados por representante (rank)
- **Tipo:** Tabla o gráfico de barras.
- **Qué muestra:** Número de pedidos facturados desglosado por representante, con posibilidad de ordenar y filtrar.
- **Funcionalidad:** Ranking operativo que permite identificar representantes con mayor actividad de facturación y detectar outliers o necesidades de soporte.

---

## Visual: Cantidad media por representante
- **Tipo:** KPI / gráfico de barras.
- **Qué muestra:** Media de unidades por representante (por pedido o por cliente según contexto del dato).
- **Funcionalidad:** Evalúa eficiencia en volumen medio gestionado por cada representante y compara desempeño entre ellos.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de unidades gestionadas por representante.
- **Lógica:** Suma de unidades vendidas a un representante / número de pedidos o clientes que le corresponden (según definición de la métrica).

---

## Visual: Facturación total
- **Tipo:** KPI / tarjeta.
- **Qué muestra:** Importe total facturado en el periodo o contexto seleccionado.
- **Funcionalidad:** Indicador principal de rendimiento comercial; sirve como referencia para comparar con objetivos y con periodos anteriores.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe facturado acumulado en el contexto de selección temporal y filtros.
- **Lógica:** Suma de importe neto de facturas aplicando filtros de fecha y dimensiones seleccionadas (representante, planta, empresa, etc.).

---

## Visual: Cantidad (año actual) por representante (ranking)
- **Tipo:** Gráfico de barras.
- **Qué muestra:** Volumen de unidades vendidas durante el año en curso por representante.
- **Funcionalidad:** Ranking anual por representantes que facilita la comparación rápida del aporte en unidades a lo largo del año.

---

## Visual: Media de cantidad por representante (año anterior) — KPI
- **Tipo:** KPI.
- **Qué muestra:** Media de unidades por representante en el año anterior (valor de referencia).
- **Funcionalidad:** Valor de comparación para medir desviaciones respecto al año actual.

### Cálculo o lógica de la medida
- **Qué expresa:** Media histórica de unidades por representante en el año anterior.
- **Lógica:** Suma de unidades del año anterior / número de representantes en ese año.

---

## Visual: Media de facturación por representante (año anterior) — KPI
- **Tipo:** KPI.
- **Qué muestra:** Facturación media por representante correspondiente al año anterior.
- **Funcionalidad:** Referencia para comparar la facturación media actual y evaluar evolución de cartera y eficiencia.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de facturación por representante en el año anterior.
- **Lógica:** Suma de facturación del año anterior / número de representantes activos en ese periodo.

---

## Visual: Selector de provincia
- **Tipo:** Selector (slicer).
- **Qué muestra:** Lista de provincias para filtrar los datos geográficamente.
- **Funcionalidad:** Segmenta visualizaciones por provincia para análisis territorial de ventas y clientes.

---

## Visual: Selector de mes (selector temporal)
- **Tipo:** Selector (slicer) / eje de tiempo.
- **Qué muestra:** Meses del año para filtrar las visualizaciones por mes específico.
- **Funcionalidad:** Permite analizar periodos mensuales concretos o comparar meses entre años.

---

## Visual: Facturación año actual por representante
- **Tipo:** Gráfico de barras / tabla.
- **Qué muestra:** Suma de facturación en el año en curso por representante.
- **Funcionalidad:** Evaluación del rendimiento económico anual de cada representante y priorización de seguimiento comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Facturación acumulada en el año actual para cada representante.
- **Lógica:** Suma de importe facturado filtrado al año actual, agrupada por representante.

---

## Visual: Selector de empresa
- **Tipo:** Selector (slicer).
- **Qué muestra:** Lista de empresas (entidades comerciales) para filtrar los datos.
- **Funcionalidad:** Permite alternar el análisis por empresa filial o cliente corporativo.

---

## Visual: Distribución por tipo de factura
- **Tipo:** Gráfico de pastel o barras.
- **Qué muestra:** Porcentaje o importe de facturación desglosado por tipo de factura (por ejemplo: contado, crédito, rectificativa).
- **Funcionalidad:** Identifica la composición de la facturación por tipo documental y el peso relativo de cada tipo en el negocio.

---

## Visual: Evolución mensual de facturación por representante
- **Tipo:** Gráfico de líneas apiladas o múltiples series.
- **Qué muestra:** Facturación mensual distribuida por representante a lo largo del periodo seleccionado.
- **Funcionalidad:** Permite ver estacionalidad y comparar la contribución mensual de cada representante a la facturación total.

---

## Visual: Crecimiento de facturación por representante
- **Tipo:** KPI / gráfico de variación.
- **Qué muestra:** Variación porcentual o absoluta de la facturación de cada representante respecto a un periodo anterior.
- **Funcionalidad:** Mide la evolución comercial de cada representante y ayuda a identificar mejoras o retrocesos en ventas.

### Cálculo o lógica de la medida
- **Qué expresa:** Incremento o decrecimiento de facturación por representante entre periodos comparables.
- **Lógica:** (Facturación periodo actual − Facturación periodo anterior) / Facturación periodo anterior, presentado en porcentaje y/o valor absoluto.

---

## Visual: Media de clientes por representante en periodo pasado
- **Tipo:** KPI / tarjeta.
- **Qué muestra:** Promedio de clientes por representante en el periodo histórico inmediato anterior (por ejemplo, año pasado).
- **Funcionalidad:** Referencia histórica para comparar gestión de cartera entre periodos.

### Cálculo o lógica de la medida
- **Qué expresa:** Media histórica de clientes por representante en el periodo pasado.
- **Lógica:** Total de clientes activos en el periodo pasado / número de representantes en ese periodo.

---

## Visual: Media de pedidos por representante
- **Tipo:** KPI / gráfico.
- **Qué muestra:** Promedio de pedidos gestionados por cada representante en el periodo seleccionado.
- **Funcionalidad:** Indicador operativo para evaluar la carga media de pedidos por representante y dimensionar recursos.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de pedidos por representante.
- **Lógica:** Total de pedidos en el periodo / número de representantes (o por representante si se muestra detalle).

---

## Visual: Selector / tabla de clientes
- **Tipo:** Tabla / selector.
- **Qué muestra:** Listado de clientes con posibilidad de selección para filtrar el resto del informe.
- **Funcionalidad:** Facilita segmentar el análisis a clientes concretos y explorar ventas o pedidos por cliente.

---

## Visual: Evolución mensual de pedidos facturados por representante
- **Tipo:** Gráfico de líneas.
- **Qué muestra:** Número de pedidos facturados por mes y por representante.
- **Funcionalidad:** Permite analizar tendencias de actividad por representante y detectar picos o caídas en gestión de pedidos.

---

## Visual: Selector de representante
- **Tipo:** Selector (slicer).
- **Qué muestra:** Lista de representantes comerciales para filtrar el informe por persona.
- **Funcionalidad:** Permite enfocar el análisis en un representante concreto o comparar varios seleccionados.

---

## Visual: Media de pedidos por representante (año pasado)
- **Tipo:** KPI.
- **Qué muestra:** Promedio de pedidos por representante correspondiente al año pasado.
- **Funcionalidad:** Punto de referencia para comparar la actividad actual frente al año anterior.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de pedidos por representante en el año pasado.
- **Lógica:** Total de pedidos del año pasado / número de representantes activos en ese año.

---

## Visual: Media de facturación por representante
- **Tipo:** KPI / gráfico.
- **Qué muestra:** Facturación media atribuida a cada representante en el periodo seleccionado.
- **Funcionalidad:** Indicador de productividad económica por representante, útil para establecer comparativas y objetivos.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de facturación por representante.
- **Lógica:** Facturación total en el periodo / número de representantes considerados.

---

## Visual: Crecimiento de clientes por representante
- **Tipo:** KPI / gráfico de variación.
- **Qué muestra:** Variación en el número de clientes por representante entre periodos (por ejemplo, YoY).
- **Funcionalidad:** Valor para entender expansión o contracción de cartera por representante y priorizar acciones comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Cambio porcentual/absoluto en clientes por representante entre periodos.
- **Lógica:** (Clientes periodo actual − Clientes periodo anterior) / Clientes periodo anterior.

---

## Visual: Selector de año
- **Tipo:** Selector (slicer).
- **Qué muestra:** Años disponibles en el modelo para filtrar análisis temporal.
- **Funcionalidad:** Cambia el contexto temporal de todas las visualizaciones al año seleccionado.

---

## Visual: Clientes activos por representante (instantáneo)
- **Tipo:** Tabla o tarjeta por representante.
- **Qué muestra:** Número de clientes activos por representante en el contexto de filtros aplicados.
- **Funcionalidad:** Permite ver la distribución actual de clientes activos entre representantes y detectar cargas desiguales.

---

## Visual: YTD (Año hasta la fecha)
- **Tipo:** Selector / indicador temporal (YTD).
- **Qué muestra:** Marco temporal de acumulado "Year To Date" aplicado a las medidas (acumulado desde inicio de año hasta la fecha seleccionada).
- **Funcionalidad:** Activa o indica que las medidas presentadas están calculadas como acumulado YTD, útil para comparar rendimiento acumulado frente a periodos completos.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado desde el inicio del año hasta la fecha de corte.
- **Lógica:** Suma acumulada de la métrica (facturación, pedidos, unidades, etc.) desde 1 de enero hasta la fecha seleccionada dentro del mismo año.

---