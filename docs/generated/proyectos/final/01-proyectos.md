---

## Visual: Rentabilidad por cliente (comparativa de rentabilidades)
- **Tipo:** gráfico (comparativo)
- **Qué muestra:** *Rentabilidad de los proyectos agrupada por cliente*, permitiendo identificar qué clientes concentran proyectos con mayor o menor margen.
- **Funcionalidad:** Permite filtrar por cliente para ver la rentabilidad asociada a sus proyectos. Sirve para priorizar clientes según la contribución a la rentabilidad y detectar clientes con proyectos menos rentables.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad del proyecto como margen sobre ingresos.
- **Lógica:**
  1. Se calcula la diferencia entre *Ingresos* y *Gastos* del proyecto.
  2. Se divide esa diferencia entre los *Ingresos* del proyecto para obtener el porcentaje de rentabilidad.
  3. El valor se agrupa por cliente para mostrar promedios o totales por cliente según la configuración visual.

---

## Visual: Ingresos del periodo actual (KPI)
- **Tipo:** KPI
- **Qué muestra:** *Ingresos del proyecto en el periodo seleccionado (periodo actual)*.
- **Funcionalidad:** Indicador rápido del volumen de ingresos en el periodo de análisis. Se utiliza como referencia para comparar con periodos anteriores o con objetivos.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de ingresos reconocidos en el periodo actual seleccionado.
- **Lógica:**
  1. Sumar todas las entradas de ingresos asociadas al proyecto en el periodo activo del calendario.
  2. Aplicar filtros del informe (cliente, proyecto, año/mes, etc.) para reflejar el contexto seleccionado.

---

## Visual: Rentabilidad por proyecto (lista o tabla)
- **Tipo:** tabla / gráfico de barras por proyecto
- **Qué muestra:** *Rentabilidad individual de cada proyecto*, identificable por el identificador del proyecto.
- **Funcionalidad:** Permite ordenar y localizar los proyectos más y menos rentables. Seleccionar un proyecto actualiza el resto de visualizaciones para ver detalle de ingresos y gastos.

### Cálculo o lógica de la medida
- **Qué expresa:** Margen porcentual o absoluto por proyecto.
- **Lógica:**
  1. Calcular ingresos y gastos por proyecto.
  2. Obtener la diferencia y expresarla como porcentaje sobre ingresos o como valor absoluto según la configuración visual.

---

## Visual: Selector de mes (eje / filtro de meses)
- **Tipo:** selector (slicer) / eje temporal
- **Qué muestra:** *Meses del periodo analizado* para segmentar las visualizaciones por mes.
- **Funcionalidad:** Filtra todas las visualizaciones temporales del informe por el mes seleccionado. También actúa como eje en gráficos que muestran la evolución mensual.

---

## Visual: Selector de empleado (gestor/recursos)
- **Tipo:** selector (slicer)
- **Qué muestra:** *Listado de empleados* vinculados a proyectos (responsables, recursos).
- **Funcionalidad:** Filtra el informe para ver proyectos, ingresos, gastos y rentabilidad asociados a un empleado concreto o a un grupo de empleados.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** *Años disponibles en el calendario fiscal / analítico*.
- **Funcionalidad:** Define el contexto temporal anual para todas las medidas; permite comparar años y activar las series históricas por año en los gráficos.

---

## Visual: Selector de cliente (filtro principal)
- **Tipo:** selector (slicer)
- **Qué muestra:** *Listado de clientes* para aplicar como filtro global.
- **Funcionalidad:** Permite segmentar todo el informe por cliente, afectando listados de proyectos, rentabilidad, ingresos y gastos.

---

## Visual: Ingresos del periodo anterior (KPI)
- **Tipo:** KPI
- **Qué muestra:** *Ingresos del periodo inmediatamente anterior al seleccionado* (periodo de comparación).
- **Funcionalidad:** Proporciona la referencia temporal para comparar con el KPI de ingresos del periodo actual y calcular variaciones absolutas y porcentuales.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de ingresos del periodo anterior equivalente al periodo actual seleccionado (por ejemplo, mes anterior o mismo mes del año anterior, según contexto).
- **Lógica:**
  1. Identificar el periodo comparable al activo (periodo inmediato anterior o periodo homólogo).
  2. Sumar los ingresos del periodo identificado.
  3. Aplicar los mismos filtros contextuales que para el periodo actual.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** *Listado de empresas* (entidades legales o unidades) a las que pertenecen los proyectos.
