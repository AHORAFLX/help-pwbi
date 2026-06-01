## Página: PROY. DETALLE PROYECTOS

## Visual: Selector de tipo de proyecto
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de los **tipos de proyecto** disponibles (categorías que clasifican los proyectos).
- **Funcionalidad:** Permite filtrar todas las visualizaciones de la página por el tipo de proyecto seleccionado, facilitando el análisis por categoría de proyecto.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de las **empresas** relacionadas con los proyectos.
- **Funcionalidad:** Filtra el contenido del informe para mostrar únicamente los proyectos y datos asociados a la empresa seleccionada.

---

## Visual: Selector de proyecto (descripción)
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** **Descripción o nombre del proyecto** para identificar y seleccionar proyectos concretos.
- **Funcionalidad:** Sirve para centrar el análisis en un proyecto específico; al seleccionar una descripción se actualizan el resto de visualizaciones con los datos del proyecto elegido.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de **clientes** vinculados a los proyectos.
- **Funcionalidad:** Filtra los proyectos por cliente, permitiendo analizar ingresos, gastos y detalles de proyectos asociados a un cliente concreto.

---

## Visual: Ingresos y gastos por mes
- **Tipo:** gráfico (serie temporal / columnas o líneas)
- **Qué muestra:** Evolución **mensual de ingresos y gastos** asociados a los proyectos durante el periodo seleccionado.
- **Funcionalidad:** Permite comparar la tendencia de ingresos frente a gastos mes a mes para identificar estacionalidad, picos o desviaciones en la cuenta de resultados del proyecto.

### Cálculo o lógica de las medidas
- **Qué expresa:**  
  - *Ingresos imputados al proyecto*: importe total facturado o reconocido como ingreso para el periodo.  
  - *Gastos imputados al proyecto*: coste total asignado al proyecto para el periodo.
- **Lógica:**  
  1. Suma de los importes de ingresos asociados a cada mes para los proyectos filtrados.  
  2. Suma de los importes de gastos asociados a cada mes para los proyectos filtrados.  
  3. Representación conjunta por mes para facilitar la comparación visual.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer) / eje temporal
- **Qué muestra:** **Nombre del mes** (ordenado por calendario).
- **Funcionalidad:** Permite filtrar el informe por mes concreto o navegar la serie temporal para ver métricas mensuales específicas.

---

## Visual: Tabla detallada de partes y proyectos
- **Tipo:** tabla detallada
- **Qué muestra:** Línea por línea, los **registros de partes o movimientos** asociados a proyectos. Columnas principales visibles: identificador y descripción del proyecto, origen del registro, tipo de parte, identificador de la parte, fecha del parte, empleado responsable, cliente asociado, ingresos del parte, gastos del parte, horas trabajadas y rentabilidad atribuida al proyecto.
- **Funcionalidad:** Proporciona un nivel de detalle transaccional para auditar, revisar y exportar la información de cada parte del proyecto. Permite ordenar y filtrar por columnas para análisis detallado de costes, ingresos, recursos y fechas.

### Cálculo o lógica relevante
- **Qué expresa:**  
  - *Horas trabajadas totales*: suma de horas imputadas a las partes del proyecto.  
  - *Rentabilidad del proyecto*: medida que sintetiza cuánto margen dejan los ingresos después de cubrir los gastos del proyecto.
- **Lógica:**  
  1. Horas: suma acumulada de las horas registradas en los partes del proyecto dentro del filtro aplicado.  
  2. Rentabilidad: cálculo sobre la base de ingresos y gastos imputados al proyecto; típicamente se presenta como diferencia absoluta (Ingresos − Gastos) y/o como porcentaje respecto a los ingresos ((Ingresos − Gastos) / Ingresos × 100) para evaluar margen.

---

## Visual: Distribución de proyectos por estado (con conteo)
- **Tipo:** gráfico (barra o donut)
- **Qué muestra:** **Estados de los proyectos** (p. ej. activo, cerrado, en espera) y el **número de proyectos** en cada estado.
- **Funcionalidad:** Permite conocer la distribución operativa de los proyectos y cuantificar cuántos proyectos están en cada fase de ciclo de vida. Sirve para priorizar seguimiento o identificar cuellos de botella.

### Cálculo o lógica de la medida de conteo
- **Qué expresa:** Número de proyectos distintos presentes en el conjunto de datos filtrado.
- **Lógica:** Recuento no nulo de identificadores de proyecto; cada proyecto se cuenta una vez por su presencia en el conjunto filtrado.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** **Años** presentes en el calendario de datos.
- **Funcionalidad:** Filtra todas las visualizaciones por año fiscal o año natural seleccionado para comparar periodos anuales o limitar el análisis a un año concreto.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de **empleados** imputados a partes de proyectos.
- **Funcionalidad:** Permite filtrar los datos para ver solo las contribuciones, horas y costes asociados a un empleado concreto, útil para análisis de rendimiento y gestión de recursos.

---