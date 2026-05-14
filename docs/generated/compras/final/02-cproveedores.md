## Visual: Facturación por proveedor (año actual)

- **Tipo:** gráfico (barras por proveedor)
- **Qué muestra:** Importe de compras del año en curso, desagregado por proveedor.
- **Funcionalidad:** Permite comparar la facturación de compras entre proveedores y detectar los proveedores con mayor volumen de gasto en el año actual. Este visual participa en la interacción del informe y tiene aplicados 2 filtros contextuales que limitan el conjunto de datos mostrado.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe total de compras acumulado en el año actual.
- **Lógica:** Suma del importe de las líneas de compra filtradas por el ejercicio correspondiente al año en curso; el contexto de filtros (proveedor, mes, empresa, etc.) condiciona el total mostrado.

---

## Visual: Top N proveedores por importe de compras

- **Tipo:** gráfico (ranking / barras)
- **Qué muestra:** Ranking de los N proveedores con mayor importe de compras.
- **Funcionalidad:** Identifica los proveedores que concentran la mayor parte del gasto. Permite ajustar el valor N para analizar los principales proveedores frente al resto.

### Cálculo o lógica de la medida
- **Qué expresa:** Selección de los proveedores con mayor importe de compras.
- **Lógica:** Ordena proveedores por importe de compras descendente y toma los primeros N; el resto puede agruparse como "Resto" si se ha implementado esa lógica.

---

## Visual: Selector de responsable (empleado)

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados responsables o implicados en el proceso de compras.
- **Funcionalidad:** Filtra todo el informe por el empleado seleccionado para analizar compras gestionadas o asociadas a ese responsable.

---

## Visual: Compra media por proveedor (unidades) — periodo actual

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Media de unidades compradas por proveedor en el periodo de análisis (actual).
- **Funcionalidad:** Indica el tamaño medio de pedido por proveedor en unidades, útil para comparar la intensidad de suministro entre proveedores y detectar cambios en el mix de compra.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de unidades adquiridas por proveedor en el periodo.
- **Lógica:** Total de unidades compradas dividido entre el número de proveedores considerados en el contexto de filtro (o división entre número de pedidos según diseño), limitado al periodo actual.

---

## Visual: Selector de empresa

- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o unidades legales/operativas disponibles en el modelo.
- **Funcionalidad:** Permite filtrar el informe por la empresa seleccionada para analizar compras por entidad.

---

## Visual: Indicador Acumulado Año a Fecha (YTD)

- **Tipo:** KPI
- **Qué muestra:** Acumulado de compras desde el inicio del año hasta la fecha seleccionada.
- **Funcionalidad:** Proporciona una visión del desempeño acumulado del año, útil para comparar con presupuesto o con el mismo periodo del año anterior.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de compras desde el 1 de enero hasta la fecha actual dentro del contexto de selección.
- **Lógica:** Acumulado temporal (YTD) que suma importes filtrando las fechas desde el inicio del año hasta la fecha final del contexto.

---

## Visual: Número de artículos suministrados por proveedor

- **Tipo:** gráfico / tabla
- **Qué muestra:** Conteo de artículos asociados a cada proveedor (artículos con identificador no nulo).
- **Funcionalidad:** Evalúa la diversidad de suministro de cada proveedor y permite identificar proveedores especializados frente a proveedores con surtido amplio. Este visual tiene aplicado 1 filtro.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de referencias/artículos distintos suministrados por proveedor.
- **Lógica:** Cuenta de identificadores de artículo no nulos asociados a las líneas de compra por proveedor; puede implementarse como distinct count o como count de líneas con artículo válido según el diseño.

---

## Visual: Listado de proveedores

- **Tipo:** tabla / lista
- **Qué muestra:** Relación de proveedores disponibles en el modelo (nombres y posible información asociada).
- **Funcionalidad:** Permite la selección y consulta rápida de proveedores; sirve como control para filtrar y navegar el resto de visualizaciones.

---

## Visual: Selector de artículo

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos/productos disponibles para selección.
- **Funcionalidad:** Filtra el informe por artículo específico para analizar compras, proveedores y movimientos asociados.

---

## Visual: Jerarquía de producto — Familia y artículo (con proveedor)

- **Tipo:** selector jerárquico / tabla
- **Qué muestra:** Estructura jerárquica que permite navegar por *Familia nivel 1* y por *Artículo*, mostrando a su vez el proveedor asociado mínimo cuando procede.
- **Funcionalidad:** Facilita la segmentación por categoría de producto y la selección de artículos dentro de una familia; el uso del proveedor mínimo permite asignar un proveedor "principal" por artículo cuando se requiere un único valor para la visualización.

