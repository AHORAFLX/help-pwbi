# Página: V.PEDIDOS

## Visual: Pedidos retrasados — año anterior
- **Tipo:** KPI
- **Qué muestra:** Número total de pedidos con retraso registrados en el año anterior.
- **Funcionalidad:** Permite comparar el volumen de pedidos retrasados del año anterior como referencia estática para análisis temporal y tendencias. Actúa como KPI de control para evaluar la evolución de la puntualidad de entregas respecto al pasado.

### Cálculo o lógica de la medida
- **Qué expresa:** Cuenta de pedidos cuyo retraso es mayor que cero dentro del periodo correspondiente al año anterior.
- **Lógica:** 
  1. Filtrar pedidos por fecha para incluir sólo el año anterior.
  2. Contar pedidos que cumplan la condición de retraso (días de retraso > 0).

---

## Visual: Selector de mes
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de nombres de mes para filtrar el resto de visualizaciones por mes.
- **Funcionalidad:** Permite al usuario seleccionar uno o varios meses para segmentar el informe por periodo mensual. Actúa como filtro global cuando está conectado al resto de elementos del informe.

---

## Visual: Selector de año
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de años disponibles en el calendario de análisis.
- **Funcionalidad:** Filtra todas las métricas temporales del informe por año seleccionado. Es la principal herramienta para cambiar el contexto temporal del panel (comparaciones anuales y análisis por ejercicio).

---

## Visual: Pedidos retrasados (actual)
- **Tipo:** KPI / contador
- **Qué muestra:** Número actual de pedidos con retraso en el periodo activo (según filtros).
- **Funcionalidad:** Indicador principal de puntualidad en el periodo seleccionado. Sirve para monitorizar la operativa actual y detectar incrementos o reducciones de pedidos con retraso.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de pedidos con retraso en el contexto filtrado.
- **Lógica:** 
  1. Aplicar filtros temporales y de dimensión (cliente, planta, etc.).
  2. Contar pedidos cuya métrica de retraso sea superior a cero.

---

## Visual: Selector de provincia
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de provincias asociadas a pedidos/clientes.
- **Funcionalidad:** Segmenta el informe por provincia para analizar comportamientos geográficos, incidencias de retraso y distribución de pedidos.

---

## Visual: Detalle de pedidos y líneas (listado)
- **Tipo:** Tabla / gráfico tabular
- **Qué muestra:** Listado detallado de pedidos y líneas con columnas como identificador de pedido, serie, fecha de pedido, cliente, planta, importe de línea, descripción del pedido, representante y días de retraso.
- **Funcionalidad:** Permite inspeccionar cada pedido/ línea individualmente para investigar causas de retraso, validar importes y revisar detalles operativos. Soporta ordenación, búsqueda y filtros cruzados con otros elementos del informe.

---

## Visual: Pedidos totales — último periodo
- **Tipo:** KPI
- **Qué muestra:** Total de pedidos en el último periodo evaluado (por ejemplo, mes o trimestre final según contexto del selector).
- **Funcionalidad:** Mide el volumen de actividad reciente y sirve como referencia para comparar con periodos pasados o metas operativas.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de pedidos en el periodo más reciente disponible.
- **Lógica:** 
  1. Determinar el último periodo en base al calendario (último mes/trimestre con datos).
  2. Contar los pedidos registrados en ese periodo.

---

## Visual: Facturación (Facturada)
- **Tipo:** KPI / métrica monetaria
- **Qué muestra:** Importe facturado en el periodo seleccionado.
- **Funcionalidad:** Indicador económico clave que permite correlacionar retrasos y preparación con impacto en facturación. Facilita el seguimiento de ventas netas en el contexto temporal y por filtros aplicados.

---

## Visual: Media días de preparación de pedidos
- **Tipo:** KPI / métrica de tiempo
- **Qué muestra:** Media de días que tarda la preparación de pedidos en el periodo seleccionado.
- **Funcionalidad:** Permite evaluar la eficiencia del proceso de preparación y su posible relación con retrasos en entrega. Es útil para identificar cuellos de botella operativos.

