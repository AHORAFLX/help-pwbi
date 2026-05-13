## Página: V.RENTABILIDAD

---

## Visual: Crecimiento de la rentabilidad
- **Tipo:** KPI
- **Qué muestra:** Variación porcentual de la rentabilidad respecto al periodo anterior.
- **Funcionalidad:** Indica de forma inmediata si la rentabilidad ha mejorado o empeorado; sirve como indicador principal para seguimiento ejecutivo y para activar filtros en el resto de la página.

### Cálculo o lógica de la medida
- **Qué expresa:** Cambio relativo de la rentabilidad entre el periodo seleccionado y el periodo de comparación (por ejemplo, año sobre año).
- **Lógica:**
  1. Calcula la rentabilidad total del periodo seleccionado.
  2. Calcula la rentabilidad total del periodo de comparación (periodo anterior).
  3. Devuelve (Rentabilidad periodo seleccionado - Rentabilidad periodo anterior) / Rentabilidad periodo anterior como porcentaje.

---

## Visual: Rentabilidad por año y cliente
- **Tipo:** Tabla / matriz
- **Qué muestra:** Desglose anual de *facturación*, *coste en el momento* y *rentabilidad* por cliente.
- **Funcionalidad:** Permite analizar qué clientes contribuyen más a la rentabilidad en cada año; sirve para ordenar, filtrar y exportar detalle por cliente y año.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma acumulada de rentabilidad y margen por cliente dentro del año seleccionado.
- **Lógica:**
  1. Agrega la facturación y el coste por cliente y año.
  2. Calcula la rentabilidad como diferencia entre facturación y coste.
  3. Calcula el margen como rentabilidad dividido por facturación cuando la facturación es distinta de cero.

---

## Visual: Selector de representante
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de representantes comerciales disponibles para filtrar.
- **Funcionalidad:** Filtra todos los visuales de la página por representante seleccionado, permitiendo análisis por responsable comercial.

---

## Visual: Rentabilidad — año anterior
- **Tipo:** KPI
- **Qué muestra:** Nivel de rentabilidad del periodo equivalente al año anterior.
- **Funcionalidad:** Sirve como referencia histórica para comparar con la rentabilidad actual y con el KPI de crecimiento.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad total acumulada del año inmediatamente anterior al seleccionado.
- **Lógica:**
  1. Filtra los datos al año anterior.
  2. Suma la rentabilidad neta de todas las transacciones dentro de ese año.

---

## Visual: Rentabilidad — año actual
- **Tipo:** KPI
- **Qué muestra:** Nivel de rentabilidad en el año seleccionado.
- **Funcionalidad:** Valor de referencia operativo para seguimiento continuo; se utiliza conjuntamente con el KPI de crecimiento para evaluar desempeño.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad total acumulada en el año en curso (según selección de calendario).
- **Lógica:**
  1. Filtra los datos al año activo.
  2. Suma la rentabilidad neta de todas las transacciones del año.

---

## Visual: Selector de año
- **Tipo:** Selector (slicer)
- **Qué muestra:** Años disponibles en el calendario para filtrar la información.
- **Funcionalidad:** Controla el periodo temporal de todos los visuales de la página; seleccionar un año recalcula KPIs, tablas y gráficos.

---

## Visual: Detalle de pedidos y líneas
- **Tipo:** Tabla detallada
- **Qué muestra:** Registro línea a línea de pedidos y facturas con dimensiones de empresa, pedido, línea, cliente, planta, artículo, fechas y estados, junto a importes calculados, coste, rentabilidad y márgenes.
- **Funcionalidad:** Permite análisis transaccional y auditoría completa de las cifras, filtrado por múltiples atributos (empresa, cliente, estado de línea/cabecera, fechas de pedido/albarán/factura, representante, artículo) y extracción de datos para conciliación o control.

### Cálculo o lógica de las medidas clave
- **Importe línea calculado:**
  - **Qué expresa:** Importe final asignado a cada línea tras aplicar unidades, descuentos y precios unitarios.
  - **Lógica:**
    1. Multiplica cantidad por precio unitario.
    2. Aplica descuentos de línea, descuentos de cabecera de pedido y descuentos de cabecera de factura según corresponda.
- **Coste en el momento:**
  - **Qué expresa:** Coste asociado a la línea en el momento de la transacción (puede incluir costes históricos o de adquisición).
  - **Lógica:**
    1. Toma el coste unitario vigente en la fecha relevante.
    2. Multiplica por la cantidad de la línea.
