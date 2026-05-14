Esta página ofrece una vista detallada y filtrable de los proyectos, sus métricas económicas y de tiempo, y la capacidad de segmentar por año, mes, cliente, empresa, empleado y tipo de proyecto. Las visualizaciones permiten tanto análisis agregados (por mes o estado) como inspección línea a línea de cada proyecto.

---

## Visual: Selector de tipo de proyecto
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de tipos de proyecto presentes en el conjunto de datos (por ejemplo: desarrollo, consultoría, mantenimiento).
- **Funcionalidad:** Permite filtrar el resto de visualizaciones de la página por el *tipo de proyecto*. Facilita comparar métricas sólo para tipos específicos o combinar varios tipos en la selección.

---

## Visual: Selector de empresa
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Listado de empresas implicadas en los proyectos.
- **Funcionalidad:** Filtra todas las visualizaciones para acotar el análisis a proyectos asociados a una o varias empresas concretas.

---

## Visual: Encabezado — Descripción del proyecto
- **Tipo:** *tarjeta / texto contextual*
- **Qué muestra:** La descripción o nombre del proyecto seleccionado.
- **Funcionalidad:** Actúa como referencia contextual al trabajar con un proyecto concreto; al seleccionar un proyecto en la tabla detallada, esta visualización muestra su descripción completa para facilitar la identificación.

---

## Visual: Selector de cliente
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Listado de clientes vinculados a los proyectos.
- **Funcionalidad:** Permite segmentar el informe por cliente para analizar solo los proyectos y métricas asociados a ese cliente.

---

## Visual: Evolución mensual de ingresos y gastos
- **Tipo:** *gráfico (líneas o columnas comparadas por mes)*
- **Qué muestra:** La evolución mensual de *ingresos del proyecto* y *gastos del proyecto* ordenada por mes del calendario.
- **Funcionalidad:** Facilita la comparación temporal entre ingresos y gastos, detección de tendencias estacionales y análisis de meses con mayor o menor rentabilidad.

### Cálculo o lógica de la medida
- **Qué expresa:**
  - *Ingresos del proyecto*: importe total facturado imputable a los proyectos en el periodo.
  - *Gastos del proyecto*: coste total imputado a los proyectos en el periodo.
- **Lógica:**
  1. Se suman todas las facturaciones asociadas a proyectos por mes.
  2. Se suman todos los costes asociados a proyectos por mes.
  3. El eje temporal se ordena por el mes del calendario para mostrar la serie cronológica.

---

## Visual: Selector de mes
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Nombres de los meses disponibles en el calendario.
- **Funcionalidad:** Permite filtrar el resto de visualizaciones para centrarse en un mes concreto o en un conjunto de meses, afectando la vista temporal y las métricas agregadas.

---

## Visual: Tabla detallada de proyectos
- **Tipo:** *tabla / matriz*
- **Qué muestra:** Fila por proyecto con las siguientes columnas clave:
  - Identificador y descripción del proyecto.
  - Origen del proyecto.
  - Tipo de parte y tipo de persona asociada al parte.
  - Fecha del parte.
  - Tipo de proyecto.
  - Responsable o empleado asignado.
  - Cliente asociado.
  - Ingresos del proyecto.
  - Gastos del proyecto.
  - Rentabilidad del proyecto.
  - Horas trabajadas totales.
- **Funcionalidad:** Vista central para inspección detallada y análisis operativo. Permite ordenar, buscar y seleccionar proyectos para filtrar el resto de visualizaciones. Es la referencia para auditoría y revisión línea a línea de métricas por proyecto.

### Cálculo o lógica de las medidas
- **Rentabilidad del proyecto**
  - **Qué expresa:** Porcentaje de margen económico del proyecto sobre la facturación.
  - **Lógica:** (Ingresos del proyecto − Gastos del proyecto) ÷ Ingresos del proyecto. Se presenta como porcentaje; si los ingresos son cero, se debe manejar división por cero (resultado nulo o 0 según la implementación).
- **Horas trabajadas**
  - **Qué expresa:** Suma de horas imputadas al proyecto por todos los empleados o partes.
  - **Lógica:** Suma acumulada de registros de tiempo asociados al proyecto en el periodo seleccionado.

---

## Visual: Distribución por estado de proyecto (recuento)
- **Tipo:** *gráfico (barras o donut)*
- **Qué muestra:** Número de proyectos distribuidos por *estado* (por ejemplo: activo, cerrado, en pausa).
- **Funcionalidad:** Permite visualizar la composición del portfolio por estado y detectar concentraciones o cuellos de botella operativos. Al seleccionar un segmento, filtra la tabla y las métricas al grupo de proyectos en ese estado.

### Cálculo o lógica de la medida
- **Recuento de proyectos**
  - **Qué expresa:** Número de proyectos válidos en cada estado.
  - **Lógica:** Conteo de identificadores de proyecto no nulos agrupado por estado del proyecto.

---

## Visual: Selector de año
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Años disponibles en el calendario de datos.
- **Funcionalidad:** Filtra todo el informe por año fiscal o calendario, controlando la ventana temporal de análisis para las métricas (ingresos, gastos, horas y rentabilidad).

---

## Visual: Selector de empleado
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Listado de empleados responsables o implicados en los proyectos.
- **Funcionalidad:** Permite filtrar métricas y la tabla detallada por empleado, útil para análisis de carga de trabajo, productividad (horas) y rendimiento económico de proyectos por responsable.