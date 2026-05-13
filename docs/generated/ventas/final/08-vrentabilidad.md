### Descripción general
La página muestra el análisis de rentabilidad de las ventas por diferentes dimensiones (año, cliente, representante, planta, artículo, familia, provincia y tipos de documento). Incluye indicadores de rentabilidad actual y anterior, evolución del crecimiento de la rentabilidad, y una tabla detallada de líneas/pedidos que permite investigar transacciones específicas y sus componentes económicos (importe facturado, coste y margen).

---

## Visual: Crecimiento de la rentabilidad (variación interanual o periodo)
- **Tipo:** Gráfico / KPI de evolución
- **Qué muestra:** La variación de la rentabilidad entre periodos (por ejemplo, año sobre año o periodo actual frente a periodo anterior). Mide el cambio porcentual o absoluto en la rentabilidad agregada.
- **Funcionalidad:** Permite identificar la tendencia de la rentabilidad en el tiempo y detectar mejoras o deterioros. Seleccionar un periodo en este visual filtra el resto de la página para analizar causas por dimensión.

### Cálculo o lógica de la medida
- **Qué expresa:** El crecimiento de la rentabilidad entre el periodo seleccionado y el periodo de comparación.
- **Lógica:** 
  1. Sumar la rentabilidad en el periodo actual.
  2. Sumar la rentabilidad en el periodo de comparación (por ejemplo, año anterior).
  3. Calcular la diferencia y/o el porcentaje de variación respecto al periodo de comparación.

---

## Visual: Selector de año y cliente (filtro combinado)
- **Tipo:** Selector (slicer) combinado / control de filtro
- **Qué muestra:** Permite seleccionar uno o varios años y clientes para filtrar el resto de visualizaciones de la página.
- **Funcionalidad:** Restringe el análisis a combinaciones específicas de año y cliente; útil para comparar rentabilidad por cliente en años concretos o para aislar un cliente y ver su contribución.

---

## Visual: Selector de representante
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de representantes comerciales para seleccionar uno o varios.
- **Funcionalidad:** Filtra el análisis por representante, permitiendo evaluar la rentabilidad y los indicadores por responsable comercial.

---

## Visual: Rentabilidad — Año anterior (indicador)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor agregado de la rentabilidad correspondiente al año anterior (o periodo de comparación establecido).
- **Funcionalidad:** Sirve como referencia histórica para comparar con la rentabilidad del año actual y calcular variaciones.

### Cálculo o lógica de la medida
- **Qué expresa:** La rentabilidad total acumulada en el periodo de comparación (p. ej., año anterior).
- **Lógica:**
  1. Filtrar las ventas por el periodo de comparación.
  2. Agregar la rentabilidad de las líneas facturadas en ese periodo.

---

## Visual: Rentabilidad — Año actual (indicador)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor agregado de la rentabilidad para el año en curso (o periodo seleccionado).
- **Funcionalidad:** Indicador principal para evaluar la salud de la rentabilidad actual y comparar con el periodo anterior o con objetivos internos.

### Cálculo o lógica de la medida
- **Qué expresa:** La rentabilidad total acumulada para el periodo actual seleccionado.
- **Lógica:**
  1. Filtrar las ventas por el periodo actual.
  2. Agregar la rentabilidad de las líneas correspondientes.

---

## Visual: Selector de año (filtro único)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de años disponibles en el calendario.
- **Funcionalidad:** Control principal de contexto temporal para toda la página; al cambiarlo se actualizan todos los visuales dependientes.

---

## Visual: Tabla de detalle de pedidos y líneas
- **Tipo:** Tabla / matriz detallada
- **Qué muestra:** Listado de empresas, pedidos e información de líneas asociadas: identificador de pedido, descripción, fechas (pedido, albarán, factura y actualizaciones), cliente, planta, artículo y familia, cantidades, importes de línea, costes y rentabilidad, estado del pedido y descuentos aplicados.
- **Funcionalidad:** Permite inspeccionar transacciones concretas, localizar pedidos o facturas específicas, identificar líneas con baja o negativa rentabilidad, y exportar datos para conciliación o análisis operativo. Admite ordenación y filtrado por columnas; al seleccionar una fila se filtran los demás visuales para aislar el contexto.

### Campos clave incluidos (interpretados)
- Empresa, ID de pedido, Descripción del pedido, Año del pedido, Cliente, Planta, Importe de la línea (calculado), Coste actual de la línea, Rentabilidad por línea, Margen, Representante, Artículo y descripción, Cantidad, Estado de la línea y de la cabecera, Fechas de albarán y factura, N.º de factura, Descuentos de línea y cabecera.

---

## Visual: Indicador — Facturado
- **Tipo:** KPI / tarjeta o semáforo
- **Qué muestra:** Indicador que refleja el estado o importe facturado según el contexto seleccionado (por ejemplo, importe facturado total o proporción facturada).
- **Funcionalidad:** Proporciona una vista inmediata del volumen facturado dentro del periodo y dimensiones seleccionadas, útil para comparar con coste y rentabilidad.

### Cálculo o lógica de la medida
- **Qué expresa:** El total facturado o el indicador de facturación en el periodo.
- **Lógica:**
  1. Agregar los importes de facturas emitidas en el periodo seleccionado.
  2. Aplicar filtros contextuales (cliente, planta, representante, etc.).

---

## Visual: Representantes vs Importe (rentabilidad por representante)
- **Tipo:** Gráfico (barra o columna)
- **Qué muestra:** Importe facturado y/o rentabilidad agregada por representante comercial, junto con coste y margen representativos.
- **Funcionalidad:** Identifica qué representantes aportan mayor facturación y rentabilidad, y detecta desviaciones de margen entre comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Comparativa entre importe facturado, coste y rentabilidad por representante.
- **Lógica:**
  1. Agrupar ventas por representante.
  2. Sumar importe facturado, coste actual y rentabilidad por grupo.
  3. Calcular margen como relación entre rentabilidad e importe facturado.

