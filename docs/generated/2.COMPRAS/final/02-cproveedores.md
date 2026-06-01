## Página: C.PROVEEDORES

## Visual: Facturación de compras por proveedor (año actual)
- **Tipo:** Gráfico (columnas/tabla por proveedor)
- **Qué muestra:** Importe de compras registrado en el *año actual* desglosado por proveedor.
- **Funcionalidad:** Permite comparar el volumen económico de compras entre proveedores y detectar los principales suministradores por importe. Sirve como eje de navegación para filtrar el resto de visualizaciones por el proveedor seleccionado.

---

## Visual: Top N proveedores por importe de compras
- **Tipo:** Gráfico de ranking (Top N)
- **Qué muestra:** Los proveedores con mayor importe de compras, ordenados de mayor a menor (Top N configurable).
- **Funcionalidad:** Identificar concentración de gasto en proveedores clave y facilitar análisis de dependencia de suministro. Al seleccionar un proveedor en este visual se filtran los demás elementos del informe.

### Cálculo o lógica de la medida
- **Qué expresa:** Ranking por importe total de compras.
- **Lógica:** 
  1. Sumar el importe de compras para cada proveedor en el periodo seleccionado.
  2. Ordenar la lista por importe descendente.
  3. Tomar los N primeros elementos según parámetro Top N.

---

## Visual: Selector de empleado responsable
- **Tipo:** Selector (slicer)
- **Qué muestra:** Empleado(s) responsable(s) asociado(s) a compras.
- **Funcionalidad:** Filtrar todo el informe por el empleado responsable de las compras (por ejemplo, comprador o agente asociado a la orden).

---

## Visual: Compra media por proveedor — unidades (periodo actual)
- **Tipo:** KPI / tarjeta o gráfico resumido
- **Qué muestra:** Promedio de unidades compradas por proveedor en el periodo actual.
- **Funcionalidad:** Medir el tamaño medio de las compras en unidades por proveedor para analizar eficiencia de pedidos y volumen medio por operación.

### Cálculo o lógica de la medida
- **Qué expresa:** Tamaño medio en unidades de los pedidos/lineas asociados a cada proveedor.
- **Lógica:** 
  1. Sumar unidades compradas para el proveedor en el periodo.
  2. Dividir por el número de compras o líneas consideradas (según regla de negocio adoptada).
  3. Aplicar el mismo cálculo para el proveedor seleccionado o filtro aplicado.

---

## Visual: Selector de empresa
- **Tipo:** Selector (slicer)
- **Qué muestra:** Empresa / empresa perteneciente al conjunto de datos.
- **Funcionalidad:** Filtrar todo el informe por la entidad jurídica o unidad de negocio correspondiente.

---

## Visual: Indicador YTD (Año hasta la fecha)
- **Tipo:** Selector / conmutador funcional
- **Qué muestra:** Activa la vista o el cálculo acumulado *año hasta la fecha* para las medidas de compras.
- **Funcionalidad:** Permite alternar entre valores acumulados YTD y valores periódicos normales, afectando a las medidas comparativas del informe.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado desde el inicio del año hasta la fecha de corte.
- **Lógica:** 
  1. Incluir todas las fechas desde el 1 de enero del año seleccionado hasta la fecha actual del período.
  2. Sumar las medidas de interés (importe, unidades) sobre ese rango.

---

## Visual: Número de artículos distintos por proveedor
- **Tipo:** Gráfico / tarjeta (conteo)
- **Qué muestra:** Número de artículos distintos comprados a cada proveedor (conteo de artículos no nulos).
- **Funcionalidad:** Medir la amplitud de surtido suministrado por proveedor y detectar proveedores con mayor diversidad de artículos.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de artículos únicos asociados a las compras de un proveedor.
- **Lógica:** 
  1. Excluir identificadores de artículo nulos.
  2. Contar valores distintos de artículo por proveedor en el período/filtro aplicado.

---

## Visual: Lista / tabla de proveedores
- **Tipo:** Tabla / listado
- **Qué muestra:** Relación de proveedores y atributos clave (nombre, identificación, etc.).
- **Funcionalidad:** Navegación y selección directa de proveedores; sirve como control maestro para filtrar el resto de visualizaciones.

---

## Visual: Selector de artículo
- **Tipo:** Selector (slicer) / tabla
- **Qué muestra:** Artículos disponibles en el catálogo de compras.
- **Funcionalidad:** Filtrar el informe por artículo para analizar compras, proveedores y movimiento por referencia.

---

