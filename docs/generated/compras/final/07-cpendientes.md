Descripción general: Página dedicada al seguimiento de pedidos y líneas pendientes o retrasadas. Permite filtrar por entidad (empresa, proveedor, almacén, empleado), por periodo (año, mes, YTD) y por estado de cabecera o línea, y ofrece indicadores globales junto con tablas y gráficos de desglose por proveedor, artículo y mes.

---

## Visual: Selector de proveedor y pedido
- **Tipo:** selector (lista / filtro combinado)
- **Qué muestra:** Lista de proveedores y, asociado a cada proveedor, los identificadores de pedido disponibles.
- **Funcionalidad:** Permite filtrar todo el informe por proveedor y/o por un pedido concreto para centrar el análisis en un proveedor o pedido específico.

---

## Visual: Selector de opción (vista)
- **Tipo:** selector (slicer / tabla de selección)
- **Qué muestra:** Opciones de visualización o modo de análisis (por ejemplo: ver sólo pendientes / ver sólo retrasados / ver ambos).
- **Funcionalidad:** Cambia la vista o el conjunto de indicadores de la página según la opción elegida; actúa como interruptor entre diferentes cortes analíticos.

---

## Visual: Líneas pendientes (indicador)
- **Tipo:** KPI
- **Qué muestra:** Número total de líneas de pedido que están pendientes de recibir (no completadas).
- **Funcionalidad:** Indicador principal para conocer el volumen actual de líneas pendientes y detectar la carga de trabajo abierta.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de líneas de pedido con unidades aún por recibir.
- **Lógica:**
  1. Contabilizar líneas donde la cantidad recibida es menor que la cantidad pedida.
  2. Excluir líneas canceladas o con estado que indique finalización.
  3. Agregar por el contexto de filtros aplicados (proveedor, artículo, periodo, etc.).

---

## Visual: Pedidos retrasados (indicador)
- **Tipo:** KPI
- **Qué muestra:** Número de pedidos cuyo plazo de entrega ha sido superado y siguen sin completarse.
- **Funcionalidad:** Señala la cantidad de pedidos en retraso para priorizar acciones de seguimiento y reclamación.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de pedidos con fecha prevista de entrega anterior a la fecha actual y con líneas pendientes.
- **Lógica:**
  1. Identificar pedidos con fecha prevista < fecha actual.
  2. Filtrar aquellos que mantienen líneas no recibidas.
  3. Agregar según el contexto de filtros (proveedor, almacén, año, etc.).

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas disponibles en el modelo.
- **Funcionalidad:** Permite filtrar el informe por empresa para ver pendientes y retrasos por compañía.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Empleados responsables (p. ej. compradores) relacionados con los pedidos.
- **Funcionalidad:** Filtra el análisis por responsable para evaluar rendimiento o carga por empleado.

---

## Visual: Selector de proveedor (individual)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de proveedores para filtrar la página.
- **Funcionalidad:** Alternativa rápida para centrar todos los elementos del informe en un proveedor concreto.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario.
- **Funcionalidad:** Limita el análisis al año seleccionado para comparar periodos o aislar datos anuales.

---

## Visual: Selector de artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Artículos/productos incluidos en los pedidos.
- **Funcionalidad:** Permite analizar pendientes y retrasos por referencia de artículo.

---

## Visual: Selector de mes (nombre de mes)
- **Tipo:** selector / eje temporal
- **Qué muestra:** Meses por nombre (enero, febrero, …).
- **Funcionalidad:** Filtrado por mes o uso como eje de tiempo en gráficos de tendencia mensual.

---

## Visual: Pedidos pendientes (indicador)
- **Tipo:** KPI
- **Qué muestra:** Número total de pedidos con líneas pendientes.
- **Funcionalidad:** Complementa el KPI de líneas pendientes mostrando el impacto a nivel de pedido (cuántos pedidos están aún abiertos).

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de cabeceras de pedido que mantienen al menos una línea pendiente.
- **Lógica:**
  1. Identificar cabeceras con líneas cuyo estado no sea finalizado.
  2. Contar cabeceras únicas afectadas.
  3. Respetar el contexto de filtros aplicados.