---

## Visual: Año vs Familia de artículos (rentabilidad por familia)
- **Tipo:** Gráfico (barra apilada / matriz)
- **Qué muestra:** Distribución de importe facturado, coste y rentabilidad por familia de artículo (nivel 1, nivel 2 y artículo) desglosada por año.
- **Funcionalidad:** Permite comparar la contribución de familias y subfamilias a la rentabilidad anual, detectar familias con márgenes reducidos o con impacto significativo en la rentabilidad total.

---

## Visual: Selector de cliente
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de clientes para seleccionar uno o varios.
- **Funcionalidad:** Filtra toda la página por cliente, facilitando análisis de rentabilidad por cliente individual o por grupo.

---

## Visual: Selector por tipo de factura
- **Tipo:** Selector (slicer)
- **Qué muestra:** Clasificación por tipo de documento de facturación (tipos de factura).
- **Funcionalidad:** Permite filtrar entre facturas normales, rectificativas, notas de abono u otros tipos definidos, para comparar su impacto en rentabilidad.

---

## Visual: Mapa o listado por provincia
- **Tipo:** Mapa o gráfico geográfico / selector regional
- **Qué muestra:** Distribución por provincia de alguna de las métricas clave (importe facturado, rentabilidad o número de clientes).
- **Funcionalidad:** Identifica regiones con mayor aportación a la facturación y rentabilidad; permite filtrar por provincia para análisis regional.

---

## Visual: Artículos por año (detalle por artículo)
- **Tipo:** Gráfico / tabla
- **Qué muestra:** Comparativa de importe facturado, coste y rentabilidad por artículo y año, con posibilidad de agrupar por familias.
- **Funcionalidad:** Detecta artículos con alta contribución o con margenes negativos; facilita decisiones de surtido y fijación de precios.

---

## Visual: Selector de empresa
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de empresas del grupo o entidades consolidadas.
- **Funcionalidad:** Permite alternar el análisis entre empresas para ver rentabilidad por entidad.

---

## Visual: Indicador Year-To-Date (YTD)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado acumulado desde inicio de año hasta la fecha seleccionada (por ejemplo, importe facturado o rentabilidad YTD).
- **Funcionalidad:** Mide el desempeño acumulado en el año en curso y sirve para compararlo con periodos anteriores o presupuestos.

---

## Visual: Selector por tipo de registro
- **Tipo:** Selector (slicer)
- **Qué muestra:** Tipos de registro de ventas (por ejemplo, órdenes, facturas, albaranes u otros estados de registro).
- **Funcionalidad:** Filtra la información según la naturaleza del registro, útil para aislar datos de facturación definitiva frente a registros provisionales.

---

## Visual: Selector de planta
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de plantas productivas o centros logísticos.
- **Funcionalidad:** Permite filtrar el análisis por origen de suministro o centro operativo para valorar la rentabilidad por planta.

---

## Visual: Selector de nombre de mes
- **Tipo:** Selector (slicer) o eje temporal
- **Qué muestra:** Meses del año para filtrar o desglosar las métricas a nivel mensual.
- **Funcionalidad:** Facilita el análisis estacional de la rentabilidad y la comparación mes a mes dentro del año seleccionado.

---

## Visual: Artículos por familia (detalle de catálogo)
- **Tipo:** Tabla o gráfico jerárquico
- **Qué muestra:** Relación entre artículo, familia nivel 1 y familia nivel 2 con métricas de importe facturado, coste y rentabilidad.
- **Funcionalidad:** Permite navegar jerárquicamente desde familia hasta artículo para identificar productos críticos en términos de margen.

---

## Visual: Selector de clientes (vista alternativa)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Otra instancia para elegir clientes (posiblemente con otra presentación o con jerarquía).
- **Funcionalidad:** Proporciona un control adicional de filtrado por cliente, mejorando la usabilidad cuando se usan varios slicers simultáneos.

---

## Visual: Indicador de coste en el momento (Coste actual)
- **Tipo:** Medidor / KPI
- **Qué muestra:** Coste estimado o registrado en el momento de análisis (coste actual) asociado a las ventas.
- **Funcionalidad:** Permite comparar coste frente a importe facturado para entender la presión sobre la rentabilidad. Se utiliza como input en cálculos de rentabilidad y margen.

### Cálculo o lógica de la medida
- **Qué expresa:** El coste aplicado a las líneas de venta según la valoración vigente en el momento.
- **Lógica:**
  1. Asignar el coste vigente a cada línea de venta.
  2. Agregar por nivel de análisis (producto, cliente, representante, etc.).

---

## Visual: Margen en el momento (porcentaje)
- **Tipo:** KPI / gráfico pequeño
- **Qué muestra:** Margen calculado con los importes facturados y el coste en el momento analizado, generalmente expresado en porcentaje.
- **Funcionalidad:** Permite evaluar la eficiencia comercial y la diferencia entre precio de venta y coste real; sirve para priorizar acciones en artículos o clientes con margen bajo.

### Cálculo o lógica de la medida
- **Qué expresa:** La proporción de rentabilidad sobre el importe facturado.
- **Lógica:**
  1. Calcular rentabilidad agregada.
  2. Dividir entre importe facturado agregado para obtener el porcentaje de margen.

---

Nota: Todos los selectores (año, mes, cliente, representante, empresa, planta, provincia, familia, artículo, tipo de factura y tipo de registro) interactúan entre sí y con los gráficos/tabla para permitir análisis multidimensional. La tabla detallada actúa como el punto de entrada para auditoría transaccional y verificación de causas detrás de los indicadores agregados.