- **Funcionalidad:** Filtra información por empresa para analizar rentabilidad e ingresos por entidad legal.

---

## Visual: Selector de tipo de proyecto
- **Tipo:** selector (slicer)
- **Qué muestra:** *Tipos o categorías de proyecto* (desarrollo, mantenimiento, consultoría, etc.).
- **Funcionalidad:** Permite segmentar el análisis por tipología de proyecto para comparar rentabilidades y volúmenes por tipo.

---

## Visual: Lista de proyectos con rentabilidad (tabla detallada)
- **Tipo:** tabla detallada
- **Qué muestra:** *Listado de proyectos con su identificador y rentabilidad asociada*, ideal para análisis granular.
- **Funcionalidad:** Facilita la selección de proyectos para análisis en profundidad; ordenable por rentabilidad, ingresos o gastos.

---

## Visual: Comparativa de rentabilidad por cliente (detalle)
- **Tipo:** gráfico / tabla de detalle
- **Qué muestra:** *Detalle de rentabilidad por cliente y por proyecto*, útil para análisis de comportamiento cliente-proyecto.
- **Funcionalidad:** Permite filtrar por cliente y profundizar en los proyectos que explican la rentabilidad consolidada del cliente.

---

## Visual: Evolución mensual de ingresos (serie temporal)
- **Tipo:** gráfico de líneas (serie temporal)
- **Qué muestra:** *Evolución de los ingresos por mes y por año*, usando una medida temporal designada (ingresos con ventana o agregación marcada como "3").
- **Funcionalidad:** Visualiza tendencias mensuales y comparación interanual. Permite identificar estacionalidad y la evolución reciente de ingresos.

### Cálculo o lógica de la medida (Ingresos ventana-3)
- **Qué expresa:** Suma agregada de ingresos en una ventana temporal de tres periodos (meses) utilizada para suavizar la serie y facilitar la lectura de tendencia.
- **Lógica:**
  1. Para cada mes, sumar los ingresos del mes y de los dos meses anteriores.
  2. Aplicar filtros de año/mes y contexto del proyecto/cliente.
  3. Mostrar la serie resultante por mes y diferenciar por año para comparación.

---

## Visual: Descripción del proyecto (texto / tarjeta)
- **Tipo:** tarjeta / campo de texto
- **Qué muestra:** *Descripción textual del proyecto* (objetivo, alcance, notas relevantes).
- **Funcionalidad:** Proporciona contexto cualitativo al seleccionar un proyecto; se utiliza como apoyo para interpretar métricas cuantitativas.

---

## Visual: Evolución mensual de gastos (serie temporal)
- **Tipo:** gráfico de líneas (serie temporal)
- **Qué muestra:** *Evolución de los gastos por mes y por año*, usando la medida de gastos con ventana o agregación marcada como "3".
- **Funcionalidad:** Complementa la evolución de ingresos para analizar la dinámica de coste y su impacto en la rentabilidad.

### Cálculo o lógica de la medida (Gastos ventana-3)
- **Qué expresa:** Suma agregada de gastos en una ventana temporal de tres periodos (meses) para suavizar fluctuaciones y comparar con la serie de ingresos.
- **Lógica:**
  1. Para cada mes, sumar los gastos del mes y de los dos meses anteriores.
  2. Mantener los mismos filtros temporales y contextuales que para la serie de ingresos.
  3. Representar la evolución por mes y año para facilitar comparativas y detección de tendencias.

---

Notas generales sobre interactividad y filtros
- Los *selectores* (cliente, empresa, empleado, tipo de proyecto, año y mes) son filtros globales que condicionan todas las visualizaciones del tablero.
- Las *tablas y gráficos de rentabilidad* actúan como puntos de entrada para analizar proyectos concretos; seleccionar una fila o barra hace que los KPI (ingresos actuales, ingresos anteriores) y las series temporales muestren el contexto filtrado por ese proyecto.
- No hay definiciones DAX públicas en el modelo; las lógicas descritas están deducidas funcionalmente a partir de los nombres de las medidas y del propósito analítico de cada visual.