### Cálculo o lógica de la medida
- **Qué expresa:** Asociación entre familia, artículo y un proveedor representativo.
- **Lógica:** Agrupación por familia y artículo; para mostrar un único proveedor se toma el primer/menor valor de proveedor disponible en el contexto (Min proveedor) para evitar duplicidad en la fila.

---

## Visual: Estado de línea de compra

- **Tipo:** selector (slicer) o gráfico de distribución
- **Qué muestra:** Estados posibles de las líneas de compra (por ejemplo: recibido, pendiente, cancelado).
- **Funcionalidad:** Filtra o segmenta el análisis por el estado de cada línea; útil para aislar líneas pendientes de recepción o líneas canceladas.

---

## Visual: Selector de almacén

- **Tipo:** selector (slicer)
- **Qué muestra:** Almacenes o ubicaciones físicas relacionadas con las compras.
- **Funcionalidad:** Permite filtrar movimientos y compras por almacén destino o de procedencia para analizar rotación y distribución.

---

## Visual: Evolución mensual de compras — año actual vs año anterior

- **Tipo:** gráfico de líneas o columnas (serie temporal)
- **Qué muestra:** Comparativa mensual del importe de compras entre el año actual y el año anterior.
- **Funcionalidad:** Permite identificar estacionalidad, tendencias y variaciones interanuales mes a mes. Este visual tiene aplicado 1 filtro contextual.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe de compras por mes para el año actual y para el año anterior.
- **Lógica:** Dos series temporales: sumar importes por mes para el año actual; calcular la serie equivalente para el año anterior desplazando el contexto temporal un año atrás o filtrando por el ejercicio anterior.

---

## Visual: Selector de mes (Nombre de mes)

- **Tipo:** selector / eje temporal
- **Qué muestra:** Meses del año por su nombre (enero, febrero, ...).
- **Funcionalidad:** Actúa como eje en gráficos temporales o como filtro para analizar un mes concreto.

---

## Visual: Selector de año

- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario del modelo.
- **Funcionalidad:** Cambia el horizonte temporal del informe para comparar ejercicios o centrarse en un año específico.

---

## Visual: Compra media por proveedor (unidades) — periodo pasado

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Promedio de unidades compradas por proveedor en el periodo pasado (a modo de referencia histórica).
- **Funcionalidad:** Permite comparar la compra media actual con la de periodos previos para detectar incrementos o disminuciones en los tamaños de pedido.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de unidades por proveedor en el periodo histórico de referencia.
- **Lógica:** Total de unidades en el periodo pasado dividido entre los proveedores considerados en ese periodo; el periodo pasado se obtiene desplazando la ventana temporal respecto al periodo actual.

---

## Visual: Top N proveedores por cantidad (unidades)

- **Tipo:** gráfico (ranking / barras por unidades)
- **Qué muestra:** Ranking de los proveedores que suministran mayor número de unidades.
- **Funcionalidad:** Identifica proveedores estratégicos por volumen físico (unidades) en lugar de por importe; útil para logística y capacidad de suministro.

### Cálculo o lógica de la medida
- **Qué expresa:** Selección de los proveedores con mayor suma de unidades suministradas.
- **Lógica:** Ordena proveedores por suma de unidades descendente y toma los primeros N elementos según parámetro de top N.

---

## Visual: Compra media por proveedor (importe) — periodo actual

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe medio de compra por proveedor en el periodo actual.
- **Funcionalidad:** Mide el ticket medio por proveedor en términos de coste, útil para valorar relación coste/frecuencia por proveedor.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio del importe de compras por proveedor en el periodo actual.
- **Lógica:** Suma de importes en el periodo actual dividida entre el número de proveedores o el número de órdenes según el diseño elegido para el promedio.

---

## Visual: Compra media por proveedor (importe) — periodo pasado

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe medio de compra por proveedor en el periodo pasado.
- **Funcionalidad:** Referencia histórica para comparar la evolución del importe medio por proveedor.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio del importe por proveedor en el periodo anterior.
- **Lógica:** Análogo a la medida actual, pero calculado sobre el periodo histórico desplazado (año anterior o periodo comparativo elegido).

---

## Visual: Estado de cabecera de compra

- **Tipo:** selector (slicer)
- **Qué muestra:** Estados de los documentos de compra a nivel cabecera (por ejemplo: emitido, cerrado, anulado).
- **Funcionalidad:** Filtra el informe por el estado administrativo de los pedidos o facturas de compra para centrarse en documentos activos, cerrados o en revisión.