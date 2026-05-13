---

## Visual: Selector periodo YTD (Año en curso - YTD)
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite activar el criterio *año en curso* (YTD) para filtrar el resto de visualizaciones por el tramo desde inicio de año hasta la fecha seleccionada.
- **Funcionalidad:** Usado para comparar acumulados del año hasta la fecha frente a periodos anteriores. Al activar/desactivar modifica automáticamente medidas de año actual y comparativas.

---

## Visual: Selector de empleado (Comprador)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados que actúan como compradores o responsables de las compras.
- **Funcionalidad:** Filtra análisis por comprador para ver facturación, unidades y pedidos asociados a un empleado concreto.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el histórico de compras.
- **Funcionalidad:** Determina el contexto temporal principal del informe. Afecta a medidas de año actual y año anterior y a la serie mensual.

---

## Visual: Top artículos por facturación (Artículos vs. Facturación año actual)
- **Tipo:** gráfico (barra o tabla con ordenación)
- **Qué muestra:** Ranking de artículos ordenado por facturación en el año actual.
- **Funcionalidad:** Identificar los artículos que concentran mayor gasto en compras durante el año en curso. Permite seleccionar un artículo para filtrar otras visualizaciones y profundizar en su comportamiento.

### Cálculo o lógica de la medida
- **Qué expresa:** Facturación del año actual en compras por artículo.
- **Lógica:** Suma del importe de compra por líneas/ facturas filtradas al año seleccionado (o YTD si está activo). Normalmente excluye movimientos no contabilizados o anulados según el estado.

---

## Visual: KPI — Número de proveedores (Año actual vs. Año anterior)
- **Tipo:** KPI / tarjeta comparativa
- **Qué muestra:** Número de proveedores distintos con actividad en el año actual y en el año anterior.
- **Funcionalidad:** Medir la evolución de la base de proveedores (expansión o reducción). Es útil para detectar cambios en la cobertura de suministro y dependencia de proveedores.

---

## Visual: Facturación por familia (Familia nivel 1 vs. Facturación año actual)
- **Tipo:** gráfico (barra / treemap)
- **Qué muestra:** Desglose de la facturación de compras por *familia nivel 1* de artículos en el año actual.
- **Funcionalidad:** Permite identificar cuáles familias de producto acaparan el mayor gasto y priorizar análisis por categoría.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o unidades legales para las que se registran las compras.
- **Funcionalidad:** Filtra el informe por empresa para ver datos consolidables por sociedad o unidad de negocio.

---

## Visual: Media de unidades compradas por artículo (actual)
- **Tipo:** KPI / medida
- **Qué muestra:** Promedio de unidades compradas por artículo en el periodo actual.
- **Funcionalidad:** Ayuda a entender tamaños medios de compra por artículo, útil para decisiones de stock y negociación con proveedores.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de unidades compradas por artículo en el periodo en contexto.
- **Lógica:** Total de unidades compradas en el periodo dividido por el número de pedidos o por el número de líneas (según la definición operativa), filtrado por periodo actual y estados válidos.

---

## Visual: Serie mensual de facturación (Meses vs. Facturación año actual y anterior)
- **Tipo:** gráfico (línea o columnas comparativas)
- **Qué muestra:** Evolución mensual de la facturación de compras del año actual comparada con el año anterior.
- **Funcionalidad:** Permite comparar estacionalidad y detectar desviaciones mes a mes. El selector de mes o año contextualiza la serie.

---

## Visual: Unidades compradas (Actual vs. Anterior)
- **Tipo:** gráfico / KPI comparativo
- **Qué muestra:** Comparativa de unidades totales compradas entre el periodo actual y el mismo periodo del año anterior.
- **Funcionalidad:** Analizar tendencias en volumen de compras y detectar aumentos o reducciones en demanda o aprovisionamiento.

---

## Visual: Selector de artículo (lista)
- **Tipo:** selector (slicer / tabla)
- **Qué muestra:** Lista completa de artículos disponibles en el catálogo.
- **Funcionalidad:** Filtrar el resto del informe por un artículo concreto para ver su facturación, unidades y medias asociadas.

---

## Visual: Selector de almacén
- **Tipo:** selector (slicer)
- **Qué muestra:** Almacenes o ubicaciones logísticas donde se registran las entradas de compras.
- **Funcionalidad:** Permite analizar compras por centro de almacenaje para rastrear costes logísticos y distribución de inventario.

---

## Visual: Estado de pedidos (Cabecera)
- **Tipo:** gráfico (pastel / barras)
- **Qué muestra:** Distribución de pedidos por estado a nivel de cabecera (por ejemplo: recibido, pendiente, anulado).
- **Funcionalidad:** Visualizar el estado global de pedidos para priorizar acciones operativas (por ejemplo, atender pedidos pendientes).

---

