## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años del calendario fiscal/operativo disponibles en los datos.
- **Funcionalidad:** Filtra todas las visualizaciones de la página por el año seleccionado, permitiendo comparar periodos anuales o aislar un año concreto para el análisis de proyectos y recursos.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados disponibles para el análisis.
- **Funcionalidad:** Permite filtrar las visualizaciones por uno o varios empleados para analizar su actividad, horas trabajadas y métricas económicas asociadas a los proyectos en los que participan.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes vinculados a los proyectos.
- **Funcionalidad:** Filtra la página por cliente, facilitando el análisis de la carga de trabajo, facturación y rentabilidad por cliente.

---

## Visual: Selector de proyecto
- **Tipo:** selector (slicer)
- **Qué muestra:** Descripciones de proyectos activos o históricos.
- **Funcionalidad:** Permite centrar el análisis en uno o varios proyectos para revisar asignaciones de personal, horas y resultados económicos por proyecto.

---

## Visual: Tabla resumen por empleado (Ingresos, Costes y Rentabilidad)
- **Tipo:** tabla / matriz
- **Qué muestra:** Para cada empleado, muestra las agregaciones económicas relacionadas con la Mano de Obra: *Ingreso por Mano de Obra (facturación)*, *Gasto por Mano de Obra (coste)* y *Rentabilidad de Mano de Obra*.
- **Funcionalidad:** Permite comparar la contribución económica de cada empleado; identificar empleados que generan mayor facturación o margen y detectar desviaciones de coste.

### Cálculo o lógica de las medidas
- **Qué expresa:** Valores agregados por empleado sobre las líneas de proyecto.
- **Lógica:**
  1. *Ingreso por Mano de Obra*: suma de los importes facturados asociados a las horas/partes imputadas al empleado.
  2. *Gasto por Mano de Obra*: suma de los costes imputados a las mismas líneas (salarios, coste hora, etc.).
  3. *Rentabilidad de Mano de Obra*: diferencia entre ingreso y gasto (Ingreso − Gasto), expresada en importe absoluto o porcentaje según la configuración visual.
  4. Agregación a nivel de empleado: se agrupan las líneas de proyecto por empleado para calcular las sumas anteriores.

---

## Visual: Selector de mes (nombre)
- **Tipo:** selector / eje temporal
- **Qué muestra:** Nombres de los meses (enero, febrero, ...).
- **Funcionalidad:** Filtra o actúa como eje temporal para analizar la distribución mensual de horas, facturación y rentabilidad. Se utiliza para ver tendencias intra-anuales.

---

## Visual: Selector de tipo de proyecto
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos o categorías de proyecto (por ejemplo: mantenimiento, desarrollo, consultoría).
- **Funcionalidad:** Filtra la análisis por categoría de proyecto, útil para comparar rendimiento y esfuerzo entre tipos de servicio o líneas de negocio.

---

## Visual: Selector de empresa / entidad
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas o entidades (si el modelo gestiona varias empresas/centros).
- **Funcionalidad:** Permite segmentar el análisis por empresa o entidad legal, útil en entornos multi-empresa para aislar resultados por unidad.

---

## Visual: Horas trabajadas por tipo de hora
- **Tipo:** gráfico (columnas apiladas o barras)
- **Qué muestra:** Distribución de las horas trabajadas agrupadas por *tipo de hora* (por ejemplo: horas facturables, no facturables, extraordinarias).
- **Funcionalidad:** Permite comparar el peso relativo de cada tipo de hora en el total de horas trabajadas; identificar sobrecarga de horas no facturables o detectar excesos de horas extraordinarias.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de horas trabajadas por tipo de hora.
- **Lógica:**
  1. Se suman las horas registradas en las líneas de proyecto por cada categoría de tipo de hora.
  2. El gráfico apila o separa las categorías para mostrar la composición del total de horas en el periodo filtrado.
  3. Posible segmentación por empleado/proyecto si se aplican filtros adicionales en la página.

---

## Visual: Tabla detallada de líneas de proyecto por empleado
- **Tipo:** tabla / matriz detallada
- **Qué muestra:** Línea a línea la información operativa y económica asociada a las imputaciones de proyecto por empleado. Incluye datos como proyecto, parte y línea de parte, fecha de la imputación, tipo de hora, horas, cliente, planta/centro, importe facturado de Mano de Obra, gasto de Mano de Obra, rentabilidad de Mano de Obra y horas trabajadas.
- **Funcionalidad:** Proporciona el nivel más granular para auditoría y análisis: permite revisar cada imputación, trazar discrepancias, validar facturación o coste por línea, y analizar la trazabilidad temporal y por proyecto de la actividad de los empleados.

### Cálculo o lógica de las medidas
- **Qué expresa:** Valores desagregados por línea de parte/proyecto.
- **Lógica:**
  1. Cada fila representa una línea de imputación (parte) asociada a un proyecto y a un empleado.
  2. *Horas trabajadas*: suma por línea según la duración registrada.
  3. *Facturación de Mano de Obra*: importe facturado asociado a la línea (tarifa × horas o importe directo).
  4. *Gasto de Mano de Obra*: coste imputado a la línea (coste hora × horas u otro criterio de coste).
  5. *Rentabilidad de Mano de Obra*: diferencia entre facturación y gasto en la propia línea.
  6. Agrupaciones y totales se calculan al nivel de empleado, proyecto o cliente según la vista/matriz configurada.

---

## Visual: Conteo de asignaciones por empleado (resumen de actividad)
- **Tipo:** indicador / tabla resumida
- **Qué muestra:** Número de asignaciones o registros asociados a cada empleado dentro del conjunto de datos mostrado.
- **Funcionalidad:** Indica el volumen de actividad o la carga operativa por empleado (número de partes o líneas asignadas), ayudando a identificar empleados con mayor número de imputaciones.

### Cálculo o lógica de la medida
- **Qué expresa:** Volumen de registros/partes imputadas por empleado.
- **Lógica:**
  1. Se contabiliza el número de líneas de imputación asociadas a cada empleado en el periodo filtrado.
  2. Si se requiere que el indicador represente empleados distintos, se utiliza un conteo distinto de empleados; si representa asignaciones, se utiliza el conteo de filas.
  3. Las agregaciones respetan los filtros de año, mes, proyecto, cliente y tipo de hora aplicados en la página.

---