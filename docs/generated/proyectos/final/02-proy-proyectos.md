## Visual: Selector de Empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas disponibles en el modelo para filtrar el resto de visualizaciones.
- **Funcionalidad:** Permite filtrar el informe por la empresa seleccionada, devolviendo sólo los proyectos, clientes, facturación y gastos asociados a dicha empresa.

---

## Visual: Selector de Tipo de proyecto
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de proyecto registrados (por ejemplo: desarrollo, mantenimiento, consultoría).
- **Funcionalidad:** Facilita segmentar el análisis por la tipología de proyecto, para comparar indicadores financieros y operativos por tipo.

---

## Visual: Selector de Cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes vinculados a los proyectos.
- **Funcionalidad:** Filtra el informe por cliente para ver únicamente los proyectos y movimientos (ofertas, facturación, gastos) asociados al cliente seleccionado.

---

## Visual: Tabla principal — Resumen de ingresos y facturación por proyecto
- **Tipo:** gráfico / tabla
- **Qué muestra:** Para cada proyecto (identificador y descripción) presenta los totales relacionados con ingresos y facturación:
  - Total de ofertas realizadas.
  - Ingresos del proyecto.
  - Total facturado a cliente.
  - Desglose de facturación por categorías: material, mano de obra, desplazamientos y servicios/externos.
- **Funcionalidad:** Sirve para comparar a nivel proyecto la relación entre ofertas, ingresos previstos/registrados y la facturación efectiva, así como analizar la composición de la facturación por tipo de coste/servicio.

### Cálculo o lógica de la medida
- **Qué expresa:**
  - *Total de ofertas*: importe agregado de las ofertas vinculadas al proyecto.
  - *Ingresos del proyecto*: suma de ingresos asignados al proyecto (campo de ingresos del proyecto).
  - *Total facturado a cliente*: suma de las facturas emitidas al cliente por proyecto.
  - *Facturación por categoría*: sumas de las facturaciones imputadas a Material, Mano de Obra, Desplazamientos y Servicios/Externos.
- **Lógica:**
  1. Agrupar por proyecto (identificador y descripción).
  2. Calcular la suma de los importes de ofertas por proyecto.
  3. Tomar el campo de ingresos del proyecto y agregarlo por proyecto.
  4. Sumar los importes de facturas de cliente por proyecto para obtener la facturación total.
  5. Filtrar las líneas de facturación por la dimensión de tipo (Material, MO, Desplazamientos, Externos) y sumar cada una para obtener el desglose.
  6. Mostrar en columnas paralelas para facilitar la comparación por fila (proyecto).

---

## Visual: Selector de Empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados vinculados a proyectos (responsables, asignados).
- **Funcionalidad:** Filtra proyectos y métricas para mostrar sólo aquellos donde el empleado seleccionado está implicado, útil para analizar rendimiento por responsable.

---

## Visual: Selector de Mes (Nombre del mes)
- **Tipo:** selector (slicer) / eje temporal
- **Qué muestra:** Meses del calendario con nombre (enero, febrero, ...).
- **Funcionalidad:** Permite filtrar temporalmente las visualizaciones para ver datos de facturación, ingresos y gastos por mes o para comparar meses entre sí.

---

## Visual: Selector de Año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario.
- **Funcionalidad:** Filtra el conjunto de datos por año fiscal o natural, permitiendo comparar periodos anuales y limitar las agregaciones a un año concreto.

---

## Visual: Tabla secundaria — Resumen de gastos por proyecto
- **Tipo:** gráfico / tabla
- **Qué muestra:** Para cada proyecto (identificador y descripción) presenta los totales relacionados con gastos:
  - Total de facturas de proveedor vinculadas al proyecto.
  - Gastos consolidados del proyecto.
  - Desglose de gastos por categorías: material, mano de obra, desplazamientos y servicios/externos.
- **Funcionalidad:** Permite analizar la estructura de costes de cada proyecto, identificar proyectos con mayor coste por categoría y comparar gastos frente a facturación desde la tabla de ingresos.

### Cálculo o lógica de la medida
- **Qué expresa:**
  - *Total facturas proveedor*: suma de las facturas de proveedor imputadas al proyecto.
  - *Gastos del proyecto*: agregado de los gastos registrados para el proyecto.
  - *Gastos por categoría*: sumas de los importes de gasto por Material, Mano de Obra, Desplazamientos y Externos.
- **Lógica:**
  1. Agrupar por proyecto.
  2. Sumar importes de facturas de proveedor relacionadas.
  3. Agregar el campo de gastos del proyecto por fila.
  4. Filtrar y sumar las líneas de gasto por cada categoría para obtener el desglose.
  5. Presentar columnas que permitan comparar directamente con la tabla de facturación/ingresos.

---

## Visual: Encabezado o tarjeta con descripción del proyecto
- **Tipo:** visual (tarjeta / título)
- **Qué muestra:** Descripción textual del proyecto seleccionado.
- **Funcionalidad:** Muestra el nombre o descripción del proyecto actualmente seleccionado en el contexto del informe, facilitando ver a qué proyecto se aplican los datos mostrados en las tablas y selectores.

---

Nota: Las tablas principales combinan dimensiones de proyecto (identificador y descripción) con agregados financieros (ofertas, ingresos, facturación y gastos). Los desgloses por Material / Mano de Obra / Desplazamientos / Externos permiten analizar la composición de ingresos y costes por proyecto y realizar comparativas rápidas entre lo presupuestado (ofertas/ingresos) y lo ejecutado (facturación/gastos).