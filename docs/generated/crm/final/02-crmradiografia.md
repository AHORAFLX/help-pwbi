Visión general y diagnóstico del funnel comercial: esta página ofrece una radiografía de las oportunidades, ofertas y clientes, permitiendo analizar volúmenes, importes probables y distribución por tiempo, tipo de oportunidad, cliente, empresa y provincia. Todos los elementos sirven para filtrar o contextualizar el análisis principal de oportunidades y ofertas.

---

## Visual: Selector de tipo de oportunidad

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de tipos de oportunidad (por ejemplo: nuevo negocio, renovación, upsell, etc.).  
- **Funcionalidad:** Permite filtrar el resto de visualizaciones de la página por el tipo de oportunidad seleccionado, facilitando comparativas y segmentación del pipeline.

---

## Visual: Evolución del importe probable (estado 4) por año y mes

- **Tipo:** gráfico temporal (línea/columna por año/mes)
- **Qué muestra:** La evolución temporal del *importe probable* asociado a oportunidades en estado 4, desglosado por año y por mes.
- **Funcionalidad:** Permite analizar tendencias mensuales y comparar años. Soporta drill down por jerarquía de fechas (Año → Mes) para localizar picos o caídas en el importe probable de oportunidades en estado 4.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe considerado como *probable* para oportunidades que se encuentran en el estado 4.
- **Lógica:**  
  1. Filtrar oportunidades cuya fase/estado sea el correspondiente a "estado 4".  
  2. Agregar (sumar) el valor del campo “importe probable” de esas oportunidades.  
  3. Agrupar la suma por año y mes según la jerarquía de fechas para la visualización temporal.

---

## Visual: Selector de mes (Nombre del mes)

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de nombres de mes (enero, febrero, ...).
- **Funcionalidad:** Permite seleccionar uno o varios meses para limitar todas las visualizaciones temporales de la página al periodo mensual elegido.

---

## Visual: KPI — Total clientes

- **Tipo:** KPI
- **Qué muestra:** Número total de clientes presentes en el modelo de datos.
- **Funcionalidad:** Indicador de volumen de cartera; sirve como referencia para ratios (por ejemplo, ofertas por cliente) y para filtrar al seleccionar un cliente en otras visualizaciones.

---

## Visual: Plantas asociadas por tipo de oportunidad

- **Tipo:** gráfico (barras)
- **Qué muestra:** Conteo de plantas asociadas a oportunidades, desagregado por tipo de oportunidad.
- **Funcionalidad:** Permite identificar qué tipos de oportunidad concentran más instalaciones/planta asociadas, útil para dimensionar recursos o impacto técnico/comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de plantas vinculadas a las oportunidades, contabilizando únicamente registros con identificador de planta válido.
- **Lógica:**  
  1. Contar los registros de plantas donde el identificador de planta no sea nulo.  
  2. Agrupar ese conteo por tipo de oportunidad para la comparación.

---

## Visual: Selector/tabla de clientes

- **Tipo:** selector o tabla de selección
- **Qué muestra:** Lista de clientes (nombre de cliente).
- **Funcionalidad:** Permite seleccionar uno o varios clientes para filtrar el resto de visualizaciones. Al seleccionar un cliente se actualizan métricas de oportunidades, ofertas y plantas asociadas.

---

## Visual: Selector de año

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles en el calendario de datos.
- **Funcionalidad:** Cambia el contexto temporal de la página para mostrar datos del año seleccionado; permite comparar años seleccionando varios consecutivos o alternos.

---

## Visual: Indicador / Filtro Año a la Fecha (YTD)

- **Tipo:** selector / indicador
- **Qué muestra:** Flag o selección para activar el modo *Año a la fecha* (YTD).
- **Funcionalidad:** Al activarse, limita las visualizaciones al periodo desde inicio de año hasta la fecha actual del conjunto de datos, facilitando análisis de rendimiento acumulado en el año corriente.

---

## Visual: KPI — Importe probable (estado 4)

- **Tipo:** KPI
- **Qué muestra:** Valor agregado del *importe probable* para oportunidades en estado 4 (total).
- **Funcionalidad:** Muestra el tamaño económico del pipeline en ese estado concreto; sirve como referencia para priorización comercial y seguimiento del objetivo.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe probable filtrado por el estado 4 de las oportunidades.
- **Lógica:**  
  1. Filtrar oportunidades en el estado identificado como 4.  
  2. Sumar el importe probable de esas oportunidades.  
  3. Presentar el resultado como un KPI agregado.

---

## Visual: Selector de empresa

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas (razón social / grupo empresarial) asociadas a los datos.
- **Funcionalidad:** Permite filtrar la página por empresa para analizar pipeline, clientes y ofertas por entidad empresarial.

---

## Visual: Clientes por provincia (detalle por cliente)

- **Tipo:** tabla o gráfico de distribución geográfica (tabla por defecto)
- **Qué muestra:** Relación entre provincia del cliente y el cliente (lista de clientes por provincia).
- **Funcionalidad:** Permite identificar la distribución geográfica de la cartera, localizar concentraciones por provincia y navegar hasta el nivel cliente para análisis detallado.

---

## Visual: Total de ofertas asociadas a oportunidades

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Conteo total de ofertas vinculadas a oportunidades (ofertas no nulas).
- **Funcionalidad:** Mide la actividad comercial en términos de propuestas emitidas; sirve como indicador de volumen operacional y para calcular conversiones oferta→pedido.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de ofertas registradas que están asociadas a oportunidades.
- **Lógica:**  
  1. Contar las filas de ofertas donde exista un identificador de oferta válido.  
  2. Mostrar el total como métrica agregada.

---

## Visual: Evolución del número de ofertas por año y mes

- **Tipo:** gráfico temporal (línea/columna por año/mes)
- **Qué muestra:** Conteo de ofertas por mes y por año según la jerarquía de fecha de la oferta.
- **Funcionalidad:** Permite analizar la estacionalidad y evolución temporal de la actividad de envío de ofertas, detectar meses con mayor intensidad y comparar periodos anuales.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma o conteo de ofertas emitidas en cada periodo temporal.
- **Lógica:**  
  1. Contar las ofertas por su identificador en el periodo correspondiente.  
  2. Agrupar el conteo por año y mes usando la jerarquía de fecha de la oferta.

---