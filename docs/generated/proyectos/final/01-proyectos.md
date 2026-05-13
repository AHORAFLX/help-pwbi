## Visual: Rentabilidad por cliente
- **Tipo:** gráfico (comparativo) y selector implícito
- **Qué muestra:** Rentabilidad agregada por cliente, permitiendo comparar la rentabilidad relativa entre clientes.
- **Funcionalidad:** Permite identificar qué clientes aportan mayor margen sobre los proyectos asociados. Este visual también actúa como filtro para el resto de la página cuando se selecciona un cliente (tiene filtros configurados).

### Cálculo o lógica de la medida
- **Qué expresa:** Porcentaje de rentabilidad asociado a los proyectos de cada cliente.
- **Lógica:**
  1. Suma de ingresos atribuibles a los proyectos del cliente.
  2. Suma de costes/gastos directos atribuibles a esos proyectos.
  3. Cálculo de beneficio = ingresos − gastos.
  4. Rentabilidad = beneficio ÷ ingresos (expresado como porcentaje).

---

## Visual: Ingresos actuales (KPI)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de ingresos contabilizados en el periodo actual configurado en el informe.
- **Funcionalidad:** Sirve como indicador principal para evaluar el nivel de facturación vigente. Al estar configurado con filtros, permite ver el importe de ingresos actual acorde a las selecciones hechas en la página.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe acumulado de ingresos en el periodo actual.
- **Lógica:**
  1. Filtrar movimientos por periodo actual (según calendario activo).
  2. Sumar los importes de ingresos de los proyectos dentro de ese periodo.
  3. Mostrar el resultado como valor numérico agregado.

---

## Visual: Lista de proyectos con rentabilidad
- **Tipo:** tabla o lista detallada
- **Qué muestra:** Identificador de proyecto junto con su rentabilidad asociada, permitiendo ordenar y seleccionar proyectos.
- **Funcionalidad:** Permite analizar la rentabilidad a nivel proyecto y seleccionar proyectos específicos para filtrar el resto de visualizaciones. Está configurado con filtros para interacción cruzada.

### Cálculo o lógica de la medida (rentabilidad por proyecto)
- **Qué expresa:** Porcentaje de rentabilidad de cada proyecto individual.
- **Lógica:**
  1. Para cada proyecto, sumar ingresos atribuibles.
  2. Para cada proyecto, sumar gastos y costes directos atribuidos.
  3. Calcular beneficio = ingresos − gastos.
  4. Calcular rentabilidad = beneficio ÷ ingresos (por proyecto).

---

## Visual: Selector de mes (Nombre del mes)
- **Tipo:** selector (slicer) o eje temporal
- **Qué muestra:** Lista de meses (por nombre) para filtrar las visualizaciones por periodo mensual.
- **Funcionalidad:** Permite al usuario seleccionar uno o varios meses para refrescar las métricas y series temporales de la página. No tiene filtros aplicados por defecto en su configuración.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empleados disponibles para filtrar datos por responsable o recurso.
- **Funcionalidad:** Filtra los datos de proyectos por empleado asignado, útil para analizar rentabilidad o ingresos por responsable. No tiene filtros aplicados por defecto en su configuración.

---

## Visual: Selector de año
- **Tipo:** selector (slicer) o eje temporal
- **Qué muestra:** Años del calendario para filtrar las visualizaciones por ejercicio.
- **Funcionalidad:** Permite cambiar el contexto temporal a nivel de año para comparar ejercicios. No tiene filtros aplicados por defecto en su configuración.

---

## Visual: Selector de cliente (lista independiente)
- **Tipo:** selector (slicer) / tabla
- **Qué muestra:** Listado de clientes para seleccionar y filtrar el informe.
- **Funcionalidad:** Permite limitar el análisis a un cliente específico. En esta instancia el selector no tiene filtros aplicados por defecto.

---

