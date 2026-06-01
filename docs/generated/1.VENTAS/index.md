# Resumen Ejecutivo - Ventas

Informe Power BI orientado a monitorizar ventas, clientes, artículos, pedidos, representantes y rentabilidad con vistas operativas, comerciales y de dirección.

---

## 1) Resumen ejecutivo

- **Objetivo:** Proveer visibilidad unificada de facturación, crecimiento, clientes activos, pedidos y rentabilidad para toma de decisiones comerciales y operativas.

- **Principales KPIs/ámbitos:** Facturación año actual vs anterior, Crecimiento de facturación, Clientes nuevos y activos, Rentabilidad por cliente/artículo/planta, Pedidos y retrasos, Número de artículos y familias, Preparación media de pedidos.

- **Audiencia:** Dirección comercial, gerencia de operaciones, responsables de ventas, analistas de BI y representantes comerciales.

---

## 2) Alcance y fuentes de datos

- **Alcance funcional:** Análisis transversal de ventas y rentabilidad por cliente, artículo, representante, planta y geografía; seguimiento de pedidos y operativa de preparación; generación de informes dinámicos.

- **Fuentes de datos:** Sistema de ventas/facturación, catálogo de clientes, catálogo de artículos (familias y marcas), maestros de plantas/almacenes/provincias/países, calendario fiscal, datos de representantes, datos de compras/tiempos de preparación.

- **Periodicidad/calidad:** Datos actualizados a nivel mensual con métricas YTD disponibles; algunas visualizaciones combinan datos históricos y de periodo actual para comparativas año a año y acumulados.

---

## 3) Estructura por páginas

- **VENTAS:** Panel principal con KPIs de facturación (año actual y anterior), crecimiento, clientes activos, número de facturas, evolución mensual y desgloses por cliente, representante y planta.

- **V.MAPA:** Mapas y distribución geográfica de facturación y clientes por provincia/país y planta; permite localizar concentración de ventas y plantas emisoras.

- **V.CLIENTES:** Ficha y análisis por cliente: facturación por periodos, clasificación ABC, evolución de compras, fecha de última compra y ranking de clientes por aportación.

- **V.ARTICULOS:** Análisis por artículo y familias: importe facturado, cantidad vendida, número de artículos en catálogo y jerarquía de familias (N1/N2).

- **V.ARTICULOS ANÁLISIS:** Comparativa entre dos filtros de artículos/familias y segmentación de clientes según patrones de compra entre grupos de artículos.

- **V.PEDIDOS:** Seguimiento de pedidos, detalle de líneas de pedido, número de pedidos retrasados, preparación media y estados de pedido.

- **V.REPRESENTANTES:** Rendimiento por representante: facturación, número de pedidos, clientes asignados, evolución mensual y métricas medias por representante.

- **V.RENTABILIDAD:** Evaluación de rentabilidad a nivel de pedido, línea, cliente y artículo; margen y coste momento para análisis de margen operativo.

- **V.RENTABILIDAD GRÁFICOS:** Visualizaciones gráficas de rentabilidad por familia, artículo y representante con series temporales mensuales y comparativas.

- **V.GENERADOR INFORMES:** Herramienta dinámica para construir listados/descargas con filas y columnas configurables combinando clientes, artículos, plantas, periodos y métricas.

---

## 4) Cómo usar el informe

### Filtros principales y su uso

- **Año/Nombre de mes:** Seleccionar periodo para comparar año actual, año anterior o acumulado YTD.

- **Cliente:** Filtrar para ver detalle de facturación, pedidos y rentabilidad de un cliente concreto.

- **Planta/Almacén:** Restringir análisis a la planta emisora para revisar ventas y costes por origen.

- **Representante:** Examinar rendimiento y cartera por representante.

- **Familia/Artículo:** Comparar familias o artículos concretos para análisis de catálogo y rotación.

- **Tipo de factura/Estado de pedido:** Aislar facturación efectiva o estados operativos específicos.

- **Provincia/País/Empresa:** Filtrar por ámbito geográfico o por empresa/entidad para informes segmentados.

### Navegación e interacciones

- **Cruzado de selecciones:** Seleccionar un elemento en una visual aplica filtros automáticamente al resto de objetos de la página.

- **Drill por periodo:** Usar jerarquía Año -> Trimestre -> Mes para alternar entre vistas agregadas y detalle mensual.

- **Mapas interactivos:** Seleccionar áreas geográficas en la vista de mapa para filtrar clientes y ventas por región.

- **Tablas detalladas:** Acceder a detalle de pedidos/lineas desde tablas para inspeccionar imputaciones de coste y rentabilidad.

### Lectura de KPIs y recomendaciones

- **Facturación año actual vs anterior:** Comparar valor absoluto y crecimiento para detectar tendencias comerciales; priorizar acciones si caída sostenida en meses clave.

- **Clientes activos y nuevos:** Monitorizar base activa y adquisición; investigar clientes con caída de compra o con alto potencial no explotado.

- **Rentabilidad y margen:** Revisar rentabilidad por artículo y cliente para identificar productos o cuentas no rentables y ajustar precios o condiciones.

- **Pedidos retrasados y preparación media:** Supervisar operativa logística; reducir días de preparación y retrasos para mejorar servicio y facturación futura.

- **Clasificación ABC y nº artículos:** Concentrar acción comercial en familias/artículos de alto aporte y evaluar catálogo por rotación y cobertura.

---

## 5) Glosario breve

- **Facturación:** Importe total facturado en el periodo seleccionado.

- **Crecimiento de facturación:** Variación porcentual de la facturación respecto al periodo comparado.

- **Clientes activos:** Número de clientes con actividad de compra en el periodo.

- **Clientes nuevos:** Clientes que realizan su primera compra en el periodo seleccionado.

- **Rentabilidad:** Beneficio neto asociado a ventas descontando costes considerados en el modelo (margen operativo).

- **Margen momento:** Margen calculado con los costes y precios vigentes en el periodo analizado.

- **Pedidos retrasados:** Pedidos cuya fecha de entrega o preparación supera el plazo objetivo.

- **YTD (Año hasta la fecha):** Acumulado desde inicio de año hasta la fecha seleccionada.

- **Clasificación ABC:** Segmentación de clientes o artículos por aportación acumulada al importe facturado.

- **Familia/Artículo:** Jerarquía de producto que permite agrupar artículos a niveles (familia nivel 1, nivel 2, etc.).