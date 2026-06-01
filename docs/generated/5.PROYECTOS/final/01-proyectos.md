## Página: PROYECTOS

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar el resto del informe.
- **Funcionalidad:** Permite seleccionar uno o varios clientes para acotar todos los visuales de la página. *Este selector tiene 1 filtro aplicado*.

---

## Visual: Rentabilidad del proyecto (por cliente)
- **Tipo:** gráfico / tarjeta agrupada
- **Qué muestra:** Rentabilidad asociada a proyectos, desglosada por cliente.
- **Funcionalidad:** Permite analizar qué clientes aportan proyectos con mayor o menor rentabilidad. Sirve para identificar clientes prioritarios según margen por proyecto. *Este visual tiene 1 filtro aplicado*.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad del proyecto como margen relativo entre ingresos y costes.
- **Lógica:**
  1. Sumar los ingresos atribuibles al proyecto.
  2. Sumar los costes o gastos asociados al proyecto.
  3. Calcular (Ingresos − Gastos) / Ingresos para obtener porcentaje de rentabilidad.
  4. Mostrar por proyecto y permitir segmentación por cliente.

---

## Visual: Ingresos actuales del proyecto
- **Tipo:** KPI / métrica numérica
- **Qué muestra:** Importe de ingresos registrados en el periodo actual para el proyecto seleccionado.
- **Funcionalidad:** Mide el rendimiento de ventas/ingresos en el periodo vigente y sirve como referencia frente al periodo anterior. *Este visual tiene 1 filtro aplicado*.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de ingresos imputables al proyecto en el periodo en curso.
- **Lógica:**
  1. Agregar todas las facturaciones o partidas de ingresos con fecha dentro del periodo actual.
  2. Aplicar filtros de cliente/proyecto/empresa según selección.
  3. Presentar el importe agregado como KPI.

---

## Visual: Identificador del proyecto (lista/tabla)
- **Tipo:** tabla / lista
- **Qué muestra:** Identificadores de proyectos disponibles en el conjunto de datos.
- **Funcionalidad:** Permite seleccionar proyectos concretos para filtrar y comparar su rentabilidad u otras métricas. *Este visual tiene 1 filtro aplicado*.

---

## Visual: Eje mensual — Mes
- **Tipo:** selector / eje de tiempo
- **Qué muestra:** Nombres de los meses para uso como filtro o eje temporal.
- **Funcionalidad:** Se utiliza para segmentar temporalmente ingresos y gastos por mes. Interactúa con gráficos de evolución mensual y permite seleccionar meses concretos.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados para filtrar datos por responsable o imputación de horas/proyectos.
- **Funcionalidad:** Filtra la información de proyectos por responsable, útil para analizar productividad o costes por empleado. *No tiene filtros adicionales aplicados*.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario de datos.
- **Funcionalidad:** Filtra todos los visuales por año fiscal o natural seleccionado, permitiendo comparar periodos anuales. *No tiene filtros adicionales aplicados*.

---

## Visual: Selector de cliente (lista secundaria)
- **Tipo:** visual / lista
- **Qué muestra:** Segundo acceso a la lista de clientes para segmentación.
- **Funcionalidad:** Ofrece una alternativa de filtrado por cliente que puede tener comportamiento cruzado con otros selectores de la página. *No tiene filtros adicionales aplicados*.

---

## Visual: Ingresos periodo anterior del proyecto
- **Tipo:** KPI / métrica comparativa
- **Qué muestra:** Ingresos del proyecto en el periodo inmediatamente anterior al actual.
- **Funcionalidad:** Sirve para comparar el desempeño del periodo actual frente al anterior y calcular variaciones. *Este visual tiene 1 filtro aplicado*.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de ingresos en el periodo inmediatamente anterior al seleccionado.
- **Lógica:**
  1. Identificar el periodo anterior respecto al contexto temporal activo.
  2. Agregar ingresos con fechas dentro de ese periodo.
  3. Aplicar los mismos filtros de proyecto/cliente/empresa que el periodo actual para comparabilidad.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o sociedades del grupo disponibles para filtrar datos.
