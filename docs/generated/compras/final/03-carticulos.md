### Visual: Tabla proveedores — artículos con historial de compras
- **Tipo:** tabla/matriz.
- **Qué muestra:** Relación entre proveedor y artículo con datos clave de compras: artículo, fecha de última compra, cantidades compradas en distintos periodos (incluido último año) y totales de cantidad.
- **Funcionalidad:** Permite analizar el historial de compras por proveedor y artículo, identificar cuándo se realizó la última compra y comparar volúmenes adquiridos en diferentes horizontes temporales. Sirve para filtrar el resto del informe por proveedor o artículo seleccionados.

---

### Visual: Filtro estado de documento de compra
- **Tipo:** selector (slicer) / filtro por estado.
- **Qué muestra:** Estados de cabecera de las compras (por ejemplo: Pendiente, Recepcionado, Facturado).
- **Funcionalidad:** Filtra todas las visualizaciones del informe según el estado del documento de compra seleccionado para centrar el análisis en pedidos abiertos, recepciones o compras ya facturadas.

---

### Visual: Selector de año
- **Tipo:** selector (slicer).
- **Qué muestra:** Años del calendario disponibles en el modelo.
- **Funcionalidad:** Permite cambiar el periodo temporal principal del informe; condiciona métricas anuales, acumulados y comparativos.

---

### Visual: Selector de empresa
- **Tipo:** selector (slicer).
- **Qué muestra:** Empresas o sociedades del grupo.
- **Funcionalidad:** Filtra el informe por la empresa seleccionada para analizar compras, stock y facturación por entidad jurídica.

---

### Visual: Clasificación por facturación acumulada y ABC
- **Tipo:** gráfico combinado / barras o matriz con indicadores.
- **Qué muestra:** Facturación acumulada por artículo, su participación porcentual en la facturación de compras y la clasificación ABC asignada a cada artículo.
- **Funcionalidad:** Identifica los artículos más relevantes por impacto en la facturación de compras y su categoría ABC para priorizar gestión de proveedores y stock.

### Cálculo o lógica de la medida
- **Qué expresa:** *Porcentaje de facturación acumulada por artículo y clasificación ABC.*
- **Lógica:**
  1. Ordenar artículos por facturación acumulada descendente.
  2. Calcular la aportación individual de cada artículo respecto al total de facturación de compras.
  3. Calcular el porcentaje acumulado.
  4. Asignar clase A/B/C según umbrales de contribución acumulada (criterio del informe: A hasta 70% acumulado, B desde 70% hasta 90%, C resto).

---

### Visual: Detalle de artículo por familia, stock y compras
- **Tipo:** tabla/matriz detallada.
- **Qué muestra:** Artículo, familia nivel 1 y 2, fecha de última compra, cantidades compradas en distintos periodos, clave de almacén, stock por almacén y marca.
- **Funcionalidad:** Proporciona una vista operativa para controlar inventarios y demanda histórica por familia/marca/almacén; útil para decisiones de aprovisionamiento y rotación.

---

### Visual: Media de importe de compra por artículo — periodo anterior
- **Tipo:** KPI / tarjeta.
- **Qué muestra:** Media del importe facturado por artículo en el periodo anterior.
- **Funcionalidad:** Indica el valor medio de compra por artículo en el periodo precedente, útil para comparar tendencias de precios o variaciones de coste.

### Cálculo o lógica de la medida
- **Qué expresa:** *Media del importe facturado por artículo en el periodo anterior.*
- **Lógica:**
  1. Sumar el importe facturado de compras del artículo en el periodo anterior.
  2. Dividir por el número de líneas de compra del artículo en ese mismo periodo (media por línea de compra).

---

### Visual: Selector de artículo (búsqueda)
- **Tipo:** selector (slicer) / cuadro de búsqueda.
- **Qué muestra:** Lista de artículos con capacidad de búsqueda por nombre.
- **Funcionalidad:** Permite centrar el resto de visualizaciones en un artículo concreto para analizar su historial de compras, stock y ventas relacionadas.

---

### Visual: Media de importe de compra por artículo — periodo actual
- **Tipo:** KPI / tarjeta.
- **Qué muestra:** Media del importe facturado por artículo en el periodo actual.
- **Funcionalidad:** Facilita la comparación inmediata con la media del periodo anterior para detectar variaciones de coste.

