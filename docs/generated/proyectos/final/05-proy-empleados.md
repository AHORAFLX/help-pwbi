---

## Visual: Selector de año
- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de años del calendario fiscal/contable disponible en el modelo.  
- **Funcionalidad:** Filtra el informe por año, afectando a todas las visualizaciones que muestren métricas temporales (ingresos, costes, horas, rentabilidades). Permite comparar periodos seleccionando un único año o varios años simultáneamente.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de empleados disponibles en el proyecto/empresa.  
- **Funcionalidad:** Permite filtrar el informe por uno o varios empleados para ver sus proyectos, horas, ingresos, costes y rentabilidad asociados. Uso típico: focalizar el análisis en un empleado concreto o comparar varios.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de clientes asociados a los proyectos.  
- **Funcionalidad:** Filtra el informe por cliente, mostrando únicamente proyectos, partes y líneas vinculadas a ese cliente. Es útil para análisis por cuenta y para aislar la contribución de un cliente a ingresos y rentabilidad.

---

## Visual: Selector de proyecto
- **Tipo:** selector (slicer)  
- **Qué muestra:** Listado de proyectos por descripción.  
- **Funcionalidad:** Filtra el resto del informe para centrarse en uno o varios proyectos concretos, facilitando el análisis de esfuerzos, coste/ingreso y rentabilidad a nivel de proyecto.

---

## Visual: Resumen por empleado (totales de mano de obra)
- **Tipo:** gráfico (tabla/matriz)  
- **Qué muestra:** Agregados por empleado que incluyen número de proyectos (contador/total de líneas de proyectos por empleado), facturación por mano de obra, coste de mano de obra y rentabilidad de mano de obra.  
- **Funcionalidad:** Proporciona una visión compacta del rendimiento económico por empleado; permite ordenar por cualquiera de las columnas para identificar empleados con mayor facturación, mayor coste o mayor rentabilidad. Al seleccionar una fila de empleado actúa como filtro para las demás visualizaciones.

### Cálculo o lógica de la medida
- **Qué expresa:**  
  - *Facturación de mano de obra:* importe total facturado asociado a las horas/servicios imputados al empleado.  
  - *Coste de mano de obra:* coste incurrido por las horas del empleado (sueldos, cargas asociadas imputadas).  
  - *Rentabilidad de mano de obra:* diferencia entre facturación y coste de mano de obra.  
- **Lógica:**  
  1. Sumar los importes facturados imputables a mano de obra por empleado.  
  2. Sumar los costes imputados a mano de obra por empleado.  
  3. Calcular la rentabilidad como *facturación de mano de obra menos coste de mano de obra*.  
  4. Contabilizar número de proyectos o líneas asociadas al empleado como indicador de carga/actividad.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer)  
- **Qué muestra:** Nombres de mes (ordenados por calendario).  
- **Funcionalidad:** Filtra el informe por mes o por rango de meses, útil para análisis estacional y para comparar meses concretos dentro del año seleccionado.

---

## Visual: Selector de tipo de proyecto
- **Tipo:** selector (slicer)  
- **Qué muestra:** Categorías o tipos de proyecto (ej. mantenimiento, implantación, consultoría, etc.).  
- **Funcionalidad:** Filtra los proyectos mostrados en el informe por su tipología, permitiendo evaluar la distribución de horas, costes e ingresos por tipo de proyecto.

---

## Visual: Selector de empresa / entidad
- **Tipo:** selector (slicer)  
- **Qué muestra:** Empresas o entidades (matrices/plantas/filiales) relacionadas con los proyectos.  
- **Funcionalidad:** Permite segmentar el análisis por empresa o planta, útil en entornos multientidad para ver resultados por razón social o localización.

---

## Visual: Horas trabajadas por tipo de hora
- **Tipo:** gráfico  
- **Qué muestra:** Distribución de las horas trabajadas agrupadas por tipo de hora (por ejemplo: facturable, no facturable, formación, interna). Se presenta como barras o columnas que muestran la suma total de horas por categoría.  
- **Funcionalidad:** Permite analizar la composición de las horas por tipo, identificar proporciones de horas facturables frente a no facturables y priorizar acciones para aumentar la productividad facturable. Al seleccionar una categoría filtra el resto del informe para ver su impacto en ingresos y coste.

### Cálculo o lógica de la medida
- **Qué expresa:** *Horas trabajadas totales* por tipo de hora.  
- **Lógica:**  
  1. Agregar las horas registradas en las líneas de proyecto por categoría de tipo de hora.  
  2. Mostrar la suma por cada categoría para comparar aportación relativa y absoluta.

---

## Visual: Detalle de partes y líneas por empleado
- **Tipo:** gráfico (tabla/matriz detallada)  
- **Qué muestra:** Lista detallada de las líneas de parte por empleado con información asociada: proyecto, descripción de proyecto, identificador de parte y línea, descripción de línea, fecha de la línea, tipo de hora, horas imputadas, cliente, planta, importe facturado de mano de obra, coste de mano de obra y rentabilidad de mano de obra.  
- **Funcionalidad:** Proporciona el desglose operativo y contable a nivel de línea de parte. Es la visualización de mayor granularidad del informe y se utiliza para auditoría, análisis de costes por parte, exportación de datos y localización de incidencias (por ejemplo, líneas con rentabilidad negativa). Seleccionar una fila filtra y condiciona las demás visualizaciones del informe.

### Cálculo o lógica de la medida
- **Qué expresa:**  
  - *Importe facturado de mano de obra:* importe facturado imputado a la línea.  
  - *Coste de mano de obra:* coste asociado a las horas de la línea.  
  - *Rentabilidad de mano de obra:* diferencia entre importe facturado y coste en la misma línea.  
  - *Horas imputadas:* horas registradas en la línea.  
- **Lógica:**  
  1. Para cada línea, sumar/mostrar los importes y horas tal como están registradas en el sistema fuente.  
  2. Calcular rentabilidad a nivel de línea como *facturado menos coste*.  
  3. Permitir ordenación y filtrado por columnas (fecha, proyecto, empleado, cliente, rentabilidad) para análisis ad hoc.

---