### Cálculo o lógica de la medida
- **Qué expresa:** Tiempo medio (en días) entre inicio de preparación y disponibilidad del pedido para envío.
- **Lógica:** 
  1. Sumar los días de preparación de todos los pedidos/lineas en el contexto.
  2. Dividir por el número de pedidos/lineas considerados.

---

## Visual: Selector de empresa
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de empresas (entidades legales) asociadas a los pedidos.
- **Funcionalidad:** Filtra el informe por empresa para segmentar análisis por entidad y comparar desempeño operativo y comercial entre compañías del grupo.

---

## Visual: Selector de tipo de factura
- **Tipo:** Selector (slicer)
- **Qué muestra:** Tipos de factura (por ejemplo: factura completa, proforma, rectificativa).
- **Funcionalidad:** Permite incluir/excluir tipos de documento en el análisis de facturación y pedidos, útil para filtrar operaciones no facturadas o especiales.

---

## Visual: Selector de cliente (a nivel de filtro)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de clientes disponibles para filtrar el resto del informe.
- **Funcionalidad:** Segmenta métricas por cliente. Se utiliza para analizar comportamiento por cliente, incidencias de retraso y volumen de pedidos.

---

## Visual: Pedidos totales — periodo anterior
- **Tipo:** KPI
- **Qué muestra:** Total de pedidos registrados en el periodo equivalente anterior (por ejemplo, mismo mes del año pasado).
- **Funcionalidad:** Referencia de comparación temporal que permite valorar crecimiento o decrecimiento del número de pedidos respecto al periodo pasado.

---

## Visual: Selector YTD (año hasta la fecha)
- **Tipo:** Selector / interruptor temporal
- **Qué muestra:** Opción para activar/desactivar el cálculo "Year To Date" (acumulado año hasta la fecha).
- **Funcionalidad:** Al activar YTD, las métricas temporales se calculan acumuladas desde inicio de año hasta la fecha seleccionada; al desactivarlo, se muestran periodos discretos. Es clave para análisis acumulados frente a comparaciones por periodo.

---

## Visual: Retrasos por cliente (conteo)
- **Tipo:** Gráfico / barra por cliente
- **Qué muestra:** Número de pedidos retrasados agrupados por cliente.
- **Funcionalidad:** Identifica clientes con mayor incidencia de retrasos. Sirve para priorizar acciones comerciales/operativas y para análisis de riesgo de servicio por cliente.

---

## Visual: Número de pedidos por cliente
- **Tipo:** Gráfico / barra o tabla
- **Qué muestra:** Volumen total de pedidos por cliente en el contexto seleccionado.
- **Funcionalidad:** Permite comparar actividad comercial entre clientes, detectar clientes clave y relacionar volumen con tasas de retraso o facturación.

---

## Visual: Selector de representante
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de representantes comerciales responsables de pedidos.
- **Funcionalidad:** Filtra el informe por representante para analizar su cartera, volumen de pedidos y niveles de retraso por delegación comercial.

---

## Visual: Media días de preparación por línea
- **Tipo:** KPI / métrica de tiempo
- **Qué muestra:** Tiempo promedio de preparación medido por líneas de pedido (promedio de días por línea).
- **Funcionalidad:** Más granular que la media por pedido; permite identificar si determinadas líneas o productos añaden complejidad y retrasos en la preparación.

### Cálculo o lógica de la medida
- **Qué expresa:** Tiempo medio de preparación calculado a nivel de línea de pedido.
- **Lógica:** 
  1. Tomar el número de días de preparación por línea.
  2. Calcular la media simple de esos valores en el contexto aplicado.

---

## Visual: Selector de planta
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de plantas o centros logísticos desde donde se preparan/envían pedidos.
- **Funcionalidad:** Filtra el informe por planta para evaluar rendimiento operativo y comparar indicadores (retrasos, media preparación, facturación) entre centros.

---