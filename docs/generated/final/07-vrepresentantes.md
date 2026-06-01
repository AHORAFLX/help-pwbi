## Página: Representantes

Descripción: Panel orientado al análisis del rendimiento comercial por representante. Agrupa métricas de facturación, número de pedidos, clientes activos y medias históricas comparadas por año y por mes. Incluye selectores por representante, cliente, empresa, planta y provincia para segmentación.

---

## Visual: Clientes activos este año por mes y representante
- **Tipo:** gráfico (serie temporal / columnas o líneas)
- **Qué muestra:** Número de clientes activos en el año en curso, desglosado por mes y por representante.
- **Funcionalidad:** Permite analizar la evolución mensual de clientes activos por representante y comparar dinamismo entre comerciales a lo largo del año. Se utiliza como eje temporal para cruzar con otras métricas del panel.

### Cálculo o lógica de la medida
- **Qué expresa:** Clientes activos considerados dentro del periodo del año en curso.
- **Lógica:** Conteo de clientes con actividad en cada mes del año actual, agrupado por representante y mes; se filtra por el año en curso aplicado en el contexto.

---

## Visual: Crecimiento de clientes por representante
- **Tipo:** gráfico (barras / KPI de crecimiento)
- **Qué muestra:** Tasa o variación del número de clientes por representante respecto a un periodo anterior (por ejemplo año contra año).
- **Funcionalidad:** Identificar representantes con mayor incremento o disminución de cartera activa. Sirve para priorizar seguimiento comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Incremento relativo de clientes entre dos periodos comparados.
- **Lógica:** (Clientes periodo actual - Clientes periodo anterior) / Clientes periodo anterior. Se muestra normalmente como porcentaje de crecimiento y puede incluir coloración condicional (positivo/negativo).

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de plantas disponibles para filtrar el resto del informe.
- **Funcionalidad:** Filtra todas las visualizaciones del informe por la planta seleccionada, permitiendo segmentar análisis comercial por ubicación de producción o logística.

---

## Visual: Cantidad (año actual) por mes y representante
- **Tipo:** gráfico (serie temporal / columnas)
- **Qué muestra:** Volumen o cantidad (unidades o líneas) registrado en el año actual, desglosado por mes y representante.
- **Funcionalidad:** Evalúa la actividad comercial en términos de unidades/pedidos a lo largo del año por representante y facilita detectar estacionalidad o picos de actividad.

---

## Visual: Crecimiento de pedidos por representante
- **Tipo:** gráfico (barras / KPI)
- **Qué muestra:** Variación en el número de pedidos gestionados por cada representante entre dos periodos comparados.
- **Funcionalidad:** Permite medir la evolución operativa de cada representante en cuanto a pedidos gestionados, útil para incentivos y planificación.

### Cálculo o lógica de la medida
- **Qué expresa:** Cambio porcentual o absoluto en el número de pedidos.
- **Lógica:** (Pedidos periodo actual - Pedidos periodo anterior) / Pedidos periodo anterior o cálculo de diferencia absoluta según la configuración del KPI.

---

## Visual: Media de clientes por representante
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Promedio de clientes atendidos por representante en el periodo seleccionado.
- **Funcionalidad:** Indica la carga media de cartera por representante, comparativa entre representantes y referencia para asignación de recursos.

### Cálculo o lógica de la medida
- **Qué expresa:** Número medio de clientes asociados a cada representante.
- **Lógica:** Total de clientes activos / número de representantes considerados en el periodo filtrado.

---

## Visual: Nº de pedidos facturados por representante
- **Tipo:** gráfico / tabla
- **Qué muestra:** Conteo de pedidos facturados asociados a cada representante.
- **Funcionalidad:** Permite analizar productividad en términos de pedidos facturados por comercial. Admite filtrado cruzado (hay 1 filtro aplicado) para aislar periodos, clientes o representantes concretos.

---

## Visual: Media de cantidad por representante
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Promedio de unidades o volumen por representante en el periodo.
- **Funcionalidad:** Mide la cantidad media gestionada por cada representante, útil para detectar representantes que gestionan pedidos de mayor o menor tamaño.

### Cálculo o lógica de la medida
- **Qué expresa:** Media aritmética del volumen por representante.
- **Lógica:** Suma de cantidades / número de representantes o número de pedidos, dependiendo del contexto de medida configurado.

---

## Visual: Facturación agregada
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe facturado total en el periodo seleccionado.
- **Funcionalidad:** Indicador principal del rendimiento comercial; sirve como referencia global y se utiliza para comparar con objetivos o con años anteriores.

---

## Visual: Cantidad año actual por representante
- **Tipo:** tabla / gráfico (por representante)
- **Qué muestra:** Cantidad acumulada en el año actual para cada representante.
- **Funcionalidad:** Evaluación detallada por representante del volumen acumulado en el año; permite ordenar por máximo/mínimo y aplicar filtro (1 filtro presente).

---

## Visual: Media de cantidad por representante (año anterior) — KPI
- **Tipo:** KPI
- **Qué muestra:** Media de cantidad por representante correspondiente al año anterior.
- **Funcionalidad:** Referencia histórica inmediata para comparar el rendimiento actual con el año anterior.

### Cálculo o lógica de la medida
- **Qué expresa:** Media de cantidades atribuibles a cada representante en el año anterior.
- **Lógica:** Media de cantidades calculada sobre el conjunto del año anterior; contexto temporal desplazado un año.

---

