La página "V.MAPA" muestra la distribución geográfica y los filtros clave para analizar la facturación por país, provincia, planta y cliente. Las visualizaciones permiten seleccionar contexto temporal y dimensiones comerciales para actualizar el mapa principal y tablas de detalle.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite filtrar el informe por el año calendario.
- **Funcionalidad:** Selecciona el año que se desea analizar; condiciona las medidas temporales del resto de visualizaciones (mapas, tablas y acumulados). Al cambiar el año, se actualizan los importes y el acumulado YTD.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar el análisis.
- **Funcionalidad:** Filtra todos los visuales de la página al cliente seleccionado. Permite focalizar la vista en la facturación y ubicación de un cliente concreto.

---

## Visual: Mapa de plantas y facturación
- **Tipo:** gráfico (mapa con puntos/burbujas)
- **Qué muestra:** Ubicación de las plantas y su volumen de facturación (tamaño/color de burbujas según importe).
- **Funcionalidad:** Visualiza dónde se encuentran las plantas y permite identificar las plantas con mayor importe facturado. Seleccionar una planta en el mapa filtra las demás visualizaciones por esa planta.

### Cálculo o lógica de la medida
- **Qué expresa:** Importes facturados asociados a cada planta.
- **Lógica:**  
  - Suma de las facturas vinculadas a cada planta en el periodo/filtrado activo.  
  - La visual aplica filtros de planta, provincia y país según selección; puede contemplar una versión específica de la medida que incluye un filtro para mostrar la planta "Total" cuando procede.

---

## Visual: Mapa por provincia de cliente (importe facturado)
- **Tipo:** gráfico (mapa coroplético o por provincia)
- **Qué muestra:** Distribución del importe facturado por provincia del cliente.
- **Funcionalidad:** Permite comparar la facturación por provincias de clientes y detectar zonas con mayor/menor facturación. Al seleccionar una provincia se filtran clientes y plantas relacionados.

### Cálculo o lógica de la medida
- **Qué expresa:** Importes totales facturados desagregados por provincia de cliente.
- **Lógica:**  
  - Suma del importe facturado agrupado por provincia de cliente para el periodo seleccionado.  
  - Responde a filtros de cliente, año, mes y planta aplicados en la página.

---

## Visual: Selector de mes (nombre del mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de los meses para filtrar el análisis a un mes concreto o rango mensual.
- **Funcionalidad:** Permite analizar periodos mensuales y comparar meses dentro del año seleccionado. Afecta mapas y tablas temporales.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Provincias disponibles para filtrar la vista.
- **Funcionalidad:** Filtra mapas y tablas por provincia, tanto de clientes como de plantas, facilitando análisis regionales.

---

## Visual: Tabla de clientes por país/provincia (facturación)
- **Tipo:** gráfico (tabla / matriz)
- **Qué muestra:** Listado de clientes con su país, provincia y el importe facturado asociado.
- **Funcionalidad:** Proporciona detalle por cliente. Permite ordenar por importe y seleccionar filas para filtrar el mapa y otras visualizaciones.

### Cálculo o lógica de la medida
- **Qué expresa:** Importes facturados por cliente dentro del contexto de país/provincia.
- **Lógica:**  
  - Suma del importe facturado por cliente considerando filtros de país, provincia, planta y periodo.  
  - La tabla respeta los filtros seleccionados en la página (año, mes, planta, representante, etc.).

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas disponibles dentro del modelo para filtrar el análisis.
- **Funcionalidad:** Permite ver la facturación y la distribución geográfica filtrada por empresa.

---

## Visual: Selector de artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Artículos/productos para filtrar la facturación por referencia.
- **Funcionalidad:** Focaliza el análisis en uno o varios artículos, actualizando mapas y tablas con la facturación correspondiente.

---

## Visual: Mapa/agrupación por provincia de planta (facturación)
- **Tipo:** gráfico (mapa o gráfico por provincia)
- **Qué muestra:** Importes facturados agregados por provincia de origen de la planta.
- **Funcionalidad:** Muestra la contribución de cada provincia de planta a la facturación total; permite comparar provincias de origen y filtrar por ellas.

### Cálculo o lógica de la medida
- **Qué expresa:** Importes facturados por provincia de planta.
- **Lógica:**  
  - Suma de importes facturados vinculados a las plantas ubicadas en cada provincia.  
  - Responde a filtros de planta específica, cliente, periodo y demás selectores de la página.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Plantas disponibles para filtrar el análisis.
- **Funcionalidad:** Filtra mapas, tablas y medidas por la planta seleccionada; esencial para aislar la actividad de una planta concreta.

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Representantes comerciales para filtrar ventas por responsable.
- **Funcionalidad:** Permite analizar la facturación atribuida a cada representante y cómo se distribuye geográficamente.

---

## Visual: Selector de país
- **Tipo:** selector (slicer)
- **Qué muestra:** Países de clientes o plantas para filtrar la visualización.
- **Funcionalidad:** Filtrado por país que actualiza mapas y tablas para concentrar el análisis geográfico nacional o internacional.

---

## Visual: Acumulado año (YTD)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor acumulado de la facturación desde el inicio del año hasta la fecha seleccionada (YTD).
- **Funcionalidad:** Indica la evolución acumulada anual; se actualiza con los filtros de año, mes y resto de selectores de la página para mostrar el rendimiento parcial del año.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado de la facturación desde el primer día del año hasta la fecha activa según el contexto.
- **Lógica:**  
  - Calcula la suma acumulada del importe facturado desde el inicio del año seleccionado hasta la última fecha incluida por filtros.  
  - Respeta filtros temporales y de dimensión (cliente, planta, provincia, artículo, representante, etc.).

---