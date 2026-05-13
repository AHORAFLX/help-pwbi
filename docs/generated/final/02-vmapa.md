## Página: V.MAPA

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles en el calendario del modelo para filtrar el resto de visualizaciones.
- **Funcionalidad:** Permite acotar el análisis temporal al año seleccionado; afecta mapas y gráficos que muestran métricas de facturación por periodo anual.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes disponibles para filtrar el informe.
- **Funcionalidad:** Filtra todas las visualizaciones del mapa y tablas asociadas para mostrar solo los datos del cliente o clientes seleccionados. Útil para análisis por cuenta.

---

## Visual: Mapa de plantas con volumen facturado
- **Tipo:** gráfico (mapa con burbujas / puntos geográficos)
- **Qué muestra:** Ubicación de las plantas con agregación del *importe total facturado* por planta; incluye información de provincia y país de cada planta.
- **Funcionalidad:** Visualiza la distribución geográfica de la actividad por planta. El tamaño o color de los marcadores indica el volumen de facturación, permitiendo identificar las plantas con mayor y menor facturación.

### Cálculo o lógica de la medida
- **Qué expresa:** *Importe total facturado por planta* dentro del contexto de filtros aplicados (año, cliente, mes, etc.).
- **Lógica:** 
  1. Se agrupa la facturación por identificador de planta.
  2. Se aplica el contexto de filtro (años, clientes, país/provincia, etc.).
  3. Se suma el importe de las facturas asociadas a cada planta para determinar el valor mostrado por cada marcador en el mapa.

---

## Visual: Mapa por provincia de cliente (choropleth / burbujas)
- **Tipo:** gráfico (mapa por provincia)
- **Qué muestra:** Importe total facturado desglosado por provincia del cliente.
- **Funcionalidad:** Permite comparar la intensidad de facturación entre provincias de clientes; se utiliza para detectar zonas con mayor demanda o concentración de ventas.

### Cálculo o lógica de la medida
- **Qué expresa:** *Importe total facturado por provincia de cliente* según filtros aplicados.
- **Lógica:** 
  1. Se agrupa la facturación por provincia del cliente.
  2. Se calcula la suma de importes por provincia dentro del contexto de filtro.
  3. Se representa en el mapa mediante color o tamaño para facilitar comparaciones geográficas.

---

## Visual: Selector de mes (nombre de mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de los meses (enero, febrero, ...) para filtrar por periodo mensual.
- **Funcionalidad:** Permite filtrar las visualizaciones por mes concreto o rangos de meses para análisis estacional o comparativo por mes dentro del año seleccionado.

---

## Visual: Selector de provincia (maestra)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de provincias del país según la tabla de provincias del modelo.
- **Funcionalidad:** Filtra mapas y tablas para centrar el análisis en una o varias provincias concretas.

---

## Visual: Tabla o mapa de clientes por país con facturación
- **Tipo:** gráfico / tabla (lista de clientes por país)
- **Qué muestra:** Distribución de clientes por país y la facturación asociada a cada cliente o país.
- **Funcionalidad:** Facilita el análisis multinacional: comparar facturación por país, inspeccionar clientes clave en cada territorio y filtrar el resto del informe según país o cliente.

### Cálculo o lógica de la medida
- **Qué expresa:** *Importe total facturado por cliente y por país* en el contexto de filtros.
- **Lógica:** 
  1. Se agrupa la facturación por cliente y por país del cliente.
  2. Se aplica el contexto de filtro (año, mes, planta, etc.).
  3. Se suma el importe de las ventas para obtener el total presentado por fila o por marcador en el mapa.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas del modelo; permite seleccionar la entidad empresarial para el análisis.
- **Funcionalidad:** Filtra el informe por empresa, útil cuando el modelo contiene datos de varias sociedades o líneas de negocio.

---

## Visual: Selector de artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos/productos del catálogo.
- **Funcionalidad:** Permite segmentar la facturación y la distribución geográfica por producto, identificando qué artículos tienen mayor peso por región o cliente.

---

## Visual: Facturación por provincia de planta (gráfico)
- **Tipo:** gráfico (mapa o gráfico de barras por provincia de planta)
- **Qué muestra:** Importe total facturado desglosado por provincia donde se ubican las plantas.
- **Funcionalidad:** Identifica qué provincias sede de planta generan más facturación; útil para logística, capacidad productiva y planificación regional.

### Cálculo o lógica de la medida
- **Qué expresa:** *Importe total facturado por provincia de planta* con el resto de filtros aplicados.
- **Lógica:** 
  1. Agrupación por provincia de planta.
  2. Suma de importes de facturación para cada provincia dentro del contexto de filtro.
  3. Representación por barra o por color en mapa.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de plantas productivas o centros logísticos.
- **Funcionalidad:** Filtra el informe para centrar el análisis en una o varias plantas concretas; impacta en mapas, tablas y métricas de facturación.

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales.
- **Funcionalidad:** Permite analizar la facturación por responsable comercial, asignando territorio o cartera a los representantes seleccionados.

---

## Visual: Selector de país (maestro)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de países presentes en el modelo.
- **Funcionalidad:** Filtra visualizaciones geográficas y tablas para realizar análisis por país de origen del cliente o ubicación de la planta, según el contexto.

---

## Visual: Indicador Año a Fecha (YTD)
- **Tipo:** selector / indicador (toggle YTD)
- **Qué muestra:** Estado o filtro de *Año a fecha* que condiciona los cálculos temporales del informe.
- **Funcionalidad:** Cuando está activado, ajusta las medidas de facturación para mostrar acumulados desde el inicio del año hasta la fecha seleccionada; cuando está desactivado, las medidas muestran periodos completos o totales según el resto de filtros.

### Cálculo o lógica de la medida
- **Qué expresa:** *Facturación acumulada año a fecha* o la activación del modo YTD para las medidas temporales.
- **Lógica:** 
  1. Determinar la fecha final del contexto (por ejemplo, la fecha seleccionada o la última fecha disponible).
  2. Filtrar los registros desde el 1 de enero del año en curso hasta esa fecha final.
  3. Sumar los importes de facturación dentro de ese intervalo para obtener el acumulado YTD.

---