---

## Visual: Pendientes por mes (gráfico temporal)
- **Tipo:** gráfico (columna o línea temporal)
- **Qué muestra:** Evolución mensual del número de pedidos pendientes.
- **Funcionalidad:** Permite visualizar tendencias mensuales, picos de acumulación y estacionalidad en pendientes.

---

## Visual: Selector de almacén
- **Tipo:** selector (slicer)
- **Qué muestra:** Almacenes o ubicaciones de recepción.
- **Funcionalidad:** Filtra los pendientes y retrasos por centro logístico para análisis por ubicación.

---

## Visual: Toggle YTD (año a la fecha)
- **Tipo:** selector (slicer / toggle)
- **Qué muestra:** Opción para activar el cálculo Año a la Fecha (YTD).
- **Funcionalidad:** Cambia el cómputo de medidas entre valores acumulados YTD y valores periódicos (mes, año).

---

## Visual: Tabla detalle de líneas de pedido
- **Tipo:** tabla (detalle)
- **Qué muestra:** Desglose por línea de pedido con:
  - Identificador de pedido (nº de pedido / número de cabecera).
  - Identificador de línea y/o conteo de líneas por pedido.
  - Descripción de la línea (referencia de artículo o descripción).
  - Días de retraso de la línea.
  - Importe de la línea.
  - Estado de la cabecera del pedido.
  - Proveedor.
  - Cantidad pedida.
  - Indicadores de línea pendiente y línea retrasada.
- **Funcionalidad:** Tabla principal para investigar casos individuales: permite ordenar, filtrar y localizar líneas concretas con retraso o pendientes, analizar importes y días de retraso para priorizar acciones.

### Cálculo o lógica aplicada en la tabla
- **Qué expresa:** Información transaccional de cada línea con agregaciones numéricas cuando procede.
- **Lógica:**
  1. Mostrar cada línea de pedido que cumpla el contexto de filtros.
  2. Calcular días de retraso como diferencia entre fecha prevista y fecha actual si no entregada.
  3. Mostrar importe por línea (cantidad × precio unitario) y sumar en columnas totales cuando se agrupa.
  4. Indicar flags de pendiente/retrasada según cantidad pendiente y días de retraso.

---

## Visual: Pendientes por proveedor (gráfico)
- **Tipo:** gráfico (barras / columnas)
- **Qué muestra:** Comparativa del número de pedidos pendientes por proveedor.
- **Funcionalidad:** Identifica proveedores con mayor volumen de pedidos abiertos y ayuda a priorizar conversaciones comerciales o logísticas.

---

## Visual: Selector de estado de cabecera
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados posibles de la cabecera del pedido (p. ej. abierto, cerrado, cancelado).
- **Funcionalidad:** Filtra pedidos por su estado de cabecera para excluir cancelados o centrarse en abiertos.

---

## Visual: Selector de estado de línea
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados posibles de la línea de pedido (p. ej. pendiente, parcial, recibido, cancelado).
- **Funcionalidad:** Permite filtrar el informe según el estado operativo de las líneas para análisis detallado.

---

## Visual: Líneas retrasadas (indicador)
- **Tipo:** KPI
- **Qué muestra:** Número total de líneas que están retrasadas respecto a su fecha prevista.
- **Funcionalidad:** Indicador rápido del volumen de incidencias por retraso que requieren acción inmediata.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de líneas con retraso (fecha prevista pasada y unidades pendientes).
- **Lógica:**
  1. Seleccionar líneas con fecha prevista < fecha actual.
  2. Filtrar aquellas con cantidad pendiente > 0.
  3. Excluir líneas con estado que indique cierre o cancelación.
  4. Respetar contexto de filtros (proveedor, mes, almacén, etc.).