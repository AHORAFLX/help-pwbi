## Visual: Pedidos retrasados (año pasado)

- **Tipo:** indicador / KPI
- **Qué muestra:** Número total de pedidos que tuvieron retraso durante el año anterior.
- **Funcionalidad:** Permite comparar el volumen de pedidos con retraso del año pasado frente al periodo actual o a otros filtros temporales. Sirve como referencia histórica para medir evolución de la puntualidad en entregas.

### Cálculo o lógica de la medida
- **Qué expresa:** Cuenta de pedidos con retraso en el periodo correspondiente al año anterior.
- **Lógica:**  
  1. Filtrar pedidos cuyo indicador de días de retraso sea mayor que cero.  
  2. Restringir a las fechas del año anterior según la dimensión calendario.  
  3. Sumar el número de pedidos únicos que cumplen ambas condiciones.

---

## Visual: Selector de mes

- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de nombres de meses para filtrar el informe por mes.
- **Funcionalidad:** Permite al usuario limitar el análisis a uno o varios meses concretos; impacta a todas las visualizaciones temporales y métricas del informe.

---

## Visual: Selector de año

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles en el modelo de calendario.
- **Funcionalidad:** Filtra todo el informe por año seleccionado, esencial para comparar periodos y activar cálculos como año a año o YTD.

---

## Visual: Pedidos retrasados (periodo actual)

- **Tipo:** indicador / KPI
- **Qué muestra:** Número de pedidos con retraso en el periodo seleccionado (actual).
- **Funcionalidad:** Mide la situación vigente de retrasos; se usa para monitorizar operaciones y detectar picos de incidencia al combinarse con filtros de cliente, provincia o representante.

### Cálculo o lógica de la medida
- **Qué expresa:** Recuento de pedidos con retraso en el contexto temporal activo.
- **Lógica:**  
  1. Identificar pedidos con días de retraso > 0.  
  2. Aplicar filtros de periodo (mes/año/YTD) y otros slicers activos.  
  3. Contar pedidos únicos que cumplan.

---

## Visual: Selector de provincia

- **Tipo:** selector (slicer) / filtro geográfico
- **Qué muestra:** Listado de provincias para segmentar los datos por ubicación.
- **Funcionalidad:** Permite analizar pedidos, retrasos y facturación por provincia; útil para identificar zonas con más incidencias o mayor volumen.

---

## Visual: Tabla de pedidos (detalle)

- **Tipo:** tabla / detalle
- **Qué muestra:** Listado de pedidos con columnas clave: identificador de pedido y serie, fecha de pedido, cliente, planta, importe por línea, descripción del pedido, representante y días de retraso.
- **Funcionalidad:** Proporciona el detalle operativo necesario para investigar casos individuales (pedidos con retraso, importe elevado, proveedores o representantes implicados). Sirve como punto de partida para auditorías o seguimiento operativo.

### Cálculo o lógica de columnas relevantes
- **Importe por línea:**  
  - **Qué expresa:** Valor monetario de la línea del pedido.  
  - **Lógica:** Suma de importes calculados por línea aplicando descuentos y ajustes si existen.
- **Días de retraso (columna):**  
  - **Qué expresa:** Diferencia en días entre la fecha prevista y la fecha efectiva (o hoy si no entregado).  
  - **Lógica:** Fecha de entrega real menos fecha prevista; si es negativa o cero, se considera sin retraso.
- **Identificador y serie:**  
  - **Qué expresa:** Referencia única del pedido para trazabilidad.  
  - **Lógica:** Se muestran como texto/clave para enlace a sistemas operativos externos.

---

## Visual: Pedidos totales (último periodo)

- **Tipo:** indicador / KPI
- **Qué muestra:** Número total de pedidos en el último periodo disponible (por ejemplo, mes o periodo seleccionado como “último”).
- **Funcionalidad:** Indicador de actividad reciente; se usa para detectar variaciones de volumen y comparar con periodos previos.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de pedidos en el periodo más reciente definido por la configuración temporal del informe.
- **Lógica:**  
  1. Identificar el periodo más reciente según dimensión calendario (último mes, última fecha con datos).  
  2. Contar pedidos únicos en ese periodo.

---

## Visual: Facturación

- **Tipo:** indicador / KPI (monto)
- **Qué muestra:** Importe facturado en el periodo seleccionado.
- **Funcionalidad:** Mide el volumen de negocio facturado; se utiliza para seguimiento comercial y financiero y para cruzar con número de pedidos y retrasos.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe neto facturado en el periodo seleccionado.
- **Lógica:**  
  1. Agregar las líneas/entradas facturadas dentro del periodo.  
  2. Aplicar filtrado por estado de factura si procede (solo facturadas).  
  3. Presentar resultado como total monetario.

