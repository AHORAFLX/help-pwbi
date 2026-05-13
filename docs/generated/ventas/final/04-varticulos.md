### Descripción general
La página V.ARTICULOS proporciona un panel centrado en el análisis de artículos (productos) y su contribución a la facturación y unidades vendidas. Incluye filtros por dimensiones clave (cliente, provincia, representante, planta, empresa, año/mes, tipo y estado de factura) y visualizaciones que permiten explorar la facturación por familia y artículo, así como indicadores de cobertura del catálogo y recuentos de familias.

---

## Visual: Comparativa de ventas por artículo
- **Tipo:** gráfico (comparativo por artículo)
- **Qué muestra:** Comparación de ventas entre artículos, considerando importe facturado y unidades vendidas.
- **Funcionalidad:** Permite identificar artículos con mayor o menor rendimiento en importe y en unidades. Es útil para análisis de cartera, promociones o para detectar rotación de producto.

### Cálculo o lógica de la medida
- **Qué expresa:** Valor monetario total de las ventas y volumen (unidades) vendidas por cada artículo.
- **Lógica:** Suma del importe facturado por artículo y suma de unidades vendidas, aplicando los filtros de la página (cliente, periodo, provincia, etc.).

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de provincias disponibles en los datos.
- **Funcionalidad:** Filtra el resto de visualizaciones de la página por provincia, permitiendo analizar ventas y comportamiento de artículos por área geográfica.

---

## Visual: Facturación por subfamilia (Nivel 2)
- **Tipo:** gráfico (barra/treemap por subfamilia)
- **Qué muestra:** Importe total facturado y cantidad total vendida desglosado por subfamilia de producto (Familia Nivel 2).
- **Funcionalidad:** Facilita la identificación de subfamilias con mayor contribución a la facturación y a las unidades. Permite priorizar gestión de surtido por subfamilia.

### Cálculo o lógica de la medida
- **Qué expresa:** Contribución económica y volumétrica de cada subfamilia al total de ventas.
- **Lógica:** Agregación por subfamilia de:
  1. Importe facturado (suma).
  2. Cantidad total vendida (suma).
  Se aplican los filtros activos en la página.

---

## Visual: Nº de artículos en catálogo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número de artículos disponibles en el catálogo.
- **Funcionalidad:** Indicador de cobertura de catálogo; útil para medir amplitud de oferta y compararla con el número de artículos vendidos.

### Cálculo o lógica de la medida
- **Qué expresa:** Recuento de artículos distintos en el catálogo.
- **Lógica:** Conteo distinto de referencias de artículo en la tabla de artículos, sin duplicados por variaciones.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de plantas (centros de producción/distribución).
- **Funcionalidad:** Filtra ventas y métricas por planta, permitiendo análisis por origen de suministro o centro logístico.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario de ventas.
- **Funcionalidad:** Filtra el análisis a un año concreto; sirve para comparar periodos y activar cálculos año a año en otras visualizaciones.

---

## Visual: Selector de tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de factura (por ejemplo, factura normal, rectificativa, proforma, etc.).
- **Funcionalidad:** Permite aislar únicamente las ventas facturadas en su tipología deseada o excluir tipos que no se consideren en análisis contable.

---

## Visual: Ranking de artículos por facturación y unidades
- **Tipo:** gráfico / tabla (ranking)
- **Qué muestra:** Lista de artículos ordenada por importe facturado y mostrada también la cantidad total vendida.
- **Funcionalidad:** Identifica los artículos top sellers y los que generan mayor facturación; útil para decisiones de surtido, precios y promociones.

### Cálculo o lógica de la medida
- **Qué expresa:** Posición de cada artículo según su contribución al importe facturado y cantidad vendida.
- **Lógica:** Ordenación descendente por importe facturado, mostrando además la suma de unidades vendidas por artículo.

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de representantes comerciales.
- **Funcionalidad:** Filtra la información por responsable comercial para analizar cartera y desempeño por representante.

---

