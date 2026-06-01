## Página: PROY. PROYECTOS

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas disponibles en el modelo para filtrar el resto del informe.
- **Funcionalidad:** Permite limitar el análisis a una o varias empresas, afectando todas las visualizaciones de la página que respeten el contexto de filtro.

---

## Visual: Selector de tipo de proyecto
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos o categorías de proyecto definidas en el sistema.
- **Funcionalidad:** Filtra los proyectos mostrados por su tipología, útil para comparar rendimiento entre clases de proyecto (por ejemplo, mantenimiento vs. desarrollo).

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Clientes vinculados a los proyectos.
- **Funcionalidad:** Permite enfocar el informe en los proyectos de un cliente concreto o en un conjunto de clientes, facilitando el análisis por cuenta.

---

## Visual: Tabla de proyectos — Ingresos y facturación por categoría
- **Tipo:** tabla / matrix
- **Qué muestra:** Listado de proyectos (identificador y descripción) con medidas de oferta, ingresos y facturación desglosada por categorías operativas.
- **Funcionalidad:** Sirve para comparar, proyecto a proyecto, la oferta inicial, los ingresos reconocidos y la facturación detallada por tipos como material, mano de obra, desplazamientos y servicios externos. Es la visual principal para revisar la generación de ingresos y su composición.

### Cálculo o lógica de la medida
- **Qué expresa:**
  - *Total ofertado*: importe total de la oferta presentada por proyecto.
  - *Ingresos del proyecto*: importe consolidado de ingresos asociados al proyecto.
  - *Total facturado a cliente*: suma de las facturas emitidas al cliente por el proyecto.
  - *Facturado por categoría*: importes facturados divididos en Material, Mano de obra, Desplazamientos y Servicios externos.
- **Lógica:**
  1. Agrupar por proyecto (identificador y descripción).
  2. Calcular la suma del importe de oferta por proyecto.
  3. Obtener los ingresos consolidados del proyecto (medida agregada).
  4. Sumar las facturas emitidas al cliente por proyecto.
  5. Desglosar la facturación total por las categorías operativas predefinidas y mostrar cada columna por proyecto.
  6. Respetar los filtros aplicados por empresa, cliente, tipo de proyecto, empleado, mes y año.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Empleados relacionados con proyectos.
- **Funcionalidad:** Filtra los proyectos y métricas por responsable o personal implicado, permitiendo análisis de productividad y reparto de ingresos/costes por recurso humano.

---

## Visual: Selector de mes (nombre del mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombre del mes (ej. Enero, Febrero, ...).
- **Funcionalidad:** Establece el contexto temporal del análisis a nivel mensual. Permite comparar periodos y segmentar las facturaciones/gastos por mes. Se utiliza junto con el selector de año para filtrar rangos temporales concretos.

---

## Visual: Tabla de proyectos — Costes y facturación de proveedores
- **Tipo:** tabla / matrix
- **Qué muestra:** Listado de proyectos (identificador y descripción) con medidas de facturación de proveedores y desglose de costes por categoría (material, mano de obra, desplazamientos y servicios externos).
- **Funcionalidad:** Permite analizar, por proyecto, los costes incurridos frente a la facturación de proveedores. Es útil para calcular márgenes por proyecto cuando se combina con la tabla de ingresos.

### Cálculo o lógica de la medida
- **Qué expresa:**
  - *Total facturado por proveedores*: suma de las facturas recibidas de terceros relacionadas con el proyecto.
  - *Gastos del proyecto*: total de costes imputados al proyecto.
  - *Gasto por categoría*: desglose de los costes en Material, Mano de obra, Desplazamientos y Servicios externos.
- **Lógica:**
  1. Agrupar por proyecto (identificador y descripción).
  2. Sumar las facturas de proveedores asociadas al proyecto.
  3. Agregar los costes imputados al proyecto a nivel consolidado.
  4. Desglosar esos costes por categoría operativa para identificar partidas principales.
  5. Mostrar totales y permitir el cruce con la tabla de ingresos para calcular márgenes (ingresos menos costes).

---

## Visual: Tarjeta de proyecto seleccionado (descripción)
- **Tipo:** visual (tarjeta / texto)
- **Qué muestra:** Descripción o nombre del proyecto seleccionado.
- **Funcionalidad:** Actúa como encabezado contextual de la página: muestra el proyecto en foco cuando se selecciona uno y sirve de referencia visual cuando se navega entre proyectos.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Año calendario disponible en los datos.
- **Funcionalidad:** Define el ámbito temporal anual del informe. Se usa para filtrar métricas anuales y para comparar año a año cuando se combinan con el selector de mes.

---