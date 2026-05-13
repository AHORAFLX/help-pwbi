## Visual: Segmentación de clientes por comportamiento de compra (A / B)
- **Tipo:** selector (slicer) combinado con indicador de segmento
- **Qué muestra:** Lista de clientes con su asignación a los segmentos *compran A y no B*, *compran B y no A* y *compran A y B*. Permite identificar qué clientes pertenecen a cada categoría de comportamiento de compra.
- **Funcionalidad:** Filtrar el resto del informe por clientes concretos o por cada segmento para analizar ventas, cantidades y mix de artículos según comportamiento de compra. Es útil para estudios de penetración de producto A frente a B y para campañas dirigidas por segmento.

## Visual: Distribución por tipo de factura
- **Tipo:** gráfico
- **Qué muestra:** Proporción o desglose de las ventas según el tipo de factura (por ejemplo: factura normal, rectificativa, proforma, etc.).
- **Funcionalidad:** Analizar cómo se reparten las ventas entre los distintos tipos de documento y detectar efectos en importe o cantidad por tipo de factura. Se usa para filtrar o segmentar análisis contables y comerciales.

## Visual: Selector de familias (grupo A)
- **Tipo:** selector (slicer)
- **Qué muestra:** Jerarquía de familias de artículo (Nivel 1, Nivel 2, Nivel 3, Nivel 4, Nivel 5) para la *selección A*.
- **Funcionalidad:** Definir un conjunto de familias de artículos A que se compararán con el conjunto B. Permite seleccionar desde niveles altos (Nivel 1) hasta niveles más detallados para análisis comparativos entre dos conjuntos.

## Visual: Selector de artículo (grupo A)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos para la *selección A*.
- **Funcionalidad:** Filtrar el análisis al conjunto de artículos A concreto; sirve para comparar rendimiento de artículos individuales o para construir el grupo A en análisis comparativos.

## Visual: Selector de clientes
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar el informe.
- **Funcionalidad:** Restringir el análisis a uno o varios clientes concretos. Combinado con la segmentación por comportamiento permite estudiar clientes específicos dentro de cada segmento A/B.

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario para limitar el período analizado.
- **Funcionalidad:** Cambiar el contexto temporal del resto de visualizaciones (filtrar por año fiscal o calendario) para comparar periodos anuales o para centrarse en un año concreto.

## Visual: Selector de representantes
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales.
- **Funcionalidad:** Filtrar el informe por representante para analizar cartera, mix y rendimiento por fuerza de ventas.

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o unidades legales del grupo.
- **Funcionalidad:** Restringir datos a una o varias empresas para análisis por entidad legal o por línea de negocio.

## Visual: Selector de familias (grupo B)
- **Tipo:** selector (slicer)
- **Qué muestra:** Jerarquía de familias de artículo para la *selección B* (Nivel 1 a Nivel 5).
- **Funcionalidad:** Definir el conjunto de familias de artículos B para comparación con el conjunto A. Ideal para análisis de canibalización o sustitución entre familias.

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Plantas de producción o centros logísticos.
- **Funcionalidad:** Filtrar ventas y cantidades por planta para analizar origen de suministro, disponibilidad o impacto logístico en ventas.

## Visual: Selector de artículo (grupo B)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos para la *selección B*.
- **Funcionalidad:** Permitir comparar a nivel artículo entre los conjuntos A y B o construir el grupo B para análisis de performance comparado.

## Visual: Selector de mes por nombre
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de mes (Enero, Febrero...) para filtrar periodos mensuales.
- **Funcionalidad:** Afinar la ventana temporal a meses concretos. Útil para análisis estacionales o para comparar meses homólogos entre años.

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Provincias geográficas de los clientes.
- **Funcionalidad:** Analizar distribución geográfica de la demanda, aplicar filtros territoriales y comparar rendimiento por provincia.

## Visual: Filtro de sólo ventas facturadas
- **Tipo:** selector (slicer) / interruptor lógico
- **Qué muestra:** Estado de facturación (por ejemplo: facturada sí/no).
- **Funcionalidad:** Incluir o excluir documentos no facturados (albaranes, pedidos) del análisis. Permite trabajar sólo con importe efectivo contabilizado por facturación.

## Visual: Facturación por familia de artículo (importe y cantidad)
- **Tipo:** gráfico
- **Qué muestra:** Importe total facturado y cantidad total vendida desagregados por familia de artículo (nivel 1).
- **Funcionalidad:** Visualizar qué familias aportan más facturación y volumen. Permite detectar familias con alto importe unitario o con volumen elevado y comparar mix entre conjuntos A y B.
### Cálculo o lógica de la medida
- **Qué expresa:** *Facturación total* expresa la suma de importe neto facturado; *Cantidad total* expresa la suma de unidades vendidas.
- **Lógica:** 
  1. Sumar importe neto de las líneas de venta.
  2. Sumar unidades por línea para cantidad.
  3. Aplicar filtros contextuales: rango temporal (año/mes/YTD), selección de clientes, artículos/familias A o B, representante, empresa, planta y sólo facturadas si está activo el filtro.
  4. Mostrar los resultados agregados por familia de artículo.

## Visual: Indicador Year-to-Date (YTD)
- **Tipo:** selector (slicer) / indicador temporal
- **Qué muestra:** Modo Year-to-Date activado o rango acumulado hasta la fecha dentro del año.
- **Funcionalidad:** Cambiar el cálculo de las medidas para que sean acumulados desde inicio de año hasta la fecha seleccionada. Se usa para comparar rendimiento acumulado interanual o para ver evolución parcial del ejercicio.