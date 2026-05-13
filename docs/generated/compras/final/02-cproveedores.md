---

## Visual: Tabla de proveedores con facturación del año actual
- **Tipo:** tabla / listado por proveedor
- **Qué muestra:** Lista de proveedores con la *facturación de compras del año actual* asociada a cada proveedor.
- **Funcionalidad:** Permite identificar cuánto se ha facturado a cada proveedor en el año en curso y sirve como base para ordenar, filtrar o seleccionar proveedores que se analizan en el resto de visualizaciones. Tiene **2 filtros aplicados** en el visual para acotar el conjunto mostrado.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe total facturado en compras para el año en curso.
- **Lógica:**
  1. Suma de importes de las líneas de compra cuyo criterio temporal corresponde al año en curso.
  2. Agregación por proveedor para mostrar la cifra por cada proveedor.

---

## Visual: Ranking Top N proveedores por importe de compras
- **Tipo:** gráfico de barras (ranking)
- **Qué muestra:** Ranking de los proveedores con mayor importe de compras, limitado a un *Top N*.
- **Funcionalidad:** Identifica los proveedores que representan la mayor parte del gasto en compras. Se utiliza para priorizar análisis de dependencia o concentración de compras.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe total de compras por proveedor, ordenado y limitado al N superior.
- **Lógica:**
  1. Calcular la suma de compras por proveedor.
  2. Ordenar de mayor a menor.
  3. Seleccionar los primeros N proveedores según el parámetro TopN.

---

## Visual: Selector de empleado (responsable)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados asignables como filtro (p. ej. responsable de la cuenta o comprador).
- **Funcionalidad:** Filtra todo el informe por el empleado seleccionado, permitiendo ver datos de proveedores y compras gestionados por dicho empleado.

---

## Visual: Compra media por proveedor (unidades) — periodo actual
- **Tipo:** KPI / tarjeta o tabla de medida media
- **Qué muestra:** Valor medio de unidades compradas por proveedor en el periodo actual.
- **Funcionalidad:** Permite comparar la intensidad media de compra por proveedor y detectar proveedores con compras atípicamente altas o bajas en unidades.

### Cálculo o lógica de la medida
- **Qué expresa:** Media de unidades compradas por proveedor en el periodo analizado.
- **Lógica:**
  1. Para cada proveedor, sumar las unidades adquiridas en el periodo.
  2. Calcular la media de esas sumas por proveedor (o bien la media de unidades por línea de compra según diseño).
  3. Mostrar el resultado agregado o por proveedor según la granularidad del visual.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empresas / sociedades disponibles en el modelo.
- **Funcionalidad:** Filtra el conjunto de datos por la empresa seleccionada, útil en grupos empresariales con información consolidada por sociedad.

---

## Visual: Indicador Year-To-Date (YTD)
- **Tipo:** selector / conmutador temporal
- **Qué muestra:** Estado o filtro que determina si los cálculos se realizan acumulando desde inicio de año hasta la fecha actual (YTD).
- **Funcionalidad:** Alterna entre mostrar métricas acumuladas en lo que va de año o cifras no acumuladas; afecta a medidas de importe y comparativas temporales.

---

## Visual: Artículos por proveedor (conteo de artículos)
- **Tipo:** gráfico de barras o tabla
- **Qué muestra:** Número de artículos asociados a cada proveedor, calculado como el conteo de identificadores de artículo no nulos por proveedor.
- **Funcionalidad:** Mide la amplitud del surtido suministrado por cada proveedor; útil para valorar diversificación del surtido por proveedor. Tiene **1 filtro** aplicado en el visual.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de líneas de artículo distintas (o conteo no nulo de Id de artículo) relacionadas con un proveedor.
- **Lógica:**
  1. Contar registros de artículo vinculados al proveedor excluyendo valores nulos.
  2. Agregar por proveedor para obtener el total por proveedor.

---

## Visual: Selector principal de proveedores
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores para filtrar el informe.
- **Funcionalidad:** Permite seleccionar uno o varios proveedores para centrar el análisis en proveedores concretos.

---

## Visual: Selector de artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de artículos (referencias) disponibles en el catálogo.
- **Funcionalidad:** Filtra el informe por artículo seleccionado, facilitando el análisis de compras por referencia concreta.

---

## Visual: Tabla jerárquica de familias y artículos con proveedor asociado
- **Tipo:** tabla jerárquica (familia → artículo) con indicador de proveedor
- **Qué muestra:** Relación de *Familia de artículo (nivel 1)* y sus artículos, indicando el proveedor asociado (se usa una agregación mínima del proveedor para mostrar un proveedor representativo).
- **Funcionalidad:** Permite explorar el surtido por familia y ver el proveedor asociado a cada artículo o grupo de artículos. Facilita la identificación de la cobertura de proveedores por familias de producto. Tiene **2 filtros** aplicados en el visual.

