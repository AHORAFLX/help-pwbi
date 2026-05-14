Esta página muestra la distribución geográfica de la actividad comercial y dispone de selectores para segmentar por fecha, cliente, planta, artículo, representante y jerarquías geográficas (país, provincia). El elemento central es un mapa que representa importes facturados por ubicaciones de planta y/o provincia del cliente, acompañado de tablas y filtros que permiten analizar la facturación por dimensión.

---

## Visual: Selector de año
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de años del calendario para filtrar el resto de visualizaciones por año.
- **Funcionalidad:** Permite seleccionar uno o varios años para acotar los datos temporalmente; afecta a todos los visuales de la página que dependen del periodo.

---

## Visual: Selector de cliente
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Relación de clientes disponibles para filtrar el análisis.
- **Funcionalidad:** Filtra el mapa, tablas y métricas por cliente o conjunto de clientes seleccionados; útil para analizar la distribución geográfica y facturación por cliente.

---

## Visual: Mapa de plantas (Planta y Provincia de planta)
- **Tipo:** *mapa/visual geográfico*
- **Qué muestra:** Ubicación de las plantas con datos asociados de provincia y país de la planta; puede combinarse con importes facturados para dimensionar símbolos o colorear áreas.
- **Funcionalidad:** Visualiza la concentración de actividad por planta y provincia de planta; permite identificar centros productivos con mayor facturación o densidad de clientes asociados.

### Cálculo o lógica de la medida
- **Qué expresa:** Importes facturados asociados a cada planta.
- **Lógica:** Agregación de importes por ubicación de planta, respetando los filtros de cliente, periodo, artículo y otros selectores de la página. Si hay un filtro específico de "Planta Total", se utiliza para incluir/excluir totales agregados por planta.

---

## Visual: Mapa/Gráfico por provincia de cliente y facturación total
- **Tipo:** *mapa o gráfico geográfico con métrica*
- **Qué muestra:** Distribución de la facturación total por provincia del cliente.
- **Funcionalidad:** Permite comparar importes facturados entre provincias de los clientes; sirve para identificar zonas con mayor volumen de ventas y priorizar acciones comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Facturación total por provincia de cliente.
- **Lógica:** Suma de importes facturados por provincia del cliente, respetando los selectores de periodo, cliente y posibles filtros adicionales.

---

## Visual: Selector de mes (Nombre del mes)
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Meses del año en formato de nombre para filtrar temporalmente la vista.
- **Funcionalidad:** Permite filtrar por mes o comparar meses dentro del año seleccionado; afecta a los cálculos de facturación mostrados en la página.

---

## Visual: Selector de provincia (Provincias)
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de provincias disponibles (posible uso para clientes o plantas).
- **Funcionalidad:** Filtra visualizaciones por provincia seleccionada, útil para análisis regionales o para centrar el mapa en áreas concretas.

---

## Visual: Tabla cliente — país y facturación
- **Tipo:** *tabla / matriz*
- **Qué muestra:** Relación de clientes con su país y la facturación total asociada.
- **Funcionalidad:** Proporciona una vista detallada por cliente y país para identificar aportaciones individuales a la facturación y apoyar el análisis geográfico mostrado en el mapa.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe total facturado por cliente.
- **Lógica:** Agregación (suma) de importes facturados a nivel de cliente, filtrada por los selectores de la página (año, mes, planta, etc.).

---

## Visual: Selector de empresa
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de empresas (razones sociales o unidades legales) disponibles en el modelo.
- **Funcionalidad:** Permite segmentar el análisis por empresa, afectando mapas, tablas y métricas para ver la distribución geográfica por entidad empresarial.

---

## Visual: Selector de artículo
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Catálogo de artículos/productos para filtrar la facturación por referencia de producto.
- **Funcionalidad:** Facilita el análisis de la cobertura geográfica y volumen de ventas por artículo, ayudando a identificar mercados fuertes para productos concretos.

---

## Visual: Mapa/Gráfico por provincia de planta y facturación
- **Tipo:** *mapa o gráfico geográfico con métrica*
- **Qué muestra:** Facturación total agregada por provincia de planta.
- **Funcionalidad:** Complementa el mapa de plantas mostrando la distribución de ventas desde cada provincia de planta; útil para análisis logísticos y de proximidad entre planta y cliente.

### Cálculo o lógica de la medida
- **Qué expresa:** Facturación total asociada a la provincia de la planta.
- **Lógica:** Suma de importes facturados vinculados a la provincia de la planta, respetando filtros de cliente, periodo y producto.

---

## Visual: Selector de planta
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de plantas (centros productivos) disponibles para filtrar el informe.
- **Funcionalidad:** Permite seleccionar una o varias plantas para centrar el mapa y las métricas en las ubicaciones elegidas.

---

## Visual: Selector de representante
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de representantes comerciales.
- **Funcionalidad:** Filtra el conjunto de datos por representante para analizar la cobertura geográfica y la facturación atribuible a cada responsable comercial.

---

## Visual: Selector de país
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de países (tanto de clientes como de plantas) para filtrar la visualización geográfica.
- **Funcionalidad:** Permite limitar el mapa y las tablas a uno o varios países, facilitando análisis por mercado nacional o internacional.

---

## Visual: Indicador Year-to-date (YTD)
- **Tipo:** *KPI / indicador*
- **Qué muestra:** Valor acumulado de facturación desde el inicio del año hasta la fecha (Year-To-Date).
- **Funcionalidad:** Mide el rendimiento acumulado en el periodo anual vigente; se actualiza según los filtros de año, mes, cliente, planta y demás selectores de la página.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado de facturación desde el inicio del año hasta la fecha seleccionada.
- **Lógica:** Suma acumulada de importes facturados dentro del rango desde el 1 de enero del año filtrado hasta la fecha final del filtro temporal aplicado; respeta los demás filtros de la página (cliente, planta, artículo, etc.).

---