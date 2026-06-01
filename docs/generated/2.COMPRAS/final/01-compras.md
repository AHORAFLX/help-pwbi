## Página: COMPRAS

---

## Visual: Selector Periodo YTD (acumulado año en curso)
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite filtrar el informe al acumulado del año hasta la fecha (YTD) en función del calendario aplicado.
- **Funcionalidad:** Al activar este filtro, todas las medidas temporales del informe se evalúan solo hasta la fecha actual dentro del año seleccionado, mostrando el desempeño acumulado del año en curso.

---

## Visual: Selector Empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados para filtrar el resto del informe por responsable o usuario asociado a las compras.
- **Funcionalidad:** Filtra compras, pedidos y métricas agregadas por el empleado seleccionado; permite analizar el comportamiento por comprador o responsable.

---

## Visual: Selector Año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles en el calendario del modelo.
- **Funcionalidad:** Define el contexto anual para las medidas temporales del informe (año actual, año anterior, comparativos). Al seleccionar un año, las visualizaciones comparativas y de tendencia se recalculan respecto a ese año.

---

## Visual: Compras por artículo (importe año actual)
- **Tipo:** gráfico (tabla o gráfico de barras)
- **Qué muestra:** Importe de compras del año actual desglosado por artículo.
- **Funcionalidad:** Permite identificar los artículos con mayor volumen de compra en términos monetarios en el periodo seleccionado. Sirve para priorizar análisis por producto.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe de compras correspondiente al año actual.
- **Lógica:** 
  1. Filtra movimientos de compra por el año seleccionado o contexto de YTD.
  2. Suma el importe de las líneas de compra para cada artículo.
  3. Respeta filtros adicionales (proveedor, almacén, familia de artículo, empleado).

---

## Visual: Número de proveedores — año actual vs año anterior
- **Tipo:** KPI comparativo
- **Qué muestra:** Número distinto de proveedores con compras en el año actual y en el año anterior.
- **Funcionalidad:** Mide la variación en la base de proveedores activos entre periodos, útil para detectar expansión o concentración de compras.

### Cálculo o lógica de la medida
- **Qué expresa:** Recuento de proveedores únicos con actividad de compra en el periodo.
- **Lógica:** 
  1. Calcula el número de proveedores con al menos una compra en el periodo actual.
  2. Calcula el número equivalente para el periodo anterior usando desplazamiento temporal.
  3. Presenta ambos valores y la diferencia/variación percentual.

---

## Visual: Compras por familia de artículo (año actual)
- **Tipo:** gráfico (barra o treemap)
- **Qué muestra:** Importe de compras del año actual agregado por familia de producto a nivel 1.
- **Funcionalidad:** Facilita la visualización de la distribución de gasto por familias de producto, permitiendo detectar familias con mayor peso en compras.

---

## Visual: Selector Empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas/entidades del grupo para filtrar el reporte por compañía.
- **Funcionalidad:** Cambia el contexto legal/contable de las métricas, útil para analizar compras por entidad dentro del grupo.

---

## Visual: Media de unidades compradas por artículo (año actual)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Media (promedio) de unidades compradas por artículo en el periodo actual.
- **Funcionalidad:** Evalúa el tamaño medio de las compras por artículo; ayuda a detectar cambios en lotes o tamaños de pedido.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de unidades compradas por artículo en el periodo de análisis.
- **Lógica:** 
  1. Suma unidades compradas por artículo en el periodo.
  2. Divide por el número de artículos considerados o por número de líneas según la definición del negocio.
  3. Respeta filtros de artículo, proveedor y periodo.

---

## Visual: Evolución mensual de compras (actual vs anterior)
- **Tipo:** gráfico (línea/columnas comparativo)
- **Qué muestra:** Importe mensual de compras del año actual frente al año anterior, por nombre de mes.
- **Funcionalidad:** Permite analizar la estacionalidad, detectar picos y comparar mes a mes el rendimiento de compras entre periodos.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe mensual de compras para cada periodo comparado.
- **Lógica:** 
  1. Agrupa movimientos de compra por mes de calendario.
  2. Calcula importes para el año seleccionado y para el año anterior.
  3. Muestra ambos valores en el mismo eje para facilitar la comparación temporal.