- **Funcionalidad:** Permite segmentar información por empresa legal, útil en informes consolidados o multi-entidad. *No tiene filtros adicionales aplicados*.

---

## Visual: Tipo de proyecto (categoría)
- **Tipo:** selector / gráfico de categoría
- **Qué muestra:** Clasificación de proyectos por tipo (por ejemplo consultoría, desarrollo, mantenimiento).
- **Funcionalidad:** Permite comparar métricas (ingresos, gastos, rentabilidad) por tipo de proyecto y filtrar la página por esa dimensión. *No tiene filtros adicionales aplicados*.

---

## Visual: Identificador del proyecto vs Rentabilidad (detalle)
- **Tipo:** gráfico de barras / tabla de detalle
- **Qué muestra:** Lista de proyectos con su rentabilidad asociada, ordenable por valor.
- **Funcionalidad:** Facilita localizar proyectos rentables o deficitarios a nivel de ID de proyecto. Ideal para priorizar acciones de mejora o cierre. *Este visual tiene 1 filtro aplicado*.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad por proyecto en forma absoluta o porcentual.
- **Lógica:**
  1. Calcular ingresos y costes por proyecto.
  2. Derivar la rentabilidad como diferencia o porcentaje respecto a ingresos.
  3. Presentar por ID de proyecto y permitir orden/filtrado.

---

## Visual: Rentabilidad del proyecto (por cliente) — duplicado de análisis
- **Tipo:** gráfico / tarjeta agrupada
- **Qué muestra:** Rentabilidad por proyecto agrupada por cliente (segundo visual similar para otro contexto de filtro).
- **Funcionalidad:** Ofrece otra perspectiva o ubicación del mismo análisis de rentabilidad, posiblemente con diferente interacción o jerarquía. *Este visual tiene 1 filtro aplicado*.

---

## Visual: Evolución mensual de ingresos (por mes y año)
- **Tipo:** gráfico de líneas / columnas
- **Qué muestra:** Ingresos por mes y año, usando una medida que corresponde a ingresos en ventana de tres periodos.
- **Funcionalidad:** Visualiza la tendencia temporal de ingresos desglosada por mes y año. Permite comparar meses entre años y observar la contribución de los últimos 3 periodos. *Este visual tiene 3 filtros aplicados*.

### Cálculo o lógica de la medida
- **Qué expresa:** Ingresos agregados en una ventana móvil de tres periodos (por ejemplo, 3 meses).
- **Lógica:**
  1. Para cada punto temporal (mes/año) sumar los ingresos del mes y de los dos meses anteriores.
  2. Si no existen datos anteriores completos, sumar los existentes en la ventana disponible.
  3. Respetar filtros de proyecto/cliente/empresa aplicados en la página.

---

## Visual: Descripción del proyecto
- **Tipo:** tabla / tarjeta textual
- **Qué muestra:** Texto descriptivo o nombre extendido del proyecto seleccionado.
- **Funcionalidad:** Proporciona contexto cualitativo sobre el proyecto (alcance, objetivo, notas) y sirve para identificar fácilmente el proyecto en análisis y presentaciones. *No tiene filtros adicionales aplicados*.

---

## Visual: Evolución mensual de gastos (por mes y año)
- **Tipo:** gráfico de líneas / columnas
- **Qué muestra:** Gastos por mes y año, usando una medida que corresponde a gastos en ventana de tres periodos.
- **Funcionalidad:** Permite analizar la tendencia de costes y compararla con la evolución de ingresos para evaluar presión sobre la rentabilidad. *Este visual tiene 3 filtros aplicados*.

### Cálculo o lógica de la medida
- **Qué expresa:** Gastos agregados en una ventana móvil de tres periodos (por ejemplo, 3 meses).
- **Lógica:**
  1. Para cada mes/año sumar los gastos del mes y de los dos meses anteriores.
  2. Asegurar coherencia temporal con la serie de ingresos para permitir comparativas.
  3. Aplicar filtros de proyecto/cliente/empresa según selección.

---