### Cálculo o lógica de la medida
- **Qué expresa:** *Media del importe facturado por artículo en el periodo actual.*
- **Lógica:**
  1. Sumar el importe facturado de compras del artículo en el periodo actual.
  2. Dividir por el número de líneas de compra del artículo en el periodo actual (media por línea de compra).

---

### Visual: Toggle Year-to-Date (YTD)
- **Tipo:** selector (slicer) / indicador temporal.
- **Qué muestra:** Activación o vista de Year-to-Date (acumulado del año hasta la fecha).
- **Funcionalidad:** Cambia las métricas del informe entre valores acumulados hasta la fecha y valores por periodo completo, afectando comparativos y acumulados.

---

### Visual: Selector de mes (nombre del mes)
- **Tipo:** selector (slicer) / eje temporal.
- **Qué muestra:** Meses del año por nombre.
- **Funcionalidad:** Permite filtrar o segmentar el informe por mes concreto para análisis estacional o comparativo mensual.

---

### Visual: Selector de almacén
- **Tipo:** selector (slicer).
- **Qué muestra:** Almacenes disponibles.
- **Funcionalidad:** Filtra stock, compras por almacén y permite ver la distribución de existencias y compras por ubicación física.

---

### Visual: Filtro estado de línea de compra
- **Tipo:** selector (slicer) / filtro por estado de línea.
- **Qué muestra:** Estados de las líneas de compra (por ejemplo: Pendiente, Recepcionada, Anulada).
- **Funcionalidad:** Afina el análisis a líneas con un estado concreto, útil para seguimiento de incidencias o recepciones pendientes.

---

### Visual: Media de unidades compradas por artículo — periodo anterior
- **Tipo:** KPI / tarjeta.
- **Qué muestra:** Media de unidades compradas por artículo en el periodo anterior.
- **Funcionalidad:** Mide la cantidad media por operación/periodo y permite detectar cambios en volúmenes adquiridos.

### Cálculo o lógica de la medida
- **Qué expresa:** *Media de unidades compradas por artículo en el periodo anterior.*
- **Lógica:**
  1. Sumar las unidades compradas del artículo en el periodo anterior.
  2. Dividir por el número de líneas de compra del artículo en ese periodo (media por línea).

---

### Visual: Selector de proveedor
- **Tipo:** selector (slicer) / lista.
- **Qué muestra:** Proveedores existentes en el modelo.
- **Funcionalidad:** Filtra el informe por proveedor para analizar compras, plazos y volúmenes asociados a cada suministrador.

---

### Visual: Selector de empleado
- **Tipo:** selector (slicer).
- **Qué muestra:** Empleados (p. ej. compradores o responsables).
- **Funcionalidad:** Permite analizar actividad de compras por responsable, útil para medir desempeño y cargas por empleado.

---

### Visual: Facturación de compras del año actual por artículo
- **Tipo:** gráfico de barras / tabla con filtro.
- **Qué muestra:** Importe facturado de compras en el año actual por artículo.
- **Funcionalidad:** Permite identificar los artículos con mayor gasto en compras durante el año en curso; sirve para priorizar negociaciones con proveedores o revisar contratos.

---

### Visual: Media de unidades compradas por artículo — periodo actual
- **Tipo:** KPI / tarjeta.
- **Qué muestra:** Media de unidades compradas por artículo en el periodo actual.
- **Funcionalidad:** Permite comparar volumen medio actual frente al periodo anterior y detectar incrementos o decrementos en unidades compradas.

### Cálculo o lógica de la medida
- **Qué expresa:** *Media de unidades compradas por artículo en el periodo actual.*
- **Lógica:**
  1. Sumar las unidades compradas del artículo en el periodo actual.
  2. Dividir por el número de líneas de compra del artículo en el periodo actual (media por línea).

---

### Visual: Unidades compradas actuales por artículo
- **Tipo:** tabla / lista.
- **Qué muestra:** Identificador del artículo y unidades compradas en el periodo actual.
- **Funcionalidad:** Lista operativa para ver rápidamente qué artículos han tenido compras recientes y su volumen en el periodo actual; sirve como insumo para reposición y control de consumo.