## Visual: Artículos por familia (Jerarquía Familia → Artículo)
- **Tipo:** Jerarquía / matriz
- **Qué muestra:** Desglose de artículos agrupados por *familia nivel 1* y por artículo individual; puede mostrar proveedor asociado de forma agregada.
- **Funcionalidad:** Analizar surtido por familias, identificar concentraciones por familia y ver qué artículos concretos se compran dentro de cada familia. Permite seleccionar familias o artículos para filtrar el informe.

### Cálculo o lógica de la medida
- **Qué expresa:** Relación jerárquica entre familia y artículo y su asociación a proveedores.
- **Lógica:** 
  1. Agrupar artículos bajo su familia de nivel 1.
  2. Mostrar métricas (importe, unidades, proveedor principal) a ese nivel de detalle.
  3. Si se muestra proveedor agregado, aplicar función de agregación (por ejemplo, primer proveedor o proveedor principal según criterio).

---

## Visual: Estado de línea de compra
- **Tipo:** Gráfico (barra/donut)
- **Qué muestra:** Distribución de las líneas de compra por estado operativo (por ejemplo: pendiente, recibida, anulada).
- **Funcionalidad:** Monitorizar el estado de las líneas de pedido y detectar incidencias o acumulación de líneas en estados no concluyentes.

---

## Visual: Selector de almacén
- **Tipo:** Selector (slicer)
- **Qué muestra:** Almacenes o centros logísticos donde se registran las entradas de compras.
- **Funcionalidad:** Filtrar movimientos y métricas por ubicación física de recepción/almacenaje.

---

## Visual: Evolución mensual de compras — año actual vs año anterior
- **Tipo:** Gráfico de líneas o columnas comparativo
- **Qué muestra:** Importe de compras por mes comparando *año actual* y *año anterior*.
- **Funcionalidad:** Analizar estacionalidad y evolución interanual de las compras mes a mes; detectar desviaciones respecto al año anterior y tendencias de consumo.

### Cálculo o lógica de la medida
- **Qué expresa:** Comparativa mensual entre periodos contiguos (actual vs anterior).
- **Lógica:** 
  1. Agrupar importes por mes para el año actual.
  2. Obtener importe equivalente para el mismo mes del año anterior.
  3. Representar ambas series en paralelo para facilitar comparación.

---

## Visual: Eje / selector de mes
- **Tipo:** Eje / selector (slicer o dimensión de eje)
- **Qué muestra:** Meses del periodo analizado (ordenados por calendario).
- **Funcionalidad:** Servir como eje temporal en gráficos y permitir filtrar por mes concreto.

---

## Visual: Selector de año
- **Tipo:** Selector (slicer)
- **Qué muestra:** Años disponibles en el histórico de datos.
- **Funcionalidad:** Filtrar el informe por año fiscal o calendario para comparar periodos o ajustar el alcance temporal.

---

## Visual: Compra media por proveedor — unidades (periodo anterior)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Promedio de unidades por compra por proveedor en el *periodo anterior* (referencia para comparativa).
- **Funcionalidad:** Comparar la media de unidades por pedido entre el periodo actual y el pasado para identificar variaciones en el tamaño de pedido.

### Cálculo o lógica de la medida
- **Qué expresa:** Media de unidades por proveedor en el periodo de referencia anterior.
- **Lógica:** Mismo método que la medida de periodo actual, aplicada al periodo de comparación.

---

## Visual: Top N proveedores por cantidad (unidades)
- **Tipo:** Gráfico de ranking (Top N)
- **Qué muestra:** Proveedores ordenados por número de unidades suministradas (Top N).
- **Funcionalidad:** Identificar proveedores que aportan mayor volumen físico (unidades), útil para análisis logístico y de suministro.

### Cálculo o lógica de la medida
- **Qué expresa:** Ranking por sumatorio de unidades.
- **Lógica:** 
  1. Sumar unidades por proveedor.
  2. Ordenar descendente y seleccionar los N primeros según configuración.

---

## Visual: Compra media por proveedor — importe (periodo actual)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe medio de las compras por proveedor en el periodo actual.
- **Funcionalidad:** Evaluar el ticket medio económico por proveedor; ayuda a valorar políticas de negociación y condiciones de compra.

### Cálculo o lógica de la medida
- **Qué expresa:** Valor medio económico de las operaciones de compra por proveedor.
- **Lógica:** 
  1. Sumar importes de compra por proveedor.
  2. Dividir por el número de documentos o líneas que conforman la base del cálculo.

---

## Visual: Compra media por proveedor — importe (periodo anterior)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe medio de las compras por proveedor en el periodo anterior, para comparación.
- **Funcionalidad:** Contrastar el ticket medio actual con el del periodo anterior y detectar variaciones de coste o volumen.

---

## Visual: Estado de cabecera de compras
- **Tipo:** Gráfico (barra/donut)
- **Qué muestra:** Distribución de las órdenes/fact