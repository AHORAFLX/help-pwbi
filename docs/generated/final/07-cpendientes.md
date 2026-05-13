## Visual: Listado de pedidos y líneas por proveedor
- **Tipo:** gráfico (tabla detallada)
- **Qué muestra:** Listado de pedidos y sus líneas asociados agrupados por proveedor, con información de artículo, cantidad, importe, descripción de línea y días de retraso.
- **Funcionalidad:** Permite analizar el detalle operativo de cada pedido por proveedor, identificar líneas pendientes o retrasadas y revisar importes y cantidades por línea. Sirve como tabla base para drill-through y para seleccionar líneas sobre las que aplicar filtros en el resto de la página.

### Cálculo o lógica de la medida
- **Qué expresa:** Agregaciones por pedido y por línea para facilitar la lectura tabular (cantidad total, importe total, recuento de pedidos/lineas).
- **Lógica:**
  1. Sumar cantidades por línea y por pedido.
  2. Sumar importes por línea y por pedido.
  3. Calcular días de retraso por línea como diferencia entre la fecha prevista de entrega y la fecha de recepción (o fecha actual si no recibida).
  4. Mostrar estado de cabecera y estado de línea para permitir segmentación por proceso.

---

## Visual: Selector de opción (vista)
- **Tipo:** selector (slicer / tabla selector)
- **Qué muestra:** Opciones de vista o modo de visualización de la página (por ejemplo: mostrar sólo pendientes, sólo retrasados, o vista completa).
- **Funcionalidad:** Cambia el comportamiento o el foco del informe según la opción seleccionada; actúa como conmutador para filtrar todas las visualizaciones a la vista operativa deseada.

---

## Visual: KPI — Líneas pendientes
- **Tipo:** KPI
- **Qué muestra:** Número total de líneas de pedido pendientes de recepción.
- **Funcionalidad:** Indicador de alto nivel para monitorizar la carga de trabajo pendiente en compras. Filtra y condiciona otras visualizaciones para mostrar sólo los elementos pendientes al interactuar con el KPI.

### Cálculo o lógica de la medida
- **Qué expresa:** Recuento de líneas de pedido que aún no se han recibido o cuyo estado indica incumplimiento de recepción.
- **Lógica:**
  1. Identificar líneas cuyo estado no es "Recibida" o cuyo cantidad recibida es inferior a la cantidad pedida.
  2. Contar esas líneas únicas.
  3. Considerar filtros de periodo, proveedor, almacén o artículo aplicados en la página.

---

## Visual: KPI — Pedidos retrasados
- **Tipo:** KPI
- **Qué muestra:** Número total de pedidos con entrega retrasada respecto a la fecha prevista.
- **Funcionalidad:** Indicador de alerta para identificar la incidencia de retrasos en el suministro. Facilita la priorización de acciones correctivas y el seguimiento temporal de la evolución de retrasos.

### Cálculo o lógica de la medida
- **Qué expresa:** Recuento de cabeceras de pedido cuya fecha prevista de entrega es anterior a la fecha actual y cuyo estado no está completado.
- **Lógica:**
  1. Determinar pedidos con fecha prevista < fecha actual.
  2. Excluir pedidos que estén cerrados o marcados como completados.
  3. Contar pedidos únicos que cumplan estas condiciones.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresa o entidad legal sobre la que se analiza la información de compras.
- **Funcionalidad:** Filtra todo el contenido de la página por la empresa seleccionada para trabajar con datos por entidad.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Empleado o usuario relacionado con la gestión del pedido (responsable, comprador).
- **Funcionalidad:** Permite filtrar las visualizaciones por responsable para analizar rendimiento, cargas de trabajo o incidencias por trabajador.

---

## Visual: Selector de proveedor
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores disponible en los datos.
- **Funcionalidad:** Filtra las visualizaciones por proveedor para focalizar el análisis en un suministrador concreto o comparar varios.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario del modelo.
- **Funcionalidad:** Permite acotar el análisis temporal por año y activar comparativas anuales en las visualizaciones de tendencia.

---

## Visual: Selector de artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Artículos / referencias incluidos en pedidos.
- **Funcionalidad:** Filtra la página por artículo para localizar problemas o pendientes asociados a productos concretos.

---

## Visual: Selector de mes (nombre de mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Meses del año por nombre (enero, febrero, ...).
- **Funcionalidad:** Permite segmentar el análisis por mes para visualizar tendencias mensuales o para acotar las tablas detalladas a periodos concretos.

---

## Visual: KPI — Pedidos pendientes
- **Tipo:** KPI
- **Qué muestra:** Número de pedidos actualmente pendientes (cabeceras con líneas por servir o recibir).
- **Funcionalidad:** Indicador operativo para conocer la cola de pedidos pendientes; sirve como filtro si se interactúa desde el KPI.