## Visual: Selector de mes (nombre)
- **Tipo:** selector / eje temporal
- **Qué muestra:** Meses del año por nombre (enero, febrero, …).
- **Funcionalidad:** Permite filtrar por mes o usar el mes como eje temporal en gráficos para ver estacionalidad y evolución mensual de artículos y familias.

---

## Visual: Jerarquía de familias (Nivel 1 y Nivel 2)
- **Tipo:** gráfico / jerarquía (drilldown)
- **Qué muestra:** Estructura jerárquica de familias de producto (nivel 1 → nivel 2) con métricas de facturación y unidades.
- **Funcionalidad:** Permite navegar desde familias generales hasta subfamilias para localizar dónde se concentra la facturación y el volumen, facilitando análisis por niveles de agregación.

---

## Visual: KPI — Facturación año actual
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe facturado acumulado en el año en curso.
- **Funcionalidad:** Indicador principal para seguimiento de ventas año en curso; sirve como referencia para comparativas y objetivos.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de facturación dentro del ejercicio actual.
- **Lógica:** Suma del importe facturado filtrada por el año en curso según el calendario; puede incluir filtros de cliente, artículo y otros contextos.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o unidades legales incluidas en el modelo.
- **Funcionalidad:** Filtra los datos por unidad de negocio o empresa para análisis por entidad legal.

---

## Visual: Indicador YTD (acumulado año a la fecha)
- **Tipo:** selector / indicador (YTD)
- **Qué muestra:** Estado de la facturación acumulada desde inicio de año hasta la fecha seleccionada.
- **Funcionalidad:** Permite comparar acumulados anuales entre periodos y evaluar progreso respecto a objetivos.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma acumulada de la facturación desde el inicio del año hasta la fecha final del contexto seleccionado.
- **Lógica:** Acumulado cronológico (de cierre de periodos) del importe facturado dentro del año, respetando filtros temporales.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de clientes.
- **Funcionalidad:** Filtra toda la página por cliente para analizar el comportamiento de artículos y familias por cliente.

---

## Visual: Nº de familias nivel 2
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Recuento de subfamilias (nivel 2) presentes en las ventas o catálogo.
- **Funcionalidad:** Indicador de diversidad a nivel de subfamilias; útil para medir cobertura y segmentación de producto.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de subfamilias distintas.
- **Lógica:** Conteo distinto de la dimensión subfamilia en el contexto de datos filtrado.

---

## Visual: Nº de familias nivel 1
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Recuento de familias (nivel 1).
- **Funcionalidad:** Indicador de la amplitud del surtido a nivel de familia principal.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de familias principales distintas.
- **Lógica:** Conteo distinto de la dimensión familia nivel 1 en el contexto activo.

---

## Visual: KPI — Facturación año anterior
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe facturado en el año anterior.
- **Funcionalidad:** Referencia para comparar el desempeño actual con el ejercicio precedente y calcular variaciones.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de facturación del periodo equivalente en el año anterior.
- **Lógica:** Suma del importe facturado filtrada por el año inmediatamente anterior al seleccionado en la página, manteniendo otros filtros.

---

## Visual: Facturación por familia (Nivel 1)
- **Tipo:** gráfico (barra/pie por familia)
- **Qué muestra:** Importe total facturado y cantidad total vendida por familia nivel 1.
- **Funcionalidad:** Permite ver la distribución de facturación entre familias principales y priorizar acciones por categoría.

### Cálculo o lógica de la medida
- **Qué expresa:** Contribución monetaria y volumétrica de cada familia principal.
- **Lógica:** Agregación por familia nivel 1 de importe facturado y unidades vendidas, aplicando filtros de contexto.

---

## Visual: Selector estado facturada (sí/no)
- **Tipo:** selector (slicer)
- **Qué muestra:** Estado de la venta respecto a su facturación (facturada o no facturada).
- **Funcionalidad:** Permite incluir o excluir ventas que aún no han sido facturadas, para análisis entre facturado vs. pendiente.

---

Cada visual interactúa con los demás mediante los filtros aplicados en la página (cliente, representante, provincia, planta, empresa, año/mes, tipo y estado de factura), permitiendo un análisis multidimensional de la facturación y unidades por familias y artículos.