### Cálculo o lógica de la medida
- **Qué expresa:** Asociación entre familias, artículos y un proveedor representativo.
- **Lógica:**
  1. Agrupar por familia y artículo.
  2. Mostrar un proveedor de referencia por artículo mediante la función de selección mínima (o la lógica de proveedor principal definida en el modelo).

---

## Visual: Distribución por estado de línea de compra
- **Tipo:** gráfico (pie / barras) o selector
- **Qué muestra:** Distribución de las líneas de compra por su estado operativo (p. ej. pendiente, recepcionado, facturado).
- **Funcionalidad:** Permite conocer el estado operativo de las líneas de compra y detectar cuellos de botella o retrasos en el proceso de aprovisionamiento.

---

## Visual: Selector de almacén
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de almacenes / ubicaciones logísticas.
- **Funcionalidad:** Filtra los datos según el almacén seleccionado, útil para análisis por centro logístico o ubicación de stock.

---

## Visual: Evolución mensual de compras (año actual vs año anterior)
- **Tipo:** gráfico de líneas o columnas (serie temporal)
- **Qué muestra:** Comparativa mes a mes de la *facturación de compras del año actual* frente a la del *año anterior*, con el eje X en *Nombre del mes*.
- **Funcionalidad:** Permite analizar la estacionalidad y la evolución temporal de las compras, así como comparar la actividad entre años. Tiene **1 filtro** aplicado.

### Cálculo o lógica de las medidas
- **Qué expresa:** Importes mensuales de compras para el año en curso y para el año anterior.
- **Lógica:**
  1. Agrupar importes por mes (orden cronológico por nombre de mes).
  2. Calcular la suma mensual para el año actual y, de forma paralela, para el año inmediatamente anterior.
  3. Presentar ambas series para facilitar la comparación temporal.

---

## Visual: Selector de mes (nombre de mes)
- **Tipo:** selector / slicer temporal
- **Qué muestra:** Lista con los nombres de los meses del calendario.
- **Funcionalidad:** Filtra el informe por mes concreto o rango de meses según selección, útil para aislar periodos mensuales en los análisis.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario del modelo.
- **Funcionalidad:** Permite seleccionar el año de análisis, afectando todas las métricas temporales del informe.

---

## Visual: Compra media por proveedor (unidades) — periodo pasado
- **Tipo:** KPI comparativo / tarjeta
- **Qué muestra:** Valor medio de unidades compradas por proveedor en el periodo anterior comparable.
- **Funcionalidad:** Ofrece la referencia histórica para comparar la evolución de la intensidad de compra por proveedor entre periodos.

### Cálculo o lógica de la medida
- **Qué expresa:** Media de unidades por proveedor en el periodo de comparación (p. ej. año anterior).
- **Lógica:**
  1. Calcular la media de unidades compradas por proveedor en el periodo pasado.
  2. Utilizar para comparar con la media del periodo actual y medir variaciones porcentuales o absolutas.

---

## Visual: Ranking Top N proveedores por cantidad de unidades compradas
- **Tipo:** gráfico de barras (ranking)
- **Qué muestra:** Proveedores ordenados por el volumen total de unidades compradas, limitado a un *Top N*.
- **Funcionalidad:** Identifica proveedores con mayor aporte en volumen físico (unidades), distinto del criterio monetario; útil para logística y negociación por volumen.

---

## Visual: Compra media por proveedor (importe)
- **Tipo:** KPI / tarjeta o tabla de medida media
- **Qué muestra:** Media del importe de compra por proveedor en el periodo analizado.
- **Funcionalidad:** Mide el gasto medio por proveedor, ayudando a detectar proveedores con facturación media elevada o baja.

### Cálculo o lógica de la medida
- **Qué expresa:** Media del importe de compra por proveedor.
- **Lógica:**
  1. Sumar importes de compra por proveedor en el periodo.
  2. Calcular la media de esos importes según la granularidad definida (por proveedor, por línea o por orden).
  3. Mostrar el valor agregado o por proveedor.

---

## Visual: Compra media por proveedor (importe) — periodo pasado
- **Tipo:** KPI comparativo / tarjeta
- **Qué muestra:** Media del importe de compra por proveedor en el periodo pasado.
- **Funcionalidad:** Permite la comparación histórica del gasto medio por proveedor para evaluar tendencias y variaciones.

---

## Visual: Distribución por estado de cabecera de compra
- **Tipo:** gráfico (pie / barras)
- **Qué muestra:** Reparto de pedidos o cabeceras de compra por su estado (p. ej. abierto, cerrado, cancelado).
- **Funcionalidad:** Ofrece visibilidad sobre el estado global de las órdenes de compra y ayuda a detectar incidencias en el ciclo de compras o procesos administrativos.

---