### Cálculo o lógica de la medida
- **Qué expresa:** Recuento de cabeceras de pedido que contienen líneas no servidas o no recibidas.
- **Lógica:**
  1. Identificar cabeceras con al menos una línea cuyo total recibido < total pedido.
  2. Contar las cabeceras únicas.
  3. Respetar filtros de proveedor, periodo, almacén, artículo u otros aplicados.

---

## Visual: Gráfico — Pendientes por mes
- **Tipo:** gráfico (columna/serie temporal)
- **Qué muestra:** Evolución mensual del número de pedidos pendientes.
- **Funcionalidad:** Permite identificar patrones estacionales o meses con mayor acumulación de pedidos pendientes; facilita comparativas mes a mes y análisis de tendencia.

---

## Visual: Selector de almacén
- **Tipo:** selector (slicer)
- **Qué muestra:** Almacenes o ubicaciones logísticas donde se reciben o almacenan las mercancías.
- **Funcionalidad:** Filtra la información por almacén para evaluar colas o retrasos por ubicación física.

---

## Visual: Selector Año hasta la Fecha (YTD)
- **Tipo:** selector / indicador
- **Qué muestra:** Activación del periodo "Año hasta la fecha" para análisis acumulado.
- **Funcionalidad:** Permite visualizar métricas acumuladas desde el inicio del año hasta la fecha actual; impacta KPI y series temporales que admiten periodo YTD.

---

## Visual: Tabla detallada de líneas de pedido (líneas con importe y retraso)
- **Tipo:** gráfico (tabla detallada)
- **Qué muestra:** Tabla con columnas de identificador de pedido, identificador de línea, descripción de línea, días de retraso, importe por línea, estado de cabecera, proveedor y cantidad.
- **Funcionalidad:** Ofrece el detalle necesario para la gestión operativa y contable: validar importes, revisar días de retraso por línea, priorizar recepciones y facilitar exportación de datos para acciones correctivas.

### Cálculo o lógica de la medida
- **Qué expresa:** Agregados de cantidades e importes por línea y cálculo de métricas temporales (días de retraso).
- **Lógica:**
  1. Sumar importe por cada línea (importe unitario × cantidad).
  2. Sumar cantidad pedida/pendiente por línea.
  3. Calcular días de retraso a partir de la fecha prevista vs fecha real o fecha actual.
  4. Incluir indicadores de si la línea está pendiente o retrasada según reglas de negocio (cantidad pendiente > 0 → pendiente; fecha prevista < hoy y pendiente → retrasada).

---

## Visual: Gráfico — Pedidos pendientes por proveedor
- **Tipo:** gráfico (barra)
- **Qué muestra:** Recuento o suma de pedidos pendientes agrupados por proveedor.
- **Funcionalidad:** Identifica qué proveedores acumulan más pedidos pendientes para priorizar seguimiento, renegociación o acciones logísticas.

### Cálculo o lógica de la medida
- **Qué expresa:** Agregación de pedidos pendientes por proveedor.
- **Lógica:**
  1. Filtrar pedidos que contengan líneas pendientes.
  2. Agrupar por proveedor.
  3. Contar pedidos o sumar líneas pendientes según la métrica seleccionada.

---

## Visual: Segmentación por estado de pedido (cabecera)
- **Tipo:** gráfico (segmentación / visualización de estado)
- **Qué muestra:** Distribución de pedidos por estado de cabecera (por ejemplo: abierto, en curso, cerrado, cancelado).
- **Funcionalidad:** Permite conocer la situación global de los pedidos y filtrar el resto de visualizaciones según el estado de la cabecera seleccionado.

---

## Visual: Segmentación por estado de línea
- **Tipo:** gráfico (segmentación / visualización de estado)
- **Qué muestra:** Distribución de líneas de pedido por su estado operativo (pendiente, parcial, recibida, anulada).
- **Funcionalidad:** Facilita el análisis granular del proceso de recepción y el filtrado de tablas y KPIs para centrarse en líneas en un estado concreto.

---

## Visual: KPI — Líneas retrasadas
- **Tipo:** KPI
- **Qué muestra:** Número total de líneas de pedido con retraso confirmado.
- **Funcionalidad:** Sirve como métrica de calidad de suministro y desempeño de proveedores; al interactuar actúa como filtro para mostrar sólo las líneas retrasadas en tablas y gráficos.

### Cálculo o lógica de la medida
- **Qué expresa:** Recuento de líneas cuyo plazo de entrega ha sido superado y no han sido recepcionadas en su totalidad.
- **Lógica:**
  1. Identificar líneas con fecha prevista < fecha actual.
  2. Comprobar que la cantidad recibida < cantidad pedida.
  3. Contar las líneas que cumplen ambas condiciones.

---