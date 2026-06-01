## Página: V.MAPA

### Descripción general
La página "V.MAPA" muestra la distribución geográfica de la facturación y permite filtrar el análisis por dimensiones clave (año, mes, cliente, planta, país, provincia, artículo, representante y empresa). El objetivo es identificar dónde se concentra la facturación, comparar provincias/países y navegar hasta el detalle por planta o cliente.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles en el calendario para filtrar los datos de la página.
- **Funcionalidad:** Permite acotar el análisis a un año concreto; al seleccionar un año, todas las visualizaciones de la página muestran información correspondiente a ese periodo.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de clientes para filtrar la información por cliente concreto.
- **Funcionalidad:** Al elegir uno o varios clientes, se actualizan mapa, valores de facturación y tablas para centrarse en la actividad de esos clientes.

---

## Visual: Mapa de plantas con facturación
- **Tipo:** gráfico (mapa)
- **Qué muestra:** Localización de las plantas; cada planta se representa en el mapa y el tamaño o color de los marcadores refleja el importe facturado asociado.
- **Funcionalidad:** Visualiza la distribución geográfica de la facturación por planta. Permite:
  - Identificar las plantas con mayor volumen de ventas.
  - Seleccionar una planta para filtrar el resto de visualizaciones.
  - Filtrar por país o provincia de planta para concentrar el análisis.

---

## Visual: Mapa por provincia de cliente con importe facturado
- **Tipo:** gráfico (mapa/choropleth)
- **Qué muestra:** Importe total facturado agregado por provincia del cliente.
- **Funcionalidad:** Muestra el peso de cada provincia en la facturación total. Permite comparar provincias y seleccionar una provincia para filtrar las plantas, clientes y otros detalles en la página.

---

## Visual: Selector de mes (Nombre del mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de los meses para filtrar la vista por mes dentro del año seleccionado.
- **Funcionalidad:** Facilita el análisis mensual; al seleccionar uno o varios meses, las visualizaciones muestran la facturación correspondiente a esos meses.

---

## Visual: Selector de provincia (maestra)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de provincias disponibles para filtrar la información geográfica.
- **Funcionalidad:** Permite filtrar por provincia a nivel general, afectando mapa, tablas y valores de facturación.

---

## Visual: Tabla/Detalle de clientes por país y provincia
- **Tipo:** gráfico (tabla/matriz)
- **Qué muestra:** Relación de clientes con su país y provincia, junto al importe facturado por cliente.
- **Funcionalidad:** Proporciona detalle operativo para identificar clientes clave en cada territorio. Sirve como herramienta de navegación para seleccionar un cliente y filtrar el resto de la página.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas para filtrar los datos por entidad empresarial.
- **Funcionalidad:** Permite analizar la facturación por empresa y comparar comportamiento entre entidades.

---

## Visual: Selector de artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Catálogo de artículos para filtrar la facturación por producto.
- **Funcionalidad:** Permite identificar la participación de cada artículo en la facturación geográfica y segmentar el mapa y las tablas por producto.

---

## Visual: Mapa/Gráfico de facturación por provincia de planta
- **Tipo:** gráfico (mapa/choropleth)
- **Qué muestra:** Importe total facturado agregado por provincia donde están ubicadas las plantas.
- **Funcionalidad:** Muestra la concentración de facturación en provincias con plantas. Permite comparar provincias de planta y seleccionar territorios para analizar plantas o clientes concretos.

---

## Visual: Selector de planta (lista)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de plantas operativas.
- **Funcionalidad:** Permite filtrar el análisis a una o varias plantas, actualizando mapa, tablas y métricas relacionadas con la facturación.

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de representantes comerciales.
- **Funcionalidad:** Permite filtrar la facturación por representante, facilitando el análisis de desempeño comercial por territorio y cliente.

---

## Visual: Selector de país
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de países relacionados con clientes y/o plantas.
- **Funcionalidad:** Filtra la página por país para centrar el mapa y los detalles de facturación en ese país concreto.

---

## Visual: KPI — Acumulado año hasta la fecha (YTD)
- **Tipo:** KPI
- **Qué muestra:** Valor acumulado de la facturación desde el inicio del año hasta la fecha seleccionada.
- **Funcionalidad:** Proporciona un indicador rápido del rendimiento acumulado en el año. Al cambiar año o filtros (mes, cliente, planta, etc.) se recalcula automáticamente para reflejar el contexto seleccionado.

---