## Visual: Media de facturación por representante (año anterior) — KPI
- **Tipo:** KPI
- **Qué muestra:** Media de facturación por representante en el año anterior.
- **Funcionalidad:** Permite comparar la facturación media histórica con la actual para identificar tendencias de valor por representante.

### Cálculo o lógica de la medida
- **Qué expresa:** Facturación media por representante en el año anterior.
- **Lógica:** Total facturado en el año anterior / número de representantes con actividad en ese año.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de provincias geográficas para segmentación.
- **Funcionalidad:** Filtra visualizaciones por provincia, haciendo posible análisis geográfico del rendimiento de representantes.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer / eje temporal)
- **Qué muestra:** Meses del año para aplicar como filtro temporal o como eje en gráficos.
- **Funcionalidad:** Permite enfocarse en meses específicos o comparar meses entre representantes.

---

## Visual: Facturación año actual por representante
- **Tipo:** gráfico (barras / columnas)
- **Qué muestra:** Facturación acumulada en el año actual desglosada por representante.
- **Funcionalidad:** Identifica los representantes con mayor contribución a la facturación en el año en curso. Admite filtro cruzado (1 filtro aplicado) para ajustar periodo o segmento.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o sociedades dentro del grupo para filtrar datos.
- **Funcionalidad:** Segmenta datos por empresa, permitiendo análisis independiente por entidad legal o comercial.

---

## Visual: Distribución por tipo de factura
- **Tipo:** gráfico / selector
- **Qué muestra:** Reparto de ventas según el tipo de factura (por ejemplo: contado, crédito, abono).
- **Funcionalidad:** Identifica la importancia relativa de cada tipo de factura en la facturación y permite filtrar el informe por tipo.

---

## Visual: Evolución temporal de facturación por mes y representante
- **Tipo:** gráfico (serie temporal con segregación por representante)
- **Qué muestra:** Facturación mes a mes por representante dentro del periodo seleccionado.
- **Funcionalidad:** Analizar tendencias mensuales por representante y detectar variaciones estacionales o campañas efectivas.

---

## Visual: Crecimiento por representante
- **Tipo:** gráfico (barras / KPI)
- **Qué muestra:** Variación general de la actividad (puede ser facturación, pedidos o clientes) por representante entre periodos.
- **Funcionalidad:** Identificar representantes con mejor desempeño relativo y priorizar acciones comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Crecimiento relativo de la métrica base entre dos periodos.
- **Lógica:** (Métrica periodo actual - Métrica periodo anterior) / Métrica periodo anterior, con formato en porcentaje.

---

## Visual: Media de clientes por representante (año pasado)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Promedio de clientes por representante correspondiente al año pasado.
- **Funcionalidad:** Referencia histórica para comparar cambios en la cartera de clientes por representante.

---

## Visual: Media de pedidos por representante
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número promedio de pedidos gestionados por representante en el periodo.
- **Funcionalidad:** Indicador operativo para medir la carga de trabajo media por comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de pedidos por representante.
- **Lógica:** Total de pedidos / número de representantes o clientes según el contexto del cálculo.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para aplicar como filtro.
- **Funcionalidad:** Permite aislar información por cliente y ver el impacto en indicadores por representante.

---

## Visual: Nº de pedidos facturados por mes y representante
- **Tipo:** gráfico (serie temporal / columnas apiladas)
- **Qué muestra:** Número de pedidos facturados desglosado por mes y representante.
- **Funcionalidad:** Seguimiento temporal de la actividad en pedidos facturados por representante; útil para análisis de ritmo de facturación.

---

## Visual: Lista de representantes (selector)
- **Tipo:** selector (slicer / lista)
- **Qué muestra:** Todos los representantes disponibles para selección.
- **Funcionalidad:** Permite filtrar el informe por representante(s) concretos para análisis individual o comparativo.

---

## Visual: Media de pedidos por representante (año pasado)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Promedio de pedidos por representante en el año anterior.
- **Funcionalidad:** Comparativa histórica para valorar cambios en productividad por representante.

---

## Visual: Media de facturación por representante
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Facturación media por representante en el periodo seleccionado.
- **Funcionalidad:** Indicador de valor medio aportado por representante, útil para segmentaciones y retribuciones.

### Cálculo o lógica de la medida
- **Qué expresa:** Facturación media por representante.
- **Lógica:** Total facturado / número de representantes con actividad en el contexto actual.

---

## Visual: Crecimiento de clientes por representante (variación)
- **Tipo:** gráfico (barras / KPI)
- **Qué muestra:** Cambio en el número de clientes atribuidos a cada representante entre periodos.
- **Funcionalidad:** Detectar expansión o pérdida de cartera por representante para acciones correctoras.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario de datos.
- **Funcionalidad:** Cambia el contexto temporal del informe, habilitando comparativas interanuales y análisis por ejercicio.

---

## Visual: Indicador YTD (Year-To-Date)
- **Tipo:** selector / KPI de contexto
- **Qué muestra:** Estado Year-To-Date aplicado al cálculo de métricas (acumulado desde inicio de año hasta la fecha seleccionada).
- **Funcionalidad:** Activa/desactiva o muestra valores acumulados YTD, utilizado para comparativas hasta la fecha actual del año.

---

## Visual: Clientes activos por representante
- **Tipo:** gráfico / tabla
- **Qué muestra:** Número de clientes activos asignados a cada representante en el periodo seleccionado.
- **Funcionalidad:** Permite identificar concentración de clientes por representante y segmentar acciones comerciales; dispone de 1 filtro aplicado para acotar el análisis.