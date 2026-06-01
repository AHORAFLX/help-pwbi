## Página: V.PEDIDOS

## Visual: Número de pedidos retrasados (año pasado)
- **Tipo:** KPI
- **Qué muestra:** Cuenta de pedidos que resultaron con retraso durante el *año anterior*.
- **Funcionalidad:** Permite comparar la situación de retrasos del año pasado frente al periodo actual; sirve como indicador rápido de evolución anual de cumplimiento de plazos.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de pedidos cuyo retraso supera el umbral definido (retraso > 0) dentro del rango temporal correspondiente al año pasado.
- **Lógica:** 
  1. Filtrar pedidos por fechas dentro del año anterior.
  2. Contar los pedidos que tienen días de retraso positivos.
  3. Devolver el total como valor único KPI.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de meses por nombre para filtrar el resto de visualizaciones por mes.
- **Funcionalidad:** Permite al usuario seleccionar uno o varios meses para acotar el análisis temporal; afecta a todas las métricas y gráficos dependientes del calendario.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles en el modelo para filtrar el informe.
- **Funcionalidad:** Cambia el contexto temporal global del informe; combinable con el selector de mes y el indicador YTD para análisis por ejercicio.

---

## Visual: Número de pedidos retrasados (periodo seleccionado)
- **Tipo:** KPI
- **Qué muestra:** Cuenta de pedidos retrasados en el periodo actualmente seleccionado por filtros.
- **Funcionalidad:** Indicador principal de desempeño operativo sobre entregas; se actualiza según filtros de cliente, provincia, planta, representante, mes y año.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de pedidos con retraso positivo dentro del contexto de filtro activo.
- **Lógica:** 
  1. Aplicar el contexto de filtros del informe.
  2. Evaluar para cada pedido si los días de retraso > 0.
  3. Contar pedidos que cumplan la condición.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de provincias para filtrar pedidos por ubicación geográfica del cliente o de la entrega.
- **Funcionalidad:** Permite segmentar análisis por territorios; útil para detectar zonas con más incidencias de retraso o bajo desempeño.

---

## Visual: Tabla detallada de pedidos y líneas
- **Tipo:** tabla / matriz
- **Qué muestra:** Listado de pedidos y líneas asociadas con detalle de fecha de pedido, cliente, planta, importe por línea, descripción del pedido, representante y días de retraso.
- **Funcionalidad:** Herramienta de inspección detallada para identificar pedidos concretos con problemas, verificar importes y responsables; admite ordenación y filtrado por columnas. (Este visual tiene 2 filtros aplicados en el contexto mostrado.)

### Cálculo o lógica de la medida
- **Qué expresa:** Agregados por pedido y línea para facilitar el análisis transaccional.
- **Lógica:** 
  1. Mostrar identificador y serie del pedido, fecha y campos descriptivos.
  2. Sumar importe por línea cuando procede para mostrar valor económico.
  3. Añadir columna con días de retraso por línea para detección de incidencias.
  4. Mantener interactividad con filtros y selecciones de la página.

---

## Visual: Pedidos totales (último periodo)
- **Tipo:** KPI
- **Qué muestra:** Total de pedidos del último periodo de análisis (por ejemplo, último mes o último año dependiendo del filtro).
- **Funcionalidad:** Refleja volumen reciente de actividad comercial; se utiliza como referencia temporal frente a periodos anteriores.

---

## Visual: Importe facturado (periodo seleccionado)
- **Tipo:** KPI
- **Qué muestra:** Importe total facturado en el periodo seleccionado.
- **Funcionalidad:** Indicador económico clave para seguimiento de facturación asociada a pedidos; permite comparar facturación con volumen de pedidos y detectar desviaciones.

---

## Visual: Media días de preparación por pedido
- **Tipo:** KPI
- **Qué muestra:** Promedio de días empleados en la preparación de un pedido completo.
- **Funcionalidad:** Mide la eficiencia del proceso de preparación; útil para identificar retrasos internos y mejoras operativas.

### Cálculo o lógica de la medida
- **Qué expresa:** Media aritmética de los días desde inicio de preparación hasta salida para los pedidos dentro del contexto.
- **Lógica:** 
  1. Sumar los días de preparación por pedido.
  2. Dividir entre el número de pedidos considerados.
  3. Exponer el resultado como valor promedio.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas o unidades de negocio disponibles en el modelo.
- **Funcionalidad:** Permite filtrar el informe por empresa para comparar rendimiento entre distintas unidades jurídicas o filiales.

---

## Visual: Selector de tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de factura (por ejemplo, factura normal, proforma, rectificativa) asociados a los pedidos.
- **Funcionalidad:** Segmenta análisis por tipología de documento comercial; útil para aislar facturación regular frente a ajustes o correcciones.

---

## Visual: Selector de cliente (slicer general)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar todas las visualizaciones por cuenta.
- **Funcionalidad:** Permite focalizar análisis en uno o varios clientes concretos; interactúa con las visualizaciones de pedidos y retrasos por cliente.

---

## Visual: Pedidos totales (periodo pasado)
- **Tipo:** KPI
- **Qué muestra:** Total de pedidos en el periodo comparable anterior (por ejemplo, año anterior o mes anterior).
- **Funcionalidad:** Proporciona benchmark temporal para medir crecimiento o caída del volumen de pedidos respecto al periodo pasado.

---

## Visual: Indicador YTD (Year-to-Date)
- **Tipo:** selector / indicador
- **Qué muestra:** Contexto acumulado del año hasta la fecha (métrica booleana o selector que activa acumulados YTD).
- **Funcionalidad:** Permite alternar la visualización de valores acumulados desde inicio de año hasta la fecha seleccionada, útil para ver desempeño acumulado frente a objetivos o periodos equivalentes.

---

## Visual: Retrasos por cliente
- **Tipo:** gráfico (barra)
- **Qué muestra:** Conteo de pedidos retrasados desglosado por cliente.
- **Funcionalidad:** Facilita la identificación de clientes con mayor incidencia de retrasos; permite ordenar y filtrar para priorizar acciones comerciales o logísticas.

---

## Visual: Número de pedidos por cliente
- **Tipo:** gráfico (barra / columna)
- **Qué muestra:** Número total de pedidos agrupado por cliente en el contexto de filtro activo.
- **Funcionalidad:** Muestra concentración de demanda por cliente; combinado con el gráfico de retrasos permite evaluar tasa de incidencias relativa.

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales responsables de los pedidos.
- **Funcionalidad:** Filtra el informe por responsable de ventas para analizar desempeño por fuerza comercial.

---

## Visual: Media días de preparación por línea
- **Tipo:** KPI
- **Qué muestra:** Promedio de días de preparación medido a nivel de línea de pedido.
- **Funcionalidad:** Ofrece una visión granular de la eficiencia operativa por línea (vs. por pedido completo), útil para analizar productos o procesos que generan demoras.

### Cálculo o lógica de la medida
- **Qué expresa:** Media de los días de preparación registrados por cada línea de pedido dentro del contexto.
- **Lógica:** 
  1. Agregar los días de preparación por línea.
  2. Dividir entre el número total de líneas consideradas.
  3. Presentar el resultado como promedio.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de plantas de producción o centros logísticos implicados en la preparación y salida de pedidos.
- **Funcionalidad:** Filtra el informe por planta para analizar desempeño operativo y detectar centros con mayor número de retrasos o tiempos de preparación elevados.