## Visual: Media importe por factura por artículo (actual)
- **Tipo:** KPI / medida
- **Qué muestra:** Importes medios por factura asociados a cada artículo en el periodo actual.
- **Funcionalidad:** Evaluar el coste medio por factura/artículo para negociar condiciones con proveedores o revisar políticas de compra.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe medio por factura para cada artículo en el periodo en contexto.
- **Lógica:** Suma de importes facturados por artículo dividida por el número de facturas que incluyen ese artículo, filtrado por periodo actual y estados válidos.

---

## Visual: Proveedores activos por facturación (Proveedor vs. Facturación año actual)
- **Tipo:** gráfico (tabla / barra)
- **Qué muestra:** Listado o ranking de proveedores ordenado por facturación en el año actual.
- **Funcionalidad:** Identificar proveedores clave por volumen de compra y facilitar la selección para análisis o negociaciones.

---

## Visual: Estado de líneas de pedido
- **Tipo:** gráfico (pastel / barras)
- **Qué muestra:** Distribución de líneas de pedido por estado (por ejemplo: pendiente, servida parcialmente, servida totalmente).
- **Funcionalidad:** Detectar cuellos de botella en el cumplimiento de líneas y su impacto en stock y servicio.

---

## Visual: Pedidos pendientes (conteo)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número total de pedidos pendientes por atender.
- **Funcionalidad:** Indicador operativo clave para equipos de compras y logística; sirve para priorizar gestión de compras y contactos con proveedores.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de pedidos cuyo estado está clasificado como pendiente según la definición operativa.
- **Lógica:** Filtra pedidos por estados considerados pendientes y suma el recuento único de cabeceras no cerradas.

---

## Visual: Comparador anual de facturación (Año anterior vs. Año actual)
- **Tipo:** gráfico / KPI comparativo
- **Qué muestra:** Valores de facturación agregada para el año anterior y para el año actual.
- **Funcionalidad:** Evaluar la evolución anual del gasto en compras y calcular variación absoluta o porcentual entre ambos años.

---

## Visual: Selector de proveedor (lista simple)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de proveedores disponible en la base de datos.
- **Funcionalidad:** Filtra el informe por proveedor seleccionado para analizar facturación, volúmenes y estados de pedidos relacionados.

---

## Visual: Selector de mes (Nombre de mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de los meses (enero, febrero, ...) para filtrar la serie temporal o comparar meses concretos.
- **Funcionalidad:** Permite aislar un mes para análisis puntual o comparar meses equivalentes entre años.

---

## Visual: KPI — Facturación año actual (tarjeta individual)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor total de la facturación de compras en el año actual dentro del contexto de filtros seleccionados.
- **Funcionalidad:** Indicador principal del gasto en compras; se usa en combinación con comparativos y desgloses.

### Cálculo o lógica de la medida
- **Qué expresa:** Facturación total de compras para el año actual.
- **Lógica:** Suma de importes de facturas/ líneas en el periodo del año seleccionado (o YTD si está activo), sujeta a filtros de estado y selección de entidades (empresa, proveedor, almacén, etc.).

---

## Visual: KPI — Facturación año anterior (tarjeta individual)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor total de la facturación de compras en el año anterior al seleccionado.
- **Funcionalidad:** Referencia histórica para comparar desempeño y calcular variaciones respecto al año actual.

### Cálculo o lógica de la medida
- **Qué expresa:** Facturación total del periodo equivalente del año anterior.
- **Lógica:** Igual que la facturación del año actual, pero desplazando el contexto temporal al año anterior (mismo rango de fechas comparativo).

---

## Visual: Tabla o lista de artículos (detalle)
- **Tipo:** tabla
- **Qué muestra:** Relación de artículos con atributos relevantes (nombre, familia, unidades, importe).
- **Funcionalidad:** Permite inspeccionar el detalle por artículo, ordenar y exportar para análisis operativo o auditoría.

---

## Visual: Tabla o lista de proveedores (detalle)
- **Tipo:** tabla
- **Qué muestra:** Información detallada de proveedores (nombre, código, facturación, unidades).
- **Funcionalidad:** Soporte para informes de proveedor, conciliación y preparación de negociaciones.

---

## Visual: Conteo/indicador de proveedores por año (detalle adicional)
- **Tipo:** gráfico / tarjeta
- **Qué muestra:** Número de proveedores que han tenido actividad en el periodo en contexto (puede aparecer desglosado por año).
- **Funcionalidad:** Complementa los KPI de número de proveedores para análisis temporal y segmentación.

---

## Visual: Top familias / mes (Meses vs. Facturación por familia)
- **Tipo:** gráfico (columnas apiladas / treemap)
- **Qué muestra:** Distribución de la facturación mensual por familias de artículo, permitiendo ver qué familias contribuyen cada mes.
- **Funcionalidad:** Analizar estacionalidad por categoría y detectar meses con mayor concentración de gasto en determinadas familias.

---