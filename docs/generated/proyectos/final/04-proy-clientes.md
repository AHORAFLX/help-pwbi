## Visual: Tabla de proyectos por cliente
- **Tipo:** tabla / listado
- **Qué muestra:** Listado de proyectos filtrado por cliente y planta con columnas de identificador de cliente, nombre de cliente, planta, identificador y descripción del proyecto, empleado responsable, ingresos, gastos y horas trabajadas.
- **Funcionalidad:** Permite revisar el detalle de cada proyecto asociado a un cliente: identificar responsables, comparar ingresos frente a gastos y ver la carga en horas. Sirve para análisis por proyecto y para navegar hacia detalles de facturación o costes a nivel proyecto.

### Cálculo o lógica de la medida
- **Qué expresa:** *Ingresos*, *Gastos* y *Horas trabajadas* son agregados por proyecto que muestran la magnitud económica y de esfuerzo.
- **Lógica:**
  1. Los valores de ingresos y gastos se presentan como sumas agregadas por proyecto.
  2. Las horas trabajadas se obtienen como suma de las horas imputadas al proyecto.
  3. La tabla se comporta como un detalle transaccional filtrable por cliente, planta, año y proyecto.

---

## Visual: Selector de cliente (lista)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar el resto de visualizaciones de la página.
- **Funcionalidad:** Permite seleccionar uno o varios clientes para focalizar el análisis en sus proyectos, facturación y costes. Actúa como filtro principal para cruzar información en la página.

---

## Visual: Selector de tipo de proyecto
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de proyecto disponibles (por ejemplo: instalación, mantenimiento, desarrollo).
- **Funcionalidad:** Filtra la información por categoría de proyecto, facilitando comparativas entre tipos y permitiendo segmentar ingresos y gastos por naturaleza del trabajo.

---

## Visual: Selector de proyecto (nombre)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista con la descripción o nombre de los proyectos.
- **Funcionalidad:** Permite centrar el análisis en proyectos concretos, afectando tablas y totales visibles en la página.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario.
- **Funcionalidad:** Filtra temporalmente la página para mostrar datos del año seleccionado. Útil para comparar periodos o aislar un ejercicio fiscal.

---

## Visual: Tabla facturación por cliente y planta (desglose por componente)
- **Tipo:** tabla / matriz
- **Qué muestra:** Facturación desglosada por cliente y planta, con columnas para facturación por material, mano de obra, despacho, textil y total de facturas de cliente. También incluye ingresos por componente y un total de ingresos por cliente.
- **Funcionalidad:** Permite analizar la composición de la facturación por cliente y por planta, identificar qué componentes explican la mayor parte de la facturación y comparar el total facturado con los ingresos registrados en proyectos.

### Cálculo o lógica de la medida
- **Qué expresa:** Cada columna representa la suma de facturación o ingreso por componente (material, mano de obra, despacho, textil) y un total agregado de facturación por cliente.
- **Lógica:**
  1. *Facturación por componente* = suma de los importes facturados relacionados con ese componente (material, mano de obra, despacho, textil) vinculados a proyectos y/o facturas de cliente.
  2. *Total facturas cliente* = suma de los totales de las facturas emitidas al cliente.
  3. *Ingresos por componente* = suma de ingresos imputados en proyectos por componente.
  4. *Ingresos totales* = suma de los ingresos por componente; puede coincidir o diferir del total de facturación si hay diferencias de imputación o timing.

---

## Visual: Selector empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados implicados en proyectos.
- **Funcionalidad:** Filtra los proyectos y métricas por empleado responsable o imputado, permitiendo analizar horas, ingresos y resultados por persona.

---

## Visual: Tabla de costes por cliente y planta (desglose por componente)
- **Tipo:** tabla / matriz
- **Qué muestra:** Costes desglosados por cliente y planta, con columnas para gasto en material, gasto en mano de obra, gasto por despacho, gasto textil y totales de facturas de proveedor asociados. Incluye el total de gastos por cliente.
- **Funcionalidad:** Facilita el análisis de la estructura de costes por cliente y planta, identificando qué componentes consumen más presupuesto y permitiendo comparar gastos frente a la facturación/income.

### Cálculo o lógica de la medida
- **Qué expresa:** Cada columna muestra la suma de costes por componente y un agregado de gastos totales por cliente.
- **Lógica:**
  1. *Gasto por componente* = suma de los costes imputados a proyectos o facturas de proveedor para material, mano de obra, despacho y textil.
  2. *Total facturas proveedor* = suma de los totales de facturas de proveedor imputadas al cliente/proyecto.
  3. *Gastos totales* = suma de los gastos por componente y/o facturas de proveedor relacionadas con el cliente.

---

## Visual: Selector de mes (nombre de mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de los meses del calendario.
- **Funcionalidad:** Filtra la página por mes para análisis intranual, permitiendo comparar comportamiento mensual de facturación, ingresos y gastos.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas (entidad legal o grupo) disponibles en el modelo.
- **Funcionalidad:** Permite segmentar la información por empresa cuando el modelo recoge datos de varias entidades, afectando facturación, gastos y asignaciones de proyectos.

---

Notas de uso generales
- Los selectores de cliente, proyecto, planta, empleado, año, mes, tipo de proyecto y empresa funcionan como filtros cruzados: seleccionar un valor en uno de ellos actualiza automáticamente las tablas de proyectos, facturación y costes.
- Las tablas de facturación y de costes muestran desgloses por componente y totales que permiten calcular márgenes a nivel cliente o proyecto mediante la resta del total de ingresos y el total de gastos (cálculo no mostrado explícitamente en la página, pero derivable a partir de las columnas visibles).