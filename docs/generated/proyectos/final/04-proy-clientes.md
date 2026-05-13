### Resumen
Esta página permite analizar la relación entre clientes, plantas y proyectos, mostrando *facturación*, *ingresos*, *gastos* y *horas trabajadas* por cliente y planta. Incluye filtros por cliente, empleado, tipo de proyecto, descripción de proyecto, año, mes y empresa para segmentar el análisis.

---

## Visual: Tabla detalle por cliente y proyecto
- **Tipo:** gráfico (tabla)
- **Qué muestra:** Lista de clientes con sus plantas y proyectos asociados, responsable del proyecto, **ingresos**, **gastos** y **horas trabajadas** por proyecto.
- **Funcionalidad:** Permite revisar el detalle operativo y económico por proyecto asociado a cada cliente y planta. Sirve para identificar proyectos con altas horas trabajadas, comparar ingresos frente a gastos y localizar responsables de proyecto.

### Cálculo o lógica de las medidas
- **Qué expresa:**
  - *Ingresos del proyecto:* importe total imputado como ingresos del proyecto.
  - *Gastos del proyecto:* suma de los costes asociados al proyecto.
  - *Horas trabajadas:* acumulado de horas registradas en el proyecto.
- **Lógica:**
  1. Las columnas de ingresos y gastos son sumatorios agregados por proyecto.
  2. Las horas trabajadas se agregan por proyecto como suma de los registros de tiempo.
  3. La tabla muestra los valores con el nivel de detalle por cliente, planta y proyecto; los filtros de la página afectan las agregaciones.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes disponibles para filtrar el resto de visualizaciones.
- **Funcionalidad:** Permite aislar uno o varios clientes para centrar el análisis en su facturación, gastos y proyectos asociados.

---

## Visual: Filtro por tipo de proyecto
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de proyecto (categorías) definidos en el catálogo de proyectos.
- **Funcionalidad:** Segmenta la vista por la categoría de proyecto (por ejemplo, obra, mantenimiento, desarrollo), facilitando comparación entre tipos de actividad.

---

## Visual: Filtro por descripción de proyecto
- **Tipo:** selector (slicer)
- **Qué muestra:** Descripciones de los proyectos (nombre o texto identificador).
- **Funcionalidad:** Permite seleccionar proyectos concretos por su descripción para analizar sus métricas asociadas.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario del modelo.
- **Funcionalidad:** Limita el análisis a un ejercicio fiscal o año natural concreto; afecta todas las medidas temporales (facturación, ingresos, gastos, horas).

---

## Visual: Facturación e ingresos por cliente y planta
- **Tipo:** gráfico
- **Qué muestra:** Desglose de facturación por componente (material, mano de obra, despacho, textil) y totales de facturación, junto con los ingresos desglosados por componente y total, agrupados por cliente y planta.
- **Funcionalidad:** Permite comparar:
  - qué parte de la facturación proviene de cada componente (material, MO, despacho, textil),
  - la factura total emitida al cliente,
  - los ingresos reconocidos por componente y en total.
  Este visual es útil para evaluar la composición de la facturación y la correlación entre facturación emitida y ingresos contabilizados.

### Cálculo o lógica de las medidas
- **Qué expresa:**
  - *Facturación por componente:* importes facturados al cliente clasificados en material, mano de obra, despacho y textil.
  - *Facturación total al cliente:* suma de las facturas emitidas al cliente.
  - *Ingresos por componente y totales:* importes contabilizados como ingresos por cada componente y suma total de ingresos del proyecto.
- **Lógica:**
  1. Cada componente se calcula como suma de los importes facturados asociados a ese tipo (p. ej., material, MO).
  2. La facturación total del cliente es la suma de las facturas emitidas al cliente dentro del período y contexto seleccionado.
  3. Los ingresos por componente se agregan desde las imputaciones de ingresos del proyecto; el total de ingresos es la suma por proyecto o cliente según el nivel de agrupación.
  4. Los filtros de cliente, planta, año, mes y proyecto modifican las agregaciones.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados o responsables de proyecto.
- **Funcionalidad:** Filtra el reporte por el responsable del proyecto, facilitando análisis de productividad (horas) y rendimiento económico por empleado.

---

## Visual: Gastos y facturas de proveedor por cliente y planta
- **Tipo:** gráfico
- **Qué muestra:** Suma de facturas de proveedores y desglose de gastos por tipo (material, mano de obra subcontratada, despacho, textil) agrupados por cliente y planta.
- **Funcionalidad:** Permite analizar la estructura de costes asociados a cada cliente y planta, comparar gastos previstos versus facturación de proveedores y detectar clientes con mayor consumo de recursos externos.

### Cálculo o lógica de las medidas
- **Qué expresa:**
  - *Facturas de proveedor:* importe total de las facturas recibidas de proveedores imputadas a proyectos del cliente.
  - *Gastos por componente:* costes incurridos por material, mano de obra externa, despacho y textil.
- **Lógica:**
  1. Las facturas de proveedor se agregan por cliente/planta como suma de los importes de compras o compras imputadas al proyecto.
  2. Los gastos por componente se calculan como sumas de las imputaciones de coste registradas por proyecto.
  3. La relación entre facturas de proveedor y gastos internos permite medir desviaciones y verificar imputaciones contables.

---

## Visual: Selector de mes (Nombre del mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de los meses para filtrar el período por mes calendario.
- **Funcionalidad:** Facilita análisis temporal a nivel mensual; se usa junto al selector de año para aislar intervalos concretos.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas del grupo o entidades legales disponibles en el modelo.
- **Funcionalidad:** Filtra los datos por la empresa que figura como responsable contable, útil para separar resultados por sociedad dentro del mismo informe.