---

## Visual: Unidades compradas — año actual vs anterior
- **Tipo:** KPI comparativo / gráfico de columnas
- **Qué muestra:** Número total de unidades compradas en el año actual y en el año anterior.
- **Funcionalidad:** Permite ver la evolución en volumen físico de compras, independientemente del importe monetario.

---

## Visual: Selector artículo (lista)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos disponibles para filtrar el informe.
- **Funcionalidad:** Filtra todas las métricas por artículo individual para realizar análisis detallados a nivel de SKU.

---

## Visual: Selector Almacén
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de almacenes o centros logísticos.
- **Funcionalidad:** Filtra las compras y movimientos por ubicación física para analizar consumo por almacén o centro logístico.

---

## Visual: Estado de pedidos (cabecera)
- **Tipo:** gráfico (barra apilada o pie)
- **Qué muestra:** Distribución de pedidos por estado a nivel de cabecera (por ejemplo: recibido, en curso, cancelado).
- **Funcionalidad:** Proporciona visión del pipeline de pedidos a nivel general; permite identificar concentración en estados que requieren acción.

---

## Visual: Media importe de compra por artículo (año actual)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Media del importe de compra por artículo durante el periodo actual.
- **Funcionalidad:** Indica el precio medio de adquisición por artículo y ayuda a detectar variaciones de coste.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe medio pagado por artículo en el periodo analizado.
- **Lógica:** 
  1. Suma el importe total de compras por artículo.
  2. Divide por el número total de artículos o por el número de líneas, según la definición.
  3. Se ajusta según filtros de periodo, proveedor y almacén.

---

## Visual: Compras por proveedor (año actual)
- **Tipo:** gráfico (tabla o barras)
- **Qué muestra:** Importe de compras del año actual agrupado por proveedor.
- **Funcionalidad:** Identifica a los proveedores con mayor volumen de compras, útil para negociaciones, análisis de dependencia y concentración de suministro.

---

## Visual: Estado de líneas de pedido
- **Tipo:** gráfico (barra apilada o tabla)
- **Qué muestra:** Distribución del estado a nivel de línea de pedido (por ejemplo: pendiente, recibido parcialmente, facturado).
- **Funcionalidad:** Complementa el estado de cabecera aportando detalle operativo por línea; útil para control de cumplimiento y divergencias en recepciones.

---

## Visual: Pedidos pendientes (conteo o importe)
- **Tipo:** KPI
- **Qué muestra:** Número o importe total de pedidos pendientes de recepción o cierre.
- **Funcionalidad:** Indicador operativo que alerta del volumen de pedidos abiertos que requieren seguimiento.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de pedidos pendientes definidos por reglas de negocio (no recibidos, no facturados, o estado específico).
- **Lógica:** 
  1. Filtra pedidos que cumplan condiciones de pendiente (estado de cabecera/linea).
  2. Agrega por conteo o suma de importe según configuración del KPI.
  3. Respeta filtros aplicados en el informe (empresa, proveedor, almacén).

---

## Visual: Total compras — año actual vs año anterior
- **Tipo:** KPI comparativo
- **Qué muestra:** Importe total de compras para el año actual y para el año anterior y su variación.
- **Funcionalidad:** Mide la evolución del gasto en compras entre periodos y facilita la lectura rápida del comportamiento financiero del área de compras.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma total del importe de compras por periodo comparado.
- **Lógica:** 
  1. Agrega el importe de todas las compras para el periodo actual.
  2. Calcula el agregado equivalente desplazado para el periodo anterior.
  3. Presenta ambos y calcula variación absoluta y porcentual.

---

## Visual: Selector Proveedor (slicer)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores para filtrar el informe.
- **Funcionalidad:** Permite centrar el análisis en uno o varios proveedores, afectando métricas de importe, unidades, pedidos y estado.

---

## Visual: Selector Mes (nombre de mes)
- **Tipo:** selector / eje temporal
- **Qué muestra:** Nombres de los meses para filtrar o definir el eje temporal en otras visualizaciones.
- **Funcionalidad:** Filtra las visualizaciones por mes concreto o actúa como eje en gráficos de tendencia mensual; útil para análisis estacional y comparativos mensuales.

---