A continuación se documentan las visualizaciones y controles que componen la página de proveedoras del informe. Cada entrada describe su propósito, la información que muestra y cómo se utiliza en el análisis.

---

## Visual: Tabla de proveedores con facturación del año actual
- **Tipo:** gráfico (tabla)
- **Qué muestra:** Lista de proveedores junto con la **facturación del año en curso** asociada a cada proveedor.
- **Funcionalidad:** Permite identificar rápidamente cuánto ha comprado la empresa a cada proveedor en el año actual. Sirve como punto de partida para seleccionar proveedores y filtrar el resto de visualizaciones en la página.

---

## Visual: Top N proveedores por importe de compras
- **Tipo:** gráfico (ranking / barra)
- **Qué muestra:** Los proveedores con mayor **importe de compras** acumulado, ordenados de mayor a menor, limitado a un Top N.
- **Funcionalidad:** Permite focalizar el análisis en los proveedores más relevantes por volumen económico. El usuario puede ajustar el N (Top 5, Top 10, etc.) mediante filtros de la página o parámetros globales.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe total de compras por proveedor y su posición en el ranking.
- **Lógica:**
  1. Sumar la facturación de compras por proveedor en el periodo filtrado.
  2. Calcular el ranking por importe descendente.
  3. Mostrar únicamente los primeros N registros según el parámetro Top N.

---

## Visual: Selector de empleado responsable
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados (responsables de compras o contactados) para filtrar los datos.
- **Funcionalidad:** Filtra todas las visualizaciones de la página por el empleado seleccionado, útil para analizar la actividad por comprador o responsable.

---

## Visual: Compra media por proveedor (unidades)
- **Tipo:** gráfico (indicador / tarjeta o tabla agregada)
- **Qué muestra:** Valor medio de unidades adquiridas por proveedor en las compras registradas.
- **Funcionalidad:** Permite comparar la media de unidades pedidas a cada proveedor y detectar proveedores con compras muy superiores o inferiores a la media.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de unidades compradas por proveedor por pedido.
- **Lógica:**
  1. Sumar las unidades recibidas de un proveedor en el periodo seleccionado.
  2. Contar el número de pedidos (o líneas de pedido) atribuidos al proveedor en el mismo periodo.
  3. Dividir el total de unidades entre el número de pedidos para obtener la media por pedido.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o entidades legales disponibles en el modelo.
- **Funcionalidad:** Filtra la página por compañía para analizar compras por empresa (multiempresa).

---

## Visual: Filtro Year-to-Date (YTD)
- **Tipo:** selector (slicer / toggle)
- **Qué muestra:** Opciones de ámbito temporal Year-to-Date para limitar análisis al acumulado del año hasta la fecha actual.
- **Funcionalidad:** Permite activar el contexto YTD en el resto de visualizaciones, mostrando acumulados desde inicio de año hasta la fecha de corte.

---

## Visual: Número de artículos por proveedor
- **Tipo:** gráfico (indicador / tabla)
- **Qué muestra:** Conteo de artículos asociados a cada proveedor (número de líneas o artículos distintos con proveedor asignado).
- **Funcionalidad:** Indica la amplitud de surtido que aporta cada proveedor; útil para detectar proveedores con catálogo amplio frente a proveedores puntuales.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de artículos registrados para un proveedor en el periodo.
- **Lógica:**
  1. Contar identificadores de artículo no nulos asociados a las compras del proveedor.
  2. Alternativamente, contar artículos distintos para mostrar diversidad de referencias por proveedor.

---

## Visual: Selector de proveedor principal
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores para seleccionar uno o varios como filtro principal de la página.
- **Funcionalidad:** Principal control para segmentar el resto de visualizaciones por proveedor seleccionado.

---

## Visual: Selector de artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos/productos disponibles para filtrar el análisis.
- **Funcionalidad:** Permite aislar el comportamiento de compras por referencia de producto.

---

## Visual: Jerarquía de familia y artículo
- **Tipo:** gráfico (tabla jerárquica / matrix)
- **Qué muestra:** Estructura jerárquica de **familia de artículo (nivel 1)** y las referencias de artículo correspondientes; puede mostrar el proveedor asociado mínimo para contexto.
- **Funcionalidad:** Facilita la navegación por catálogo y la selección de familias o artículos concretos para análisis. Al seleccionar una familia se filtran las métricas de compras y proveedores relacionados.

---

