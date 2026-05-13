## PROY. DETALLE PROYECTOS

## Visual: Tipo de proyecto
- **Tipo:** selector / segmentador
- **Qué muestra:** Lista de los *tipos de proyecto* existentes (clasificación funcional de los proyectos).
- **Funcionalidad:** Permite filtrar el resto de la página por el tipo de proyecto seleccionado para analizar sólo los proyectos de esa categoría o comparar categorías entre sí.

## Visual: Empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombre de la *empresa* asociada a los proyectos.
- **Funcionalidad:** Filtra la vista de detalle de proyectos por empresa, facilitando análisis por cliente corporativo o por entidad interna que gestiona los proyectos.

## Visual: Descripción del proyecto
- **Tipo:** tarjeta / campo de texto en tabla
- **Qué muestra:** Texto con la *descripción del proyecto*, resumen o denominación extendida.
- **Funcionalidad:** Proporciona contexto narrativo del proyecto seleccionado en la página; se usa como referencia para identificar rápidamente el alcance o el objetivo del proyecto cuando se selecciona en la tabla de detalle.

## Visual: Cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombre del *cliente* final asociado al proyecto.
- **Funcionalidad:** Filtra los proyectos por cliente para centrarse en la cartera, la facturación y la rentabilidad por cliente.

## Visual: Ingresos y gastos por mes
- **Tipo:** gráfico combinado (líneas/columnas) por mes
- **Qué muestra:** Evolución mensual de *ingresos* y *gastos* del conjunto de proyectos (serie de ingresos y serie de gastos por nombre de mes).
- **Funcionalidad:** Permite comparar la tendencia temporal de ingresos frente a gastos, identificar meses de mayor beneficio o pérdida y detectar estacionalidad en la facturación o en el consumo de costes.
### Cálculo o lógica de la medida
- **Qué expresa:** Totales mensuales de *ingresos* y *gastos* imputados a cada mes del calendario.
- **Lógica:**
  1. Agrupar las transacciones o imputaciones por el mes correspondiente del calendario.
  2. Sumar las cuantías clasificadas como *ingresos* para obtener la serie de ingresos mensuales.
  3. Sumar las cuantías clasificadas como *gastos* para obtener la serie de gastos mensuales.
  4. Representar ambas series en el mismo eje temporal para facilitar la comparación directa.

## Visual: Mes (selector)
- **Tipo:** selector (slicer / eje temporal)
- **Qué muestra:** Lista de *meses* del calendario (nombre del mes) en orden diseñado para navegación temporal.
- **Funcionalidad:** Filtra todas las visualizaciones de la página al mes o rango de meses seleccionado; también se utiliza como eje temporal en gráficos para ordenar correctamente las series mensuales.

## Visual: Tabla de detalle de proyectos
- **Tipo:** tabla / matriz detallada
- **Qué muestra:** Fila por proyecto con columnas clave: identificación y descripción del proyecto, origen, tipo de parte, persona responsable, fecha de parte, cliente, *ingresos*, *gastos*, *rentabilidad del proyecto* y *horas trabajadas*.
- **Funcionalidad:** Vista principal para análisis granular. Permite ordenar, buscar y seleccionar proyectos para ver su detalle y para aplicar como filtro al resto de visualizaciones. Sirve para auditoría y para identificar proyectos con desviaciones en costes, horas o rentabilidad.
### Cálculo o lógica de la medida
- **Qué expresa:** Métricas económicas y de esfuerzo por proyecto (ingresos, gastos, rentabilidad, horas agregadas).
- **Lógica:**
  1. *Ingresos del proyecto*: suma de las líneas de facturación asociadas al proyecto.
  2. *Gastos del proyecto*: suma de costes directos e imputados asociados al proyecto.
  3. *Horas trabajadas*: suma de las horas registradas asignadas al proyecto.
  4. *Rentabilidad del proyecto*:
     - Calcular margen = *Ingresos* − *Gastos*.
     - Si *Ingresos* ≠ 0, *Rentabilidad (%)* = (margen / *Ingresos*) × 100; en caso contrario dejar en blanco o 0 para evitar división por cero.
  5. *Coste/hora* (si procede): dividir *Gastos* entre *Horas trabajadas* cuando las horas > 0.

## Visual: Estado de proyectos
- **Tipo:** gráfico de barras / donut (distribución)
- **Qué muestra:** Número de proyectos por *estado* (por ejemplo: activo, cerrado, en pausa), con el recuento total por cada categoría.
- **Funcionalidad:** Permite visualizar la composición del portfolio por estado operativo, detectar concentración de proyectos abiertos o pendientes y sirve como filtro para aislar proyectos en un estado concreto.
### Cálculo o lógica de la medida
- **Qué expresa:** Recuento de proyectos válidos por estado.
- **Lógica:**
  1. Contabilizar los proyectos con identificador no nulo.
  2. Agrupar por estado y mostrar el conteo por categoría.
  3. El total reflejado corresponde a la suma de proyectos activos en el contexto de filtro aplicado (año, empresa, cliente, etc.).

## Visual: Año (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Valores de *año* disponibles en el calendario.
- **Funcionalidad:** Filtra la página por año fiscal o calendario seleccionado para comparar periodos anuales o para restringir las series temporales a un ejercicio concreto.

## Visual: Empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *empleados* (responsables o recursos) asociados a imputaciones de horas o partes de trabajo.
- **Funcionalidad:** Filtra proyectos y métricas por empleado para analizar carga de trabajo, contribución a ingresos/gastos y eficiencia por recurso.