### Visual: Selector de Empresa
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de las empresas disponibles para filtrar el informe.
- **Funcionalidad:** Permite filtrar todos los visuales de la página por la empresa seleccionada, aislando proyectos, clientes, facturación y gastos asociados a una entidad concreta.

---

### Visual: Selector de Tipo de Proyecto
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Tipos de proyecto definidos en el sistema (por ejemplo, desarrollo, consultoría, mantenimiento).
- **Funcionalidad:** Filtra los proyectos mostrados en las tablas y los cálculos de ingresos/gastos por el tipo de proyecto elegido, facilitando comparativas por categoría de proyecto.

---

### Visual: Selector de Cliente
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Clientes registrados vinculados a los proyectos.
- **Funcionalidad:** Restringe la vista a los proyectos y movimientos (ofertas, facturas, gastos) asociados al cliente seleccionado, útil para análisis por cuenta cliente.

---

### Visual: Tabla de proyectos — Ingresos y facturación por proyecto
- **Tipo:** *tabla / listado*
- **Qué muestra:** Para cada proyecto muestra:
  - Identificador y descripción del proyecto.
  - Total de la oferta inicial.
  - Ingresos previstos.
  - Total facturado al cliente.
  - Desglose de facturación por partidas (material, mano de obra, desplazamientos, subcontratación/externos).
- **Funcionalidad:** Permite comparar la oferta y los ingresos previstos frente a la facturación real por proyecto. El desglose por partidas facilita identificar áreas donde se factura más o menos (por ejemplo, si predominan materiales o mano de obra).

### Cálculo o lógica de la medida
- **Qué expresa:** Totales agregados por proyecto de oferta, previsión de ingresos, facturación total y facturación por partidas.
- **Lógica:**
  1. Agregar (sumar) los importes de oferta y previsión por proyecto.
  2. Agregar las facturas de cliente vinculadas al proyecto para obtener la facturación total.
  3. Desglosar la facturación total por categorías operativas (material, mano de obra, desplazamientos, externos).
  4. Aplicar los filtros activos de la página (empresa, cliente, tipo de proyecto, año/mes, empleado) para calcular sólo los importes relevantes.

---

### Visual: Selector de Empleado
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Empleados implicados en proyectos (responsables, recursos asignados).
- **Funcionalidad:** Filtra la información de la página por el empleado seleccionado, útil para analizar facturación/gastos por responsable o equipo.

---

### Visual: Selector de Mes (Nombre del mes)
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Nombre de los meses del calendario (enero, febrero, ...).
- **Funcionalidad:** Filtra los datos por mes. Se usa para analizar series temporales dentro del año seleccionado o comparar meses concretos en la misma vista.

---

### Visual: Tabla de proyectos — Proveedores y gastos por proyecto
- **Tipo:** *tabla / listado*
- **Qué muestra:** Para cada proyecto muestra:
  - Identificador y descripción del proyecto.
  - Total de facturas de proveedores asociadas.
  - Gastos totales previstos/registrados.
  - Desglose de gastos por partidas (material, mano de obra, desplazamientos, subcontratación/externos).
- **Funcionalidad:** Facilita el control de costes por proyecto y la comparación entre gastos y facturación. El desglose por partidas ayuda a identificar donde se concentran los costes (por ejemplo, alto gasto en material frente a mano de obra).

### Cálculo o lógica de la medida
- **Qué expresa:** Agregados de facturación a proveedores y desglose de gastos por proyecto.
- **Lógica:**
  1. Sumar las facturas de proveedor vinculadas a cada proyecto.
  2. Sumar los distintos tipos de gasto por proyecto (material, mano de obra, desplazamientos, externos).
  3. Aplicar los filtros de la página (empresa, cliente, tipo de proyecto, periodo, empleado) para obtener los valores filtrados.

---

### Visual: Tarjeta o título del Proyecto seleccionado
- **Tipo:** *tarjeta / visual de texto*
- **Qué muestra:** La descripción del proyecto actualmente seleccionado.
- **Funcionalidad:** Actúa como título o identificador principal cuando se trabaja sobre un proyecto concreto. Sirve como referencia contextual para el resto de visuales al filtrar por un proyecto determinado.

---

### Visual: Selector de Año
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Años disponibles en el calendario del sistema.
- **Funcionalidad:** Filtra todos los datos temporales de la página por el año seleccionado, condicionando cálculos de facturación, gastos e ingresos a dicho periodo.

---