## Visual: Distribución por estado de línea
- **Tipo:** gráfico (gráfico de barras o pastel)
- **Qué muestra:** Distribución de **estados de línea** (por ejemplo: pendiente, recepcionada, anulada) de las líneas de compra.
- **Funcionalidad:** Permite identificar rápidamente el estado operativo de las líneas de compra y priorizar incidencias (líneas pendientes, canceladas, etc.). Sirve como filtro para aislar solo líneas en un estado concreto.

---

## Visual: Selector de almacén
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de almacenes o centros logísticos.
- **Funcionalidad:** Filtra las compras por almacén de destino, útil para analizar consumo por localización.

---

## Visual: Evolución mensual de compras (año actual vs año anterior)
- **Tipo:** gráfico (línea / columnas comparativas)
- **Qué muestra:** Comparativa mes a mes de la **facturación de compras** del año actual frente al año anterior.
- **Funcionalidad:** Visualiza tendencias estacionales y permite comparar el rendimiento mensual entre años. Al seleccionar un mes concreta el resto de visualizaciones se actualizan al periodo seleccionado.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma mensual de facturación de compras para el año actual y el año anterior.
- **Lógica:**
  1. Agregar la facturación por mes para el año en curso.
  2. Agregar la facturación por mes para el año anterior.
  3. Alinear ambos series por el nombre del mes para facilitar la comparación (orden calendarizado).

---

## Visual: Selector de mes (nombre de mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de mes para filtrar periodos mensuales.
- **Funcionalidad:** Permite filtrar el resto de visualizaciones por mes concreto o por un conjunto de meses.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario del modelo.
- **Funcionalidad:** Cambia el contexto temporal de toda la página para ver datos por año.

---

## Visual: Compra media por proveedor — periodo pasado (unidades)
- **Tipo:** gráfico (indicador / tarjeta)
- **Qué muestra:** Promedio de unidades por pedido por proveedor en el **periodo anterior** (comparativo).
- **Funcionalidad:** Facilita la comparación de medias entre el periodo actual y el anterior para medir cambios en la política de compras.

### Cálculo o lógica de la medida
- **Qué expresa:** Media de unidades por pedido en el periodo anterior.
- **Lógica:**
  1. Sumar unidades compradas en el periodo anterior.
  2. Dividir por el número de pedidos del mismo periodo.
  3. Mostrar resultado por proveedor para comparación con el periodo actual.

---

## Visual: Top N proveedores por cantidad (unidades)
- **Tipo:** gráfico (ranking / barra)
- **Qué muestra:** Proveedores ordenados por **unidades compradas** (volumen físico), mostrando los primeros N.
- **Funcionalidad:** Identifica proveedores prioritarios por volumen de unidades, complementando el análisis por importe.

### Cálculo o lógica de la medida
- **Qué expresa:** Volumen total de unidades por proveedor y su clasificación en el Top N.
- **Lógica:**
  1. Sumar unidades por proveedor en el periodo.
  2. Calcular ranking por unidades descendente.
  3. Limitar la salida a los N primeros según parámetro Top N.

---

## Visual: Compra media por proveedor (importe)
- **Tipo:** gráfico (indicador / tarjeta)
- **Qué muestra:** Importe medio por pedido para cada proveedor (promedio de facturación por pedido).
- **Funcionalidad:** Permite comparar importe medio por proveedor, útil para detectar proveedores con pedidos de alto valor medio.

### Cálculo o lógica de la medida
- **Qué expresa:** Valor medio de facturación por pedido a cada proveedor.
- **Lógica:**
  1. Sumar el importe facturado a un proveedor en el periodo.
  2. Contar el número de pedidos al proveedor en ese periodo.
  3. Dividir importe total entre número de pedidos.

---

## Visual: Compra media por proveedor (importe) — periodo pasado
- **Tipo:** gráfico (indicador / tarjeta)
- **Qué muestra:** Importe medio por pedido por proveedor en el **periodo anterior**.
- **Funcionalidad:** Permite evaluar la evolución del importe medio por proveedor respecto al periodo anterior.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe medio por pedido en el periodo anterior.
- **Lógica:**
  1. Sumar importe facturado en el periodo anterior por proveedor.
  2. Dividir por el número de pedidos del periodo anterior.

---

## Visual: Distribución por estado de cabecera de compra
- **Tipo:** gráfico (gráfico de barras o pastel)
- **Qué muestra:** Distribución de los **estados de cabecera** (por ejemplo: confirmado, pendiente, cancelado) de los documentos de compra.
- **Funcionalidad:** Permite evaluar el estado general de los pedidos a nivel de cabecera y filtrar para centrarse en pedidos en un estado particular.

---

(Nota: las medidas de cálculo se han descrito funcionalmente a partir del nombre de la visualización para facilitar su interpretación y uso en el informe.)