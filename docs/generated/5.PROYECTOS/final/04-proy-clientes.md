## Página: PROY. CLIENTES

A continuación se documenta funcionalmente cada visual de la página "PROY. CLIENTES". Cada visual describe su tipo, la información que muestra y cómo se utiliza en el análisis. Los nombres de las visualizaciones se han interpretado para reflejar su función analítica.

---

## Visual: Tabla de proyectos por cliente y planta

- **Tipo:** gráfico/tabular (tabla o matriz).
- **Qué muestra:** Listado de proyectos agrupado por cliente y planta, con columnas que incluyen descripción del proyecto, responsable (empleado), ingresos, gastos y horas trabajadas.
- **Funcionalidad:** Permite revisar el detalle operativo y económico de cada proyecto por cliente y planta. Sirve para identificar proyectos con mayor carga de horas, mayor ingreso o mayores gastos a nivel de línea de proyecto.

### Cálculo o lógica de la medida
- **Qué expresa:** Totales por proyecto de ingresos, gastos y horas empleadas.
- **Lógica:**
  - Agrupa por cliente, planta y proyecto.
  - Suma las horas trabajadas por proyecto.
  - Suma los importes de ingresos y gastos asociados a cada proyecto.
  - Los totales responden al contexto de filtros aplicados en la página (cliente, año, mes, empleado, empresa, tipo de proyecto).

---

## Visual: Selector de cliente (lista)

- **Tipo:** selector (slicer) / filtro.
- **Qué muestra:** Lista de clientes disponibles en el modelo.
- **Funcionalidad:** Filtra todas las visualizaciones de la página al cliente o clientes seleccionados. Se utiliza para centrar el análisis en un cliente concreto o comparar entre clientes.

---

## Visual: Filtro por tipo de proyecto

- **Tipo:** selector (slicer) / filtro.
- **Qué muestra:** Tipos de proyecto definidos en el catálogo de proyectos (por ejemplo: mantenimiento, obra, consultoría, etc.).
- **Funcionalidad:** Permite segmentar el informe por tipo de proyecto para analizar únicamente las actividades de interés (p. ej. ver únicamente proyectos de obra frente a consultoría).

---

## Visual: Selector de proyecto (descripción)

- **Tipo:** selector / lista.
- **Qué muestra:** Descripción textual de los proyectos (nombre o descripción).
- **Funcionalidad:** Filtra la información al proyecto seleccionado para ver sus ingresos, gastos y horas asociadas; útil para abrir el detalle de un único proyecto desde la lista general.

---

## Visual: Selector de año

- **Tipo:** selector (slicer) / filtro temporal.
- **Qué muestra:** Años disponibles en el calendario.
- **Funcionalidad:** Restringe el análisis a un año fiscal o natural concreto. Impacta en las métricas temporales (ingresos, gastos, facturación, horas) para comparar periodos anuales.

---

## Visual: Ingresos facturados por cliente y planta (desglose por concepto)

- **Tipo:** gráfico (tabla o gráfico apilado).
- **Qué muestra:** Ingresos totales facturados por cliente y planta, desglosados por concepto: material, mano de obra, desplazamientos y trabajos externos, además del total facturado y del total de ingresos por proyecto.
- **Funcionalidad:** Permite analizar la composición del ingreso facturado por cliente y por planta, identificando qué conceptos aportan más facturación. Facilita comparar clientes y plantas en términos de mix de ingresos.

### Cálculo o lógica de la medida
- **Qué expresa:** Sumas del facturado por concepto y del ingreso total por cliente/planta.
- **Lógica:**
  1. Agrupación por cliente y planta.
  2. Suma de facturación por concepto: material, mano de obra, desplazamientos y trabajos externos.
  3. Cálculo de ingreso total como suma de los conceptos anteriores.
  4. Presentación del total de facturas cliente cuando exista información de facturación consolidada.
  5. Todas las agregaciones respetan el contexto de filtros (año, mes, proyecto, empleado, empresa).

---

## Visual: Selector de empleado

- **Tipo:** selector (slicer).
- **Qué muestra:** Lista de empleados implicados en proyectos.
- **Funcionalidad:** Filtra la página para mostrar únicamente los proyectos, horas y métricas relacionadas con el empleado seleccionado. Útil para análisis por responsable o para reparto de carga/hours.

---

## Visual: Gastos y facturas de proveedor por cliente y planta

- **Tipo:** gráfico (tabla o gráfico apilado).
- **Qué muestra:** Totales de gastos asociados a proyectos por cliente y planta, desglosados por concepto (gasto en material, gasto en mano de obra externa o subcontratada, gastos por desplazamientos, gastos por trabajos externos) y total de facturas de proveedores.
- **Funcionalidad:** Permite evaluar la estructura de costes externos y compras relacionadas con cada cliente/planta, comparar gastos frente a ingresos y detectar desviaciones por concepto.

### Cálculo o lógica de la medida
- **Qué expresa:** Sumas de gastos por concepto y total de facturas de proveedor por cliente/planta.
- **Lógica:**
  1. Agrupación por cliente y planta.
  2. Suma de importes de facturas de proveedor y de gastos por categoría (material, MO, desplazamientos, trabajos externos).
  3. Presentación del agregado de gastos para comparar contra ingresos facturados.
  4. Las cifras reflejan el contexto temporal y los filtros aplicados desde la página.

---

## Visual: Selector de mes (nombre del mes)

- **Tipo:** selector (slicer) / eje temporal.
- **Qué muestra:** Nombres de los meses (enero, febrero, …) para el periodo disponible.
- **Funcionalidad:** Restringe el análisis a uno o varios meses específicos. Se utiliza para ver estacionalidad o distribuir la facturación/gastos por meses.

---

## Visual: Selector de empresa

- **Tipo:** selector (slicer).
- **Qué muestra:** Empresas o sociedades agrupadas en el modelo.
- **Funcionalidad:** Filtra los datos por la empresa seleccionada cuando el modelo contiene información multiempresa. Permite segmentar ingresos y gastos según la entidad legal responsable.

---

Notas operativas generales
- Los selectores de cliente, empleado, empresa, tipo de proyecto, año y mes actúan como filtros cruzados sobre las visualizaciones tabulares y gráficas, permitiendo análisis multi-dimensionales.
- Las métricas de ingresos, facturación y gastos se muestran como sumas agregadas por el nivel de agrupación visible (cliente, planta, proyecto).
- En ausencia de medidas DAX explícitas en el contexto proporcionado, las descripciones de cálculo se basan en las agregaciones de sumatorio habituales (suma por grupo y contexto de filtro).