---

## Visual: Media días preparación (pedidos)

- **Tipo:** indicador / KPI
- **Qué muestra:** Tiempo medio en días necesario para preparar un pedido completo.
- **Funcionalidad:** KPI operativo para evaluar eficiencia del proceso de preparación; permite detectar empeoramientos operativos y comparar por planta o representante.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio del número de días entre fecha de pedido y fecha de preparación final por pedido.
- **Lógica:**  
  1. Calcular días de preparación por pedido: fecha de preparación final menos fecha de pedido.  
  2. Excluir pedidos sin fecha de preparación registrada.  
  3. Calcular la media aritmética de esos valores.

---

## Visual: Selector de empresa

- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empresas (entidades legales o unidades) disponibles en el modelo.
- **Funcionalidad:** Filtra el informe por unidad legal o empresa, útil para informes por grupo o para usuarios con responsabilidad sobre distintas entidades.

---

## Visual: Tipo de factura

- **Tipo:** selector (slicer) / gráfico categórico
- **Qué muestra:** Distribución o selección por tipo de factura (por ejemplo, rectificativa, proforma, ordinaria).
- **Funcionalidad:** Permite segmentar la facturación y pedidos por tipo de documento, útil para análisis contable y operacional.

---

## Visual: Selector de cliente (global)

- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de clientes para filtrar el informe.
- **Funcionalidad:** Filtra todas las métricas por cliente seleccionado; punto de entrada para análisis por cuenta y para identificar clientes con más retrasos o facturación.

---

## Visual: Pedidos totales (periodo pasado)

- **Tipo:** indicador / KPI
- **Qué muestra:** Conteo de pedidos correspondientes al periodo comparativo anterior (por ejemplo, mes o año pasado).
- **Funcionalidad:** Facilita la comparación temporal con el periodo actual para análisis de crecimiento o decrecimiento en actividad.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de pedidos en el periodo anterior al seleccionado para comparación.
- **Lógica:**  
  1. Determinar periodo análogo previo (mes/año anterior según contexto).  
  2. Contar pedidos únicos en ese periodo.

---

## Visual: Indicador YTD (Año a la fecha)

- **Tipo:** selector / indicador temporal
- **Qué muestra:** Estado o activación del cálculo Year-to-Date para las métricas (ej. facturación YTD).
- **Funcionalidad:** Permite activar o mostrar valores acumulados desde el inicio del año hasta la fecha seleccionada; afecta a métricas acumuladas como facturación o número de pedidos.

---

## Visual: Clientes vs pedidos con retraso

- **Tipo:** gráfico (barras o columnas)
- **Qué muestra:** Relación entre clientes y número de pedidos con retraso por cliente.
- **Funcionalidad:** Identifica clientes que concentran más retrasos, facilitando acciones comerciales u operativas dirigidas a cuentas concretas.

### Cálculo o lógica de la medida
- **Qué expresa:** Para cada cliente, cuenta de pedidos con retraso.
- **Lógica:**  
  1. Agrupar pedidos por cliente.  
  2. Filtrar pedidos con días de retraso > 0.  
  3. Contar pedidos por cliente y ordenar para destacar los mayores.

---

## Visual: Clientes vs número de pedidos

- **Tipo:** gráfico (barras / tabla)
- **Qué muestra:** Número total de pedidos por cliente en el periodo seleccionado.
- **Funcionalidad:** Permite dimensionar la actividad por cliente, detectar clientes con alto volumen y cruzar con indicadores de retraso o facturación.

---

## Visual: Selector de representante

- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de representantes comerciales.
- **Funcionalidad:** Filtra análisis por responsable comercial para evaluar desempeño por representante (volumen de pedidos, retrasos, facturación).

---

## Visual: Media días preparación (líneas)

- **Tipo:** indicador / KPI
- **Qué muestra:** Tiempo medio en días de preparación calculado a nivel de línea de pedido.
- **Funcionalidad:** Ofrece un nivel de granularidad más fino que la media por pedido; útil para identificar productos o líneas que ralentizan el proceso de preparación.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de días de preparación tomando cada línea de pedido como unidad.
- **Lógica:**  
  1. Para cada línea, calcular días entre fecha de pedido y fecha de preparación de esa línea.  
  2. Excluir líneas sin fecha de preparación.  
  3. Calcular la media de todos los valores resultantes.

---

## Visual: Selector de planta

- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de plantas o centros logísticos.
- **Funcionalidad:** Filtra datos por centro de producción/almacenaje; permite comparar eficiencia, retrasos y volúmenes entre plantas.