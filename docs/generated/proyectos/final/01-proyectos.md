---

## Visual: Rentabilidad por cliente
- **Tipo:** gráfico (distribución/tabla por cliente)
- **Qué muestra:** *Porcentaje o valor monetario de rentabilidad* agregado por cliente, calculado a partir de los resultados de los proyectos asociados a cada cliente.
- **Funcionalidad:** permite comparar la rentabilidad de los proyectos agrupada por cliente para identificar clientes más o menos rentables. Está afectado por la selección de cliente y por los filtros de contexto del informe (1 filtro aplicado en este visual).

### Cálculo o lógica de la medida
- **Qué expresa:** rentabilidad media o agregada atribuible a los proyectos facturados a cada cliente.
- **Lógica:** 
  1. Sumar los ingresos de los proyectos asociados al cliente.  
  2. Sumar los costes/gastos atribuidos a esos proyectos.  
  3. Calcular la rentabilidad como diferencia entre ingresos y costes, y expresarla como porcentaje sobre los ingresos: Rentabilidad = (Ingresos - Gastos) / Ingresos.  
  4. Agregar según el método elegido (media ponderada por ingresos o rentabilidad agregada global).

---

## Visual: Ingresado en el periodo actual
- **Tipo:** KPI / tarjeta
- **Qué muestra:** importe total ingresado en el periodo seleccionado (periodo actual según el selector de fecha del informe).
- **Funcionalidad:** ofrece un valor de alto nivel para medir liquidez o facturación efectiva en el periodo en curso. Responde a los filtros de proyecto/cliente (1 filtro aplicado).

### Cálculo o lógica de la medida
- **Qué expresa:** efectivo o facturación reconocida en el periodo activo en la selección de fecha.
- **Lógica:** 
  1. Filtrar los registros de cobros/facturas por el periodo activo (mes/año seleccionado).  
  2. Sumar los importes marcados como ingresados.  
  3. Devolver la suma como KPI único.

---

## Visual: Rentabilidad por identificador de proyecto
- **Tipo:** tabla / gráfico (lista por Id de proyecto)
- **Qué muestra:** rentabilidad asociada a cada proyecto individual (identificado por su Id).
- **Funcionalidad:** permite analizar la rentabilidad a nivel de proyecto para priorizar acciones sobre proyectos con baja rentabilidad. El visual está condicionado por la selección de proyecto/cliente (1 filtro aplicado).

### Cálculo o lógica de la medida
- **Qué expresa:** rentabilidad del proyecto individual.
- **Lógica:** 
  1. Para cada proyecto, sumar ingresos y sumar costes.  
  2. Calcular rentabilidad = (Ingresos - Costes) / Ingresos.  
  3. Presentar el resultado por fila de proyecto.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer)
- **Qué muestra:** lista de meses por nombre para seleccionar el periodo mensual.
- **Funcionalidad:** controla el periodo temporal de las visualizaciones del informe cuando se necesita filtrar por mes. No tiene filtros adicionales aplicados en este elemento.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** lista de empleados para filtrar los datos por responsable o asignado.
- **Funcionalidad:** permite segmentar la información por empleado (p. ej., ver proyectos, ingresos o gastos asociados a un empleado concreto). No tiene filtros adicionales aplicados en este elemento.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** lista de años para establecer el contexto temporal anual del análisis.
- **Funcionalidad:** filtra todas las métricas temporales (ingresos, gastos, rentabilidad) al año seleccionado. No tiene filtros adicionales aplicados en este elemento.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** lista de clientes disponibles para segmentar el informe por cliente.
- **Funcionalidad:** al seleccionar un cliente, todas las visualizaciones se actualizan para mostrar sólo los proyectos y métricas relacionadas con ese cliente. No tiene filtros adicionales aplicados en este elemento.

---

## Visual: Ingresado en periodo anterior
- **Tipo:** KPI / tarjeta
- **Qué muestra:** importe total ingresado en el periodo inmediatamente anterior al periodo activo (p. ej., mes o año anterior según el contexto de fecha).
- **Funcionalidad:** sirve para comparar la evolución de ingresos frente al periodo previo y calcular variaciones. Responde a la selección de contexto temporal y de proyecto/cliente (1 filtro aplicado).

### Cálculo o lógica de la medida
- **Qué expresa:** ingreso efectivo en el periodo comparativo anterior.
- **Lógica:** 
  1. Determinar el periodo anterior al activo (mismo nivel granular: mes anterior si el filtro es mes; año anterior si el filtro es año).  
  2. Filtrar los registros de cobros/facturas a ese periodo.  
  3. Sumar los importes ingresados y devolver la suma.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** lista de empresas (entidades legales) para segmentar proyectos por empresa.
- **Funcionalidad:** permite analizar métricas por empresa filial o entidad responsable de los proyectos. No tiene filtros adicionales aplicados en este elemento.

---

## Visual: Selector de tipo de proyecto
- **Tipo:** selector (slicer)
- **Qué muestra:** categorías de tipo de proyecto (por ejemplo, consultoría, desarrollo, mantenimiento).
- **Funcionalidad:** filtra las visualizaciones para comparar desempeño según la tipología de proyecto. No tiene filtros adicionales aplicados en este elemento.

---

## Visual: Rentabilidad por proyecto (vista alternativa)
- **Tipo:** gráfico (dispersión o barras por Id de proyecto)
- **Qué muestra:** representación visual de rentabilidad por proyecto con posibilidad de ordenar o resaltar proyectos por rendimiento.
- **Funcionalidad:** ofrece una vista alternativa al listado para identificar outliers o proyectos con rentabilidades extremas. Está afectado por la selección de proyecto/cliente (1 filtro aplicado).

---

## Visual: Evolución de ingresos por mes y año
- **Tipo:** gráfico (serie temporal / línea o columnas)
- **Qué muestra:** evolución mensual de los ingresos, desglosada por año. Representa la tendencia de ingresos en el tiempo.
- **Funcionalidad:** permite analizar patrones estacionales, comparar años y detectar tendencias. Está filtrado por los tres elementos de contexto indicados (mes, año y la medida de ingresos usada).

### Cálculo o lógica de la medida
- **Qué expresa:** volumen de ingresos agrupado por mes dentro de cada año.
- **Lógica:** 
  1. Agrupar registros por año y nombre de mes según la escala temporal seleccionada.  
  2. Sumar los importes de ingresos para cada agrupación.  
  3. Representar la serie resultante en el eje temporal.

---

## Visual: Descripción del proyecto
- **Tipo:** tabla / lista
- **Qué muestra:** descripciones o nombre largo de cada proyecto para identificación detallada.
- **Funcionalidad:** proporciona contexto cualitativo sobre los proyectos (alcance, objetivo) y sirve como ayuda de navegación y selección para analizar métricas asociadas. No tiene filtros adicionales aplicados en este elemento.

---

## Visual: Evolución de gastos por mes y año
- **Tipo:** gráfico (serie temporal / línea o columnas)
- **Qué muestra:** evolución mensual de los gastos asociados a proyectos, desglosada por año.
- **Funcionalidad:** permite analizar la tendencia de costes a lo largo del tiempo y comparar con la evolución de ingresos para evaluar margen y rentabilidad. Está filtrado por los tres elementos de contexto indicados (mes, año y la medida de gastos usada).

### Cálculo o lógica de la medida
- **Qué expresa:** volumen de gastos agrupado por mes dentro de cada año.
- **Lógica:** 
  1. Agrupar registros de costes por año y nombre de mes según la escala temporal seleccionada.  
  2. Sumar los importes de gastos para cada agrupación.  
  3. Representar la serie resultante en el eje temporal.

---