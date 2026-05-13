### Descripción general
La página "V.RENTABILIDAD" presenta el análisis de rentabilidad de las ventas por dimensiones clave (cliente, representante, empresa, planta, artículo y periodo). Agrupa indicadores de rentabilidad actuales y comparativos (año actual vs año anterior), desgloses por pedidos/lineas y filtros para acotar el análisis por diferentes atributos de ventas y calendario.

---

## Visual: Crecimiento de la rentabilidad
- **Tipo:** KPI
- **Qué muestra:** Variación relativa de la rentabilidad entre periodos comparados (crecimiento porcentual).
- **Funcionalidad:** Permite identificar de forma inmediata si la rentabilidad ha mejorado o empeorado respecto al periodo de comparación; sirve como indicador de alto nivel para priorizar análisis detallados en la misma página.

### Cálculo o lógica de la medida
- **Qué expresa:** Porcentaje de crecimiento de la rentabilidad entre el periodo seleccionado y el periodo de referencia.
- **Lógica:**
  1. Obtener la rentabilidad del periodo actual.
  2. Obtener la rentabilidad del periodo de referencia (p. ej. año anterior).
  3. Calcular la diferencia y dividirla por la rentabilidad del periodo de referencia.
  4. Presentar el resultado en forma porcentual y con formato KPI (valor y variación).

---

## Visual: Evolución por año y cliente
- **Tipo:** Gráfico (barras o columnas agrupadas)
- **Qué muestra:** Importe facturado, coste y rentabilidad agregados por año y por cliente.
- **Funcionalidad:** Permite comparar clientes entre años y ver la contribución de cada cliente a la facturación, coste y rentabilidad; sirve para detectar clientes clave y cambios interanuales.

### Cálculo o lógica de las medidas mostradas
- **Qué expresa:** Valores agregados por cliente y año de: importe facturado, coste y rentabilidad.
- **Lógica:**
  1. Agregar importe facturado por cliente y año.
  2. Agregar coste por cliente y año (coste actualizado en el momento del análisis).
  3. Calcular rentabilidad como diferencia entre importe facturado y coste.
  4. Calcular margen como rentabilidad dividida por importe facturado (si procede).

---

## Visual: Selector de representante
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de representantes comerciales disponibles para filtrar la página.
- **Funcionalidad:** Filtra todas las visualizaciones de la página por representante seleccionado para analizar su contribución a facturación y rentabilidad.

---

## Visual: Rentabilidad año anterior
- **Tipo:** KPI
- **Qué muestra:** Valor absoluto de rentabilidad correspondiente al año anterior.
- **Funcionalidad:** Indicador de referencia histórica que se utiliza junto con la rentabilidad del año actual para calcular variaciones y crecimiento.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad acumulada en el periodo del año anterior.
- **Lógica:**
  1. Filtrar datos al rango equivalente del año anterior.
  2. Sumar la rentabilidad sobre ese rango.
  3. Presentar el valor como referencia comparativa.

---

## Visual: Rentabilidad año actual
- **Tipo:** KPI
- **Qué muestra:** Valor absoluto de rentabilidad correspondiente al año en curso.
- **Funcionalidad:** Indicador principal para seguimiento del desempeño de rentabilidad en el año seleccionado; se compara con el KPI del año anterior y con el KPI de crecimiento.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad acumulada en el periodo del año actual.
- **Lógica:**
  1. Filtrar datos al rango del año actual (según el selector de año o YTD).
  2. Sumar la rentabilidad en ese rango.
  3. Presentar el valor como KPI.

---

## Visual: Selector de año
- **Tipo:** Selector (slicer)
- **Qué muestra:** Años disponibles en el calendario para filtrar el resto de visualizaciones.
- **Funcionalidad:** Permite seleccionar uno o varios años para limitar el análisis temporal de facturación, coste y rentabilidad.

---

## Visual: Tabla detallada de pedidos y líneas
- **Tipo:** Tabla detallada
- **Qué muestra:** Listado de pedidos y líneas con detalle por empresa, pedido, descripción, fechas (pedido, albarán, factura), cliente, planta, artículo, cantidades, importes (línea y unitario), costes, rentabilidad, margen, estados del pedido y contadores de albaranes/facturas, y descuentos aplicados.
- **Funcionalidad:** Permite inspeccionar a nivel transaccional las líneas que componen la facturación y rentabilidad; es el principal visual para auditoría y análisis por pedido/linea.

### Cálculo o lógica de las columnas clave
- **Qué expresa:** Valores transaccionales y agregados por línea/pedido: importe línea calculado, coste en el momento, rentabilidad por línea, margen, y descuentos.
- **Lógica:**
  1. Mostrar cada línea de pedido con sus atributos descriptivos (empresa, cliente, artículo, representante, planta).
  2. Incluir fechas relevantes con posibilidad de agrupar por año.
  3. Calcular importe de la línea según reglas comerciales (importe unitario × cantidad menos descuentos).
  4. Determinar coste en el momento asociado a la línea y derivar rentabilidad = importe línea - coste.
  5. Mostrar margen = rentabilidad / importe línea (cuando importe ≠ 0).
  6. Presentar estados de línea y cabecera y contadores de albaranes/facturas asociados.