- **Rentabilidad y margen:**
  - **Qué expresa:** Rentabilidad en valor absoluto (facturación menos coste) y margen relativo (rentabilidad / facturación).
  - **Lógica:**
    1. Rentabilidad = Importe línea calculado - Coste en el momento.
    2. Margen = Rentabilidad / Importe línea calculado cuando el importe es distinto de cero.

---

## Visual: Selector de facturada
- **Tipo:** Selector (slicer)
- **Qué muestra:** Estado de facturación (por ejemplo: facturada / no facturada).
- **Funcionalidad:** Filtra los visuales para incluir solo líneas o pedidos según su estado de facturación, útil para distinguir cifra reconocida de cifra pendiente.

---

## Visual: Ventas por representante (importe)
- **Tipo:** Gráfico de barras
- **Qué muestra:** Importe total facturado por representante, junto con coste total y rentabilidad agregada por representante.
- **Funcionalidad:** Compara el rendimiento económico por representante; permite identificar quién aporta mayor facturación y quién genera mayor rentabilidad.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe facturado por representante y cálculo paralelo de coste y rentabilidad.
- **Lógica:**
  1. Suma importes calculados por representante.
  2. Suma costes en el momento por representante.
  3. Calcula rentabilidad como diferencia entre los dos anteriores y margen como proporción sobre la facturación.

---

## Visual: Rentabilidad por familia de artículo y año
- **Tipo:** Gráfico de columnas apiladas / barras
- **Qué muestra:** Comparativa anual de facturación, coste y rentabilidad por *familia de artículo* de primer nivel (con posibilidad de desglosar por familia de segundo nivel y artículo).
- **Funcionalidad:** Permite detectar qué familias de producto son más rentables y cómo evoluciona su contribución año a año; útil para decisiones de surtido y estrategia comercial.

---

## Visual: Selector de cliente
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de clientes disponibles para filtrar.
- **Funcionalidad:** Filtra todos los visuales por cliente; utilizado para análisis individualizado y revisión de cartera.

---

## Visual: Distribución por tipo de factura
- **Tipo:** Gráfico (barras o pastel)
- **Qué muestra:** Reparto de la actividad según tipos de factura (por ejemplo: factura normal, rectificativa, proforma).
- **Funcionalidad:** Ayuda a analizar la composición de la facturación por tipo y detectar impactos en la rentabilidad según el tipo de documento.

---

## Visual: Selector de provincia
- **Tipo:** Selector (slicer)
- **Qué muestra:** Provincias geográficas de los clientes o entregas.
- **Funcionalidad:** Filtra análisis geográfico y permite estudios de rentabilidad y facturación por territorio.

---

## Visual: Top artículos por año
- **Tipo:** Gráfico de barras
- **Qué muestra:** Ranking de artículos según facturación por año, con indicadores de coste, rentabilidad y margen por artículo.
- **Funcionalidad:** Identifica productos con mayor contribución económica y su rendimiento en términos de rentabilidad; útil para gestión de catálogo y promociones.

---

## Visual: Selector de empresa
- **Tipo:** Selector (slicer)
- **Qué muestra:** Entidades jurídicas o empresas del grupo disponibles en el modelo.
- **Funcionalidad:** Permite filtrar todo el informe por la empresa correspondiente para análisis por sociedad.

---

## Visual: Indicador Year-to-Date (YTD)
- **Tipo:** KPI / conmutador temporal
- **Qué muestra:** Valores acumulados hasta la fecha dentro del año (YTD) para las métricas principales (facturación, coste, rentabilidad).
- **Funcionalidad:** Activa el cálculo en modo acumulado del año en curso, facilitando comparaciones YTD frente a años anteriores.

---

## Visual: Selector de tipo de registro
- **Tipo:** Selector (slicer)
- **Qué muestra:** Tipos de registro en ventas (por ejemplo: pedido, albarán, factura).
- **Funcionalidad:** Filtra la granularidad de las transacciones mostradas en la página para enfocarse en el nivel operativo deseado.

---

## Visual: Selector de planta
- **Tipo:** Selector (slicer)
- **Qué muestra:** Plantas o centros logísticos de la empresa.
- **Funcionalidad:** Filtra datos por centro productivo o de expedición para analizar costes y rentabilidades por ubicación.

---

## Visual: Selector de mes
- **Tipo:** Selector (slicer)
- **Qué muestra:** Meses del año por nombre.
- **Funcionalidad:** Permite filtrar por mes para análisis por periodo corto y comparativas mensuales.

---