### Visual: Pedidos retrasados (año pasado)
- **Tipo:** gráfico / KPI
- **Qué muestra:** Conteo de pedidos que llegaron con retraso durante el año anterior.
- **Funcionalidad:** Permite comparar el volumen de pedidos retrasados del año pasado para analizar la evolución de la puntualidad respecto al periodo actual o a otros filtros aplicados.

### Cálculo o lógica de la medida
- **Qué expresa:** Número total de pedidos marcados como retrasados en el año anterior.
- **Lógica:** 
  1. Filtra pedidos cuyo estado de retraso sea verdadero.
  2. Restringe la fecha del pedido al año anterior.
  3. Cuenta pedidos únicos.

---

### Visual: Selector de mes
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de nombres de mes para filtrar el resto del informe por mes.
- **Funcionalidad:** Permite al usuario seleccionar uno o varios meses para segmentar todas las visualizaciones temporales del informe.

---

### Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles en el calendario del modelo.
- **Funcionalidad:** Cambia el contexto temporal del informe, afectando métricas anuales, comparativas y acumulados.

---

### Visual: Pedidos retrasados (periodo actual)
- **Tipo:** gráfico / KPI
- **Qué muestra:** Conteo de pedidos que actualmente están clasificados como retrasados.
- **Funcionalidad:** Indicador de la situación actual de los retrasos para tomar acciones operativas o priorizar recursos.

### Cálculo o lógica de la medida
- **Qué expresa:** Número total de pedidos con retraso en el periodo filtrado.
- **Lógica:** 
  1. Filtra pedidos con indicador de retraso.
  2. Aplica filtros de periodo (mes, año, YTD) seleccionados por el usuario.
  3. Realiza conteo único de pedidos.

---

### Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de provincias para filtrar datos por ubicación geográfica.
- **Funcionalidad:** Segmenta métricas y listados por provincia del cliente o del envío, útil para análisis regionales.

---

### Visual: Tabla detallada de pedidos
- **Tipo:** tabla / detalle
- **Qué muestra:** Listado de pedidos con columnas principales: número de pedido, serie, fecha de pedido, cliente, planta, importe por línea, descripción del pedido, representante y días de retraso por línea.
- **Funcionalidad:** Permite inspeccionar los pedidos uno a uno para análisis root-cause; sirve para identificar pedidos con importe elevado y retraso significativo. Admite ordenación y aplicación de filtros de fecha y cliente.

---

### Visual: Pedidos totales (último periodo)
- **Tipo:** KPI / métrica
- **Qué muestra:** Total de pedidos en el último periodo definido (por ejemplo último mes o último año según configuración del informe).
- **Funcionalidad:** Indicador de actividad reciente para comparar con periodos previos y detectar tendencias.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma o conteo de pedidos del último periodo relevante.
- **Lógica:** 
  1. Determina el último periodo disponible según la dimensión temporal (último mes, último día o último año según contexto).
  2. Agrega la métrica de pedidos (conteo o suma según definición).
  3. Devuelve el total para ese periodo.

---

### Visual: Importe facturado
- **Tipo:** KPI / métrica
- **Qué muestra:** Total facturado en el periodo filtrado.
- **Funcionalidad:** Permite seguir la evolución de la facturación y compararla con objetivos o periodos anteriores.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe neto facturado en el periodo de interés.
- **Lógica:** 
  1. Filtra documentos de tipo facturable.
  2. Suma el importe de líneas o facturas aplicando posibles ajustes (descuentos, IVA según diseño del modelo).
  3. Respeta los filtros temporales y de cliente/planta/provincia.

---

### Visual: Media de días de preparación de pedidos
- **Tipo:** KPI / métrica
- **Qué muestra:** Media de días que tarda la preparación de un pedido desde su creación hasta su disponibilidad para envío.
- **Funcionalidad:** Indicador operativo para medir la eficiencia del área de preparación; ayuda a detectar aumentos en tiempos y a priorizar mejoras de proceso.

### Cálculo o lógica de la medida
- **Qué expresa:** Duración media en días del proceso de preparación por pedido.
- **Lógica:** 
  1. Para cada pedido calcula la diferencia en días entre fecha de inicio de preparación y fecha de fin/preparación.
  2. Excluye pedidos sin fechas completas si procede.
  3. Calcula la media aritmética de esas diferencias en el contexto de filtro.

---

### Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Relación de empresas o razones sociales presentes en los datos.
- **Funcionalidad:** Filtra el informe por la entidad legal/empresa para segmentar métricas entre distintas unidades de negocio.

---

### Visual: Filtro por tipo de documento (factura)
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de factura o documentos comerciales disponibles (por ejemplo facturada/no facturada, tipo de factura).
- **Funcionalidad:** Refinamiento del análisis para incluir o excluir tipos de factura concretos y ver su impacto en métricas como facturación y número de pedidos.

---

### Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes disponibles para filtrar el informe.
- **Funcionalidad:** Permite centrar el análisis en uno o varios clientes concretos, afectando tablas, KPIs y gráficos relacionados.

---

### Visual: Pedidos totales (periodo pasado)
- **Tipo:** KPI / métrica
- **Qué muestra:** Total de pedidos en el periodo comparativo (periodo pasado).
- **Funcionalidad:** Permite comparar actividad actual con la del periodo anterior para medir crecimiento o decrecimiento.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo o suma de pedidos en el periodo anterior equivalente al filtrado actual (por ejemplo mismo periodo del año anterior).
- **Lógica:** 
  1. Determina el periodo comparativo (p.ej. mismo rango temporal desplazado -1 año).
  2. Agrega la métrica de pedidos en ese periodo.
  3. Devuelve el valor para comparativas y cálculos de variación.

---

### Visual: Indicador YTD (año hasta la fecha)
- **Tipo:** selector / indicador
- **Qué muestra:** Estado o bandera que indica si se está visualizando en acumulado año a la fecha.
- **Funcionalidad:** Activa o muestra resultados acumulados desde inicio de año hasta la fecha actual en las métricas que soportan YTD.

---

### Visual: Clientes vs pedidos retrasados
- **Tipo:** gráfico (barras o matriz)
- **Qué muestra:** Relación entre clientes y número de pedidos retrasados asociados a cada cliente.
- **Funcionalidad:** Identifica clientes con mayores incidencias de retraso para priorizar atención comercial u operativa.

---

### Visual: Clientes vs número de pedidos
- **Tipo:** tabla / gráfico
- **Qué muestra:** Número total de pedidos por cliente.
- **Funcionalidad:** Clasifica clientes por volumen de pedidos, útil para análisis de cartera y para detectar concentración de negocio.

---

### Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales.
- **Funcionalidad:** Filtra métricas y listados por responsable comercial para evaluar desempeño por representante.

---

### Visual: Media de días de preparación por línea
- **Tipo:** KPI / métrica
- **Qué muestra:** Tiempo medio de preparación calculado a nivel de línea de pedido.
- **Funcionalidad:** Permite un análisis más granular que la media por pedido, detectando si determinadas líneas o productos generan mayores tiempos de preparación.

### Cálculo o lógica de la medida
- **Qué expresa:** Duración media de preparación expresada por línea de pedido.
- **Lógica:** 
  1. Para cada línea registra la diferencia en días entre inicio y fin de preparación.
  2. Calcula la media de esas diferencias por el conjunto filtrado.
  3. Puede agregarse por cliente, planta o representante según filtros.

---

### Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de plantas/logística de salida.
- **Funcionalidad:** Permite segmentar métricas operativas (tiempos de preparación, retrasos, facturación) por centro logístico o planta de salida.