---

## Visual: Estado facturado (filtro)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Estados de facturación disponibles (p. ej. facturado/no facturado).
- **Funcionalidad:** Filtra la visualización para mostrar únicamente líneas o pedidos según su estado de facturación.

---

## Visual: Representantes vs facturación
- **Tipo:** Gráfico (columnas o barras)
- **Qué muestra:** Importe facturado por representante, junto con coste, rentabilidad y margen por representante.
- **Funcionalidad:** Permite comparar el desempeño comercial entre representantes: quién aporta mayor facturación, qué coste genera y cuál es la rentabilidad/margen asociado.

### Cálculo o lógica de las medidas mostradas
- **Qué expresa:** Agregados por representante de: importe facturado, coste en el momento, rentabilidad y margen.
- **Lógica:**
  1. Agregar importe por representante.
  2. Agregar coste asociado a las ventas del representante.
  3. Calcular rentabilidad y margen por representante para valorar calidad comercial.

---

## Visual: Evolución por año y familia de artículo (nivel 1)
- **Tipo:** Gráfico (barras apiladas o línea con desagregación)
- **Qué muestra:** Importe facturado, coste y rentabilidad por año y por familia de artículo (nivel 1 y posible drill a nivel 2 o artículo).
- **Funcionalidad:** Facilita detectar qué familias de producto aportan más margen y cómo evolucionan por año; admite navegación por jerarquía a familias y artículos.

### Cálculo o lógica de las medidas mostradas
- **Qué expresa:** Agregados por familia y año de: importe facturado, coste y rentabilidad.
- **Lógica:**
  1. Filtrar por año seleccionado.
  2. Agregar importes y costes por familia de producto.
  3. Calcular rentabilidad y margen por familia.

---

## Visual: Selector de cliente
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar el informe.
- **Funcionalidad:** Permite focalizar el análisis en uno o varios clientes para ver sus cifras de facturación y rentabilidad.

---

## Visual: Selector de tipo de factura
- **Tipo:** Selector (slicer)
- **Qué muestra:** Tipos de factura disponibles (p. ej. factura standard, rectificativa, etc.).
- **Funcionalidad:** Restringe el análisis a tipos específicos de documentos para entender su impacto en la rentabilidad.

---

## Visual: Selector de provincia
- **Tipo:** Selector (slicer) / mapa (según diseño)
- **Qué muestra:** Provincias geográficas asociadas a clientes o entregas.
- **Funcionalidad:** Filtra por ámbito geográfico para analizar variaciones de rentabilidad por provincia; si está configurado como mapa, permite análisis espacial de la rentabilidad.

---

## Visual: Evolución por año y artículo
- **Tipo:** Gráfico (top N / barras)
- **Qué muestra:** Importe facturado, coste y rentabilidad por artículo y año.
- **Funcionalidad:** Identificar artículos con mejor o peor rentabilidad, ver evolución anual y detectar productos que requieren acciones comerciales o de precio.

---

## Visual: Selector de empresa
- **Tipo:** Selector (slicer)
- **Qué muestra:** Empresas del grupo o unidades legales disponibles en los datos.
- **Funcionalidad:** Permite segmentar la información por empresa para análisis de cuentas separadas o consolidado.

---

## Visual: Selector YTD (Año hasta la fecha)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Opción para visualizar datos acumulados "Year To Date" frente a periodos completos.
- **Funcionalidad:** Activa o desactiva el cálculo acumulado hasta la fecha actual del año, útil para comparar rendimiento parcial del año con años completos.

### Cálculo o lógica del modo YTD
- **Qué expresa:** Valores acumulados desde el inicio del año hasta la fecha de corte seleccionada.
- **Lógica:**
  1. Definir fecha de corte (hoy o fecha seleccionada en el informe).
  2. Acumular valores desde 1 de enero hasta la fecha de corte.
  3. Presentar los totales YTD para las medidas de facturación, coste y rentabilidad.

---

## Visual: Selector de tipo de registro
- **Tipo:** Selector (slicer)
- **Qué muestra:** Tipos de registro de ventas (p. ej. pedido, albarán, factura).
- **Funcionalidad:** Filtra las visualizaciones por tipo de registro para aislar la etapa comercial o administrativa de interés.

---

## Visual: Selector de planta
- **Tipo:** Selector (slicer)
- **Qué muestra:** Plantas o centros productivos/almacenes asociados a las ventas.
- **Funcionalidad:** Permite analizar cómo la planta origen afecta a costes y rentabilidad, y comparar desempeño entre plantas.

---

## Visual: Selector de mes (nombre)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Meses del año por nombre para filtrar temporalmente.
- **Funcionalidad:** Facilita análisis estacional y comparaciones mensuales de facturación y rentabilidad.

---