## Visual: Ingresos periodo anterior (KPI)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de ingresos del periodo anterior (por ejemplo, año o mes anterior según contexto del calendario).
- **Funcionalidad:** Sirve como referencia comparativa para medir variaciones respecto al periodo actual. Está configurado para interactuar con otros visuales mediante filtros.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe acumulado de ingresos en el periodo inmediatamente anterior al activo.
- **Lógica:**
  1. Determinar el periodo anterior en base al calendario activo (mes anterior, año anterior, etc.).
  2. Sumar los ingresos de proyectos en ese periodo.
  3. Presentar el total como referencia comparativa.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empresas del grupo o cartera para filtrar datos por entidad.
- **Funcionalidad:** Filtra el conjunto de datos por empresa, útil en organizaciones multi-empresa. No tiene filtros aplicados por defecto en su configuración.

---

## Visual: Selector de tipo de proyecto
- **Tipo:** selector (slicer)
- **Qué muestra:** Categorías o tipos de proyecto (por ejemplo, consultoría, desarrollo, mantenimiento).
- **Funcionalidad:** Permite segmentar el análisis por tipología de proyecto para comparar rendimientos por tipo. No tiene filtros aplicados por defecto en su configuración.

---

## Visual: Evolución de ingresos (mes/año)
- **Tipo:** gráfico de líneas o columnas (serie temporal)
- **Qué muestra:** Serie temporal de ingresos por mes y año, con granularidad mensual y posibilidad de comparar ejercicios.
- **Funcionalidad:** Visualiza la tendencia de ingresos en el tiempo; integra el conjunto de datos de los últimos periodos y permite filtrar por año/mes. Está configurado con filtros que incluyen los campos de mes, año y la medida "Ingresos últimos 3 periodos".

### Cálculo o lógica de la medida (Ingresos últimos 3 periodos)
- **Qué expresa:** Suma o serie de ingresos acumulados en los últimos tres periodos relevantes (meses o trimestres, según contexto).
- **Lógica:**
  1. Identificar los tres periodos anteriores al periodo activo.
  2. Agregar ingresos por cada uno de esos periodos.
  3. Devolver una serie o total acumulado para comparar la evolución reciente.

---

## Visual: Descripción del proyecto
- **Tipo:** tarjeta / campo textual en tabla
- **Qué muestra:** Descripción o resumen del proyecto seleccionado.
- **Funcionalidad:** Proporciona contexto cualitativo sobre el proyecto activo (objetivo, alcance o notas). No tiene filtros aplicados por defecto; su contenido depende de la selección de proyecto.

---

## Visual: Evolución de gastos (mes/año)
- **Tipo:** gráfico de líneas o columnas (serie temporal)
- **Qué muestra:** Serie temporal de gastos por mes y año, permitiendo analizar la evolución de costes asociados a proyectos.
- **Funcionalidad:** Permite comparar la tendencia de gastos con la de ingresos y detectar variaciones estacionales o aumentos de coste. Está configurado con filtros que incluyen mes, año y la medida "Gastos últimos 3 periodos".

### Cálculo o lógica de la medida (Gastos últimos 3 periodos)
- **Qué expresa:** Suma o serie de gastos incurridos en los últimos tres periodos relevantes.
- **Lógica:**
  1. Identificar los tres periodos anteriores al periodo activo.
  2. Agregar los gastos asociados a proyectos para cada periodo.
  3. Presentar la serie para comparativa temporal o el total acumulado.

---

## Visual: Rentabilidad por proyecto (lista alternativa)
- **Tipo:** gráfico/tarjetas o tabla (duplicado funcional)
- **Qué muestra:** Otra vista de la rentabilidad por proyecto basada en el identificador de proyecto.
- **Funcionalidad:** Ofrece una alternativa para listar o visualizar la rentabilidad por proyecto y también actúa como filtro para el resto de la página cuando se seleccionan proyectos. Esta instancia es funcionalmente equivalente a la tabla de proyectos con rentabilidad.

---