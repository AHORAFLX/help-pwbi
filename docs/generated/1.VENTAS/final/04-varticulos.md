## Página: V.ARTICULOS

## Visual: Comparativa de ventas por artículo
- **Tipo:** gráfico (ranking / barras)
- **Qué muestra:** Volumen de ventas por artículo en valor y unidades, permitiendo comparar el comportamiento entre artículos.
- **Funcionalidad:** Identificar los artículos con mayor y menor contribución a la facturación y al número de unidades; sirve para priorizar análisis de gama, márgenes o rotación. Posible interacción con seleccionadores para filtrar por periodo, provincia, planta, representante o cliente.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de provincias disponibles en los datos.
- **Funcionalidad:** Filtrar todo el informe por provincia seleccionada, permitiendo segmentar las métricas de ventas y catálogo por ámbito geográfico.

---

## Visual: Ventas por subfamilia (Nivel 2)
- **Tipo:** gráfico (barra / tabla agregada)
- **Qué muestra:** Facturación total y unidades vendidas desglosadas por *subfamilia* de artículo (familia nivel 2).
- **Funcionalidad:** Comparar rendimiento comercial entre subfamilias; detectar subfamilias con mayor facturación o con mayor número de unidades vendidas. Permite drilling up/down hacia familias superiores o filtrar otros visuales al seleccionar una subfamilia.

---

## Visual: Número de artículos en catálogo
- **Tipo:** KPI
- **Qué muestra:** Cuenta de artículos presentes en el catálogo (artículos activos o registrados).
- **Funcionalidad:** Indicador de tamaño del catálogo; útil para medir cobertura de producto y comparar evolución temporal o por segmento (provincia, planta, empresa).

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de plantas (centros) disponibles en los datos.
- **Funcionalidad:** Filtrar el informe por planta para analizar ventas y catálogo por centro productivo o logístico.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario de datos.
- **Funcionalidad:** Cambiar el contexto temporal del informe; seleccionar un año para ver facturación, unidades y desgloses correspondientes.

---

## Visual: Filtro por tipo de documento
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de documento comercial (por ejemplo factura, abono, nota de entrega).
- **Funcionalidad:** Incluir o excluir tipos de documento para analizar solo facturas, todas las transacciones o situaciones específicas (devoluciones, abonos).

---

## Visual: Top artículos por ventas
- **Tipo:** tabla / gráfico de barras
- **Qué muestra:** Listado de artículos con su facturación total y unidades vendidas, ordenado por su contribución a la venta.
- **Funcionalidad:** Identificar los artículos más vendidos por valor o unidades; permite seleccionar un artículo para filtrar el resto del informe y profundizar en su comportamiento.

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales.
- **Funcionalidad:** Filtrar análisis por representante para evaluar cartera, rendimientos y cobertura comercial.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer)
- **Qué muestra:** Meses del año según el calendario.
- **Funcionalidad:** Filtrar visualizaciones por mes concreto o por rango de meses para análisis estacional y comparaciones mensuales.

---

## Visual: Jerarquía de familias y artículos
- **Tipo:** matriz / gráfico jerárquico
- **Qué muestra:** Desglose jerárquico desde *familia nivel 1* a *familia nivel 2* y artículo, incluyendo clientes asociados y métricas de facturación y unidades.
- **Funcionalidad:** Navegar por la estructura de producto para analizar aportación por niveles de familia; permite identificar qué familias y subfamilias empujan la facturación y cómo se distribuye por clientes.

---

## Visual: Facturación — año actual
- **Tipo:** KPI
- **Qué muestra:** Total de facturación acumulada del año en curso.
- **Funcionalidad:** Medir el rendimiento comercial en el periodo corriente; sirve como referencia frente al año anterior y para cálculos de variación o cumplimiento de objetivos.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes facturados correspondientes al año en curso.
- **Lógica:** 
  1. Filtrar las transacciones por el año actual según el calendario.
  2. Agregar el importe de las transacciones consideradas facturadas.
  3. Mostrar el resultado como KPI acumulado.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas o sociedades del grupo.
- **Funcionalidad:** Filtrar datos por empresa para análisis por entidad legal o por línea de negocio.

---

## Visual: Selector YTD (Año a fecha)
- **Tipo:** selector / conmutador (slicer)
- **Qué muestra:** Opción para limitar los cálculos a *Año a Fecha* o al periodo completo seleccionado.
- **Funcionalidad:** Activar o desactivar la lógica de acumulado hasta la fecha vigente para comparar valores YTD frente a totales de periodos completos.

### Cálculo o lógica de la medida (modo YTD)
- **Qué expresa:** Agregación acumulada desde inicio de año hasta la fecha final seleccionada.
- **Lógica:** 
  1. Determinar la fecha final del contexto de filtro.
  2. Acumular las ventas desde 1 de enero del año hasta esa fecha.
  3. Aplicar filtros adicionales (cliente, provincia, familia) si proceden.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes registrados en el sistema.
- **Funcionalidad:** Filtrar el informe por cliente para analizar ventas, artículos comprados y comportamiento por cliente.

---

## Visual: Número de subfamilias vendidas (Nivel 2)
- **Tipo:** KPI
- **Qué muestra:** Conteo de familias de nivel 2 con ventas en el contexto seleccionado.
- **Funcionalidad:** Indica la amplitud comercial por subfamilias efectivamente vendidas en el periodo; útil para medir diversificación de ventas.

---

## Visual: Número de familias vendidas (Nivel 1)
- **Tipo:** KPI
- **Qué muestra:** Conteo de familias de nivel 1 con ventas en el contexto seleccionado.
- **Funcionalidad:** Medir la cobertura por familias principales en el periodo analizado; sirve para comparaciones de amplitud de catálogo activo.

---

## Visual: Facturación — año anterior
- **Tipo:** KPI
- **Qué muestra:** Total de facturación del año anterior al seleccionado o al año natural anterior.
- **Funcionalidad:** Base de comparación para calcular variaciones año contra año y entender tendencias.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes facturados correspondientes al año inmediatamente anterior.
- **Lógica:** 
  1. Determinar el año anterior al contexto temporal activo.
  2. Agregar la facturación de ese año aplicando los mismos filtros que en el año actual.
  3. Presentar como KPI para cálculo de variación.

---

## Visual: Ventas por familia (Nivel 1)
- **Tipo:** gráfico (barra / dona / treemap)
- **Qué muestra:** Facturación y unidades vendidas desglosadas por familia de nivel 1.
- **Funcionalidad:** Comparar aportación económica de cada familia principal; identificar familias estratégicas y evaluar la necesidad de acciones comerciales o de producto por familia.

---

## Visual: Filtro de ventas facturadas
- **Tipo:** selector (slicer) / indicador booleano
- **Qué muestra:** Estado de facturación de las transacciones (facturada / no facturada).
- **Funcionalidad:** Incluir únicamente las ventas realmente facturadas o, alternativamente, analizar también pedidos no facturados; permite limpiar la comparativa de ingresos reales frente a movimientos administrativos.

---