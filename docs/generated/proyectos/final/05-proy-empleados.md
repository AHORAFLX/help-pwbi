---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite filtrar el informe por *año calendario*.
- **Funcionalidad:** Cambia el contexto temporal de todas las visualizaciones del informe para centrarlas en el año seleccionado. Se utiliza para comparar periodos o aislar datos de un año concreto.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *empleados* disponibles para filtrado.
- **Funcionalidad:** Permite filtrar el resto de visualizaciones por uno o varios empleados para ver su actividad, horas y contribución a proyectos.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *clientes* vinculados a los proyectos.
- **Funcionalidad:** Filtra el informe para mostrar únicamente la información relacionada con los proyectos de los clientes seleccionados.

---

## Visual: Selector de proyecto
- **Tipo:** selector (slicer)
- **Qué muestra:** Descripciones de *proyectos* para selección.
- **Funcionalidad:** Permite centrar el análisis en proyectos concretos; afecta a tablas y gráficos de horas, costes y facturación.

---

## Visual: Conteo de asignaciones por empleado (gráfico o tarjeta)
- **Tipo:** gráfico / KPI
- **Qué muestra:** Número de *asignaciones o registros de proyecto* asociados a cada empleado.
- **Funcionalidad:** Identifica la carga de proyectos por empleado; útil para detectar empleados con mayor número de partes o asignaciones activas.

### Cálculo o lógica de la medida
- **Qué expresa:** Cuenta de asignaciones de proyecto por empleado.
- **Lógica:**
  1. Agrupa los registros de proyecto por empleado.
  2. Calcula el número de registros (asignaciones/partes) por empleado.
  3. Aplica los filtros de la página (año, proyecto, cliente, etc.) para reflejar el contexto seleccionado.

---

## Visual: Selector de mes (nombre de mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de *meses* (enero, febrero, ...).
- **Funcionalidad:** Filtra las visualizaciones por mes natural para análisis estacional o revisión mensual de horas y facturación.

---

## Visual: Selector de tipo de proyecto
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipologías de *proyecto* (por ejemplo: mantenimiento, desarrollo, consultoría).
- **Funcionalidad:** Permite segmentar el análisis por tipología para comparar rendimiento y recursos entre tipos de proyecto.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas vinculadas a los proyectos (entidad legal o cliente interno).
- **Funcionalidad:** Filtra el informe por empresa para análisis por entidad o unidad de negocio.

---

## Visual: Horas trabajadas por tipo de hora
- **Tipo:** gráfico (barras o columnas)
- **Qué muestra:** Suma de *horas trabajadas* agrupadas por *tipo de hora* (p. ej. facturable, no facturable, horas extra).
- **Funcionalidad:** Permite comparar la distribución de tiempo por tipología de hora y detectar dónde se consumen más recursos temporales. El visual tiene al menos un filtro aplicado que puede ser, por ejemplo, año o proyecto, para contextualizar la comparación.

### Cálculo o lógica de la medida
- **Qué expresa:** Total horas trabajadas por tipo de hora en el contexto seleccionado.
- **Lógica:**
  1. Filtra los registros por los slicers activos (año, empleado, proyecto, etc.).
  2. Agrupa por tipo de hora.
  3. Suma las horas trabajadas en cada grupo.

---

## Visual: Tabla resumen por empleado (lista con totales)
- **Tipo:** tabla / matriz
- **Qué muestra:** Por *empleado* muestra el total de asignaciones, horas trabajadas, facturación de mano de obra, coste de mano de obra y rentabilidad asociada.
- **Funcionalidad:** Sirve como visión de alto nivel por recurso para evaluar productividad (horas), generación de ingresos (facturación) y márgenes (rentabilidad) por empleado.

### Cálculo o lógica de las medidas clave
- **Qué expresa:** Indicadores agregados por empleado: número de asignaciones, horas totales, facturación, coste y rentabilidad.
- **Lógica:**
  1. Para cada empleado se agregan los registros en el periodo/filtros activos.
  2. Se calculan:
     - Conteo de asignaciones.
     - Suma de horas trabajadas.
     - Suma de importes facturados de mano de obra.
     - Suma de costes de mano de obra.
     - Cálculo de rentabilidad como diferencia o margen entre facturado y coste (expresado como importe o porcentaje).
  3. Presentación ordenable para identificar empleados con mayor/menor desempeño.

---

## Visual: Tabla detallada de líneas de parte / actividad
- **Tipo:** tabla detallada
- **Qué muestra:** Registros de detalle por línea de parte o actividad, incluyendo:
  - Empleado responsable.
  - Identificador de proyecto y descripción del proyecto.
  - Identificador de parte y de línea de parte.
  - Descripción de la línea de parte.
  - Fecha de la línea.
  - Tipo de hora y hora asociada.
  - Cliente y planta (ubicación).
  - Importes por mano de obra: *facturado*, *coste* y *rentabilidad*.
  - Horas trabajadas por línea.
- **Funcionalidad:** Proporciona el nivel de detalle operativo necesario para auditoría de partes, conciliación de horas y análisis de rentabilidad a nivel de línea. Permite ordenar y filtrar por cualquier columna para investigar desviaciones o revisar imputaciones concretas.

### Cálculo o lógica de las medidas clave
- **Qué expresa:** Valores operativos por línea de actividad: horas, importes y márgenes.
- **Lógica:**
  1. Muestra cada registro de parte dentro del contexto de filtros de página.
  2. Calcula por línea:
     - Horas imputadas.
     - Importe facturado de mano de obra.
     - Importe coste de mano de obra.
     - Rentabilidad de la línea (facturado menos coste, o margen porcentual).
  3. Permite agregar por empleado, proyecto o cliente para obtener totales en otros visuales.

---

## Notas sobre uso global de la página
- Los *slicers* (Año, Mes, Empleado, Cliente, Proyecto, Tipo de proyecto, Empresa, Tipo de hora) combinan su efecto para definir el contexto analítico del resto de visualizaciones.
- Los gráficos resumen y las tablas detalladas están diseñados para usarse de forma complementaria: los KPIs y gráficos detectan tendencias y outliers; la tabla detallada permite la verificación y auditoría de registros individuales.
- Los indicadores financieros mostrados (facturación, coste y rentabilidad de mano de obra) se deben interpretar siempre en el contexto temporal y de proyecto seleccionados por los filtros de la página.