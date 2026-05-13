### Descripción general
Esta página muestra el detalle operativo y económico de cada proyecto, permite filtrar por dimensión temporal (año/mes), por cliente, empresa o empleado, y presenta tanto un listado detallado como indicadores agregados por estado y tendencia mensual de ingresos y gastos. Su objetivo es facilitar el análisis de rentabilidad y seguimiento operativo de proyectos a nivel individual y agregado.

---

## Visual: Tipo de proyecto
- **Tipo:** selector / filtro visual
- **Qué muestra:** Lista de los tipos de proyecto disponibles (categoría que clasifica cada proyecto).
- **Funcionalidad:** Permite filtrar el resto de visualizaciones de la página por la categoría del proyecto para analizar únicamente los proyectos de un determinado tipo.

---

## Visual: Empresa
- **Tipo:** selector / filtro visual
- **Qué muestra:** Nombre de la empresa vinculada a los proyectos.
- **Funcionalidad:** Filtra los proyectos mostrados en la página para centrarse en los proyectos asociados a una empresa concreta.

---

## Visual: Descripción del proyecto
- **Tipo:** texto / campo descriptivo en listado
- **Qué muestra:** Texto descriptivo o título del proyecto que resume en una línea el alcance o denominación del mismo.
- **Funcionalidad:** Permite identificar rápidamente cada proyecto dentro del listado detallado; actúa como campo informativo en la tabla de detalle.

---

## Visual: Cliente
- **Tipo:** selector / filtro visual
- **Qué muestra:** Nombre del cliente asociado al proyecto.
- **Funcionalidad:** Filtra la vista para mostrar únicamente proyectos vinculados al cliente seleccionado, útil para análisis por cartera de clientes.

---

## Visual: Ingresos y gastos por mes
- **Tipo:** gráfico (serie temporal: barras o líneas combinadas)
- **Qué muestra:** Evolución mensual de *Ingresos* y *Gastos* asociados a los proyectos, con el eje X por mes.
- **Funcionalidad:** Permite comparar la tendencia mensual de ingresos frente a gastos, detectar picos estacionales o desajustes de coste vs. facturación y evaluar la evolución temporal de la actividad proyectual.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma mensual de ingresos y suma mensual de gastos para los proyectos que cumplen los filtros seleccionados.
- **Lógica:**
  1. Agrupar datos por mes (ordenados por nombre de mes según calendario).
  2. Calcular la suma de los importes clasificados como ingresos.
  3. Calcular la suma de los importes clasificados como gastos.
  4. Representar ambas series sobre el mismo eje temporal para facilitar comparación.

---

## Visual: Selector de mes
- **Tipo:** selector / filtro visual
- **Qué muestra:** Nombre del mes (listado de meses del calendario).
- **Funcionalidad:** Permite filtrar la página por mes concreto, acotando la vista temporal para análisis puntual. También actúa como dimensión en los gráficos de tendencia.

---

## Visual: Listado detallado de proyectos
- **Tipo:** tabla detallada
- **Qué muestra:** Fila por proyecto con los siguientes campos principales: *Identificador del proyecto*, *Descripción del proyecto*, *Origen del proyecto*, *Tipo de parte (persona)*, *Identificador de la parte*, *Fecha de la parte*, *Tipo de proyecto*, *Empleado responsable*, *Identificador de cliente*, *Ingresos del proyecto*, *Gastos del proyecto*, *Rentabilidad del proyecto* y *Horas trabajadas*.
- **Funcionalidad:** Sirve como vista operativa principal para revisar todas las dimensiones y métricas relevantes de cada proyecto. Permite ordenar y explorar proyectos individualmente, identificar desviaciones económicas y consultar datos fuente (fechas, partes y responsables).

### Cálculo o lógica de las medidas mostradas
- **Ingresos del proyecto**
  - **Qué expresa:** Total de ingresos imputados al proyecto en el periodo y filtros aplicados.
  - **Lógica:** Suma de todas las partidas registradas como ingresos asociadas al identificador del proyecto.
- **Gastos del proyecto**
  - **Qué expresa:** Total de costes imputados al proyecto en el periodo y filtros aplicados.
  - **Lógica:** Suma de todas las partidas registradas como gastos asociadas al identificador del proyecto.
- **Rentabilidad del proyecto**
  - **Qué expresa:** Margen económico del proyecto expresado como porcentaje.
  - **Lógica:** (Ingresos del proyecto − Gastos del proyecto) / Ingresos del proyecto. Se muestra en porcentaje para comparar eficiencia entre proyectos.
- **Horas trabajadas**
  - **Qué expresa:** Total de horas imputadas al proyecto por los empleados.
  - **Lógica:** Suma de las horas registradas en partes o registros de tiempo asociados al proyecto.

---

## Visual: Distribución por estado de proyecto
- **Tipo:** gráfico (gráfico de barras o de pastel)
- **Qué muestra:** Conteo de proyectos agrupado por *estado* (por ejemplo: activo, cerrado, parado).
- **Funcionalidad:** Permite ver la composición del portfolio por estado operativo y detectar la cantidad de proyectos en cada fase del ciclo de vida. Es útil para monitorizar carga de trabajo y detectar acumulación en estados no deseados.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de proyectos válidos por cada estado.
- **Lógica:**
  1. Filtrar proyectos no nulos y válidos.
  2. Agrupar por estado de proyecto.
  3. Contar los identificadores de proyecto por grupo.

---

## Visual: Año (selector)
- **Tipo:** selector / filtro visual
- **Qué muestra:** Año del calendario (dimensión temporal).
- **Funcionalidad:** Filtra todas las visualizaciones por año fiscal o natural seleccionado; permite comparar años distintos cambiando el contexto temporal del informe.

---

## Visual: Empleado
- **Tipo:** selector / filtro visual
- **Qué muestra:** Nombre del empleado responsable o asignado a partes de proyecto.
- **Funcionalidad:** Permite filtrar proyectos y métricas por empleado para analizar productividad, horas imputadas y contribución a ingresos/gastos a nivel individual.