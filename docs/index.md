# Título general del informe

Informe operativo y analítico de ventas, clientes, artículos, pedidos, representantes y rentabilidad con soporte geográfico y generador de informes dinámico.

---

## 1) Resumen ejecutivo

- **Objetivo:** Monitorizar rendimiento comercial y rentabilidad a nivel cliente, artículo, representante y planta para toma de decisiones operativas y estratégicas.

- **Principales KPIs/ámbitos:** Facturación actual y anterior, Crecimiento de facturación, Clientes activos y nuevos, Nº de facturas y pedidos, Rentabilidad y margen, Pedidos retrasados y tiempos de preparación.

- **Audiencia:** Dirección comercial, controllers/analistas de negocio, equipos de ventas y operaciones.

---

## 2) Alcance y fuentes de datos

- **Alcance funcional:** Cubierta completa del ciclo comercial: líneas de pedido y factura, histórico y comparativos anuales, análisis por cliente/artículo/representante/planta y análisis geográfico.

- **Fuentes de datos:** Datos maestros y transaccionales de ventas, clientes, artículos, plantas/almacenes, representantes, calendario y tablas de costes/rentabilidad (origen ERP/CRM y sistemas logísticos).

- **Periodicidad/calidad:** Actualización diaria con granularidad a nivel de línea de pedido/factura y dimensiones temporales (año, mes, YTD); controles de integridad sobre facturación y costes.

---

## 3) Estructura por páginas

- **Página VENTAS:** Panel principal con KPIs de facturación (actual vs anterior), crecimiento, número de facturas, pedidos totales y segmentación por mes, cliente, representante y planta.

- **Página V.MAPA:** Mapa y tablas geográficas para analizar facturación y distribución de clientes por país, provincia y planta; permite identificar concentración territorial y rutas de ventas.

- **Página V.CLIENTES:** Análisis por cliente: facturación, evolución interanual, clasificación ABC acumulada, antigüedad de compra y segmentación por planta/representante.

- **Página V.ARTICULOS:** Visión por artículo y familias (N1/N2), cantidades vendidas, artículos activos en catálogo y participación por familia.

- **Página V.ARTICULOS ANÁLISIS:** Comparativa entre familias/artículos (filtros A vs B), flags de comportamiento de compra entre segmentos de clientes y análisis cruzado cliente-artículo.

- **Página V.PEDIDOS:** Seguimiento de pedidos, número de pedidos retrasados, detalle de líneas de pedido, tiempos de preparación y métricas operativas por planta/provincia.

- **Página V.REPRESENTANTES:** Rendimiento por representante: facturación, número medio de clientes/pedidos, evolución mensual y KPIs de crecimiento por representante.

- **Página V.RENTABILIDAD:** Análisis de coste y rentabilidad a nivel de línea, pedido, cliente, artículo y planta; márgenes por periodo y listas detalladas para auditoría de costes.

- **Página V.RENTABILIDAD GRÁFICOS:** Visualizaciones gráficas de rentabilidad por cliente, artículo, familia y representante para detección rápida de desviaciones de margen.

- **Página V.GENERADOR INFORMES:** Herramienta dinámica para generar tablas y matrices personalizadas por cliente, artículo, planta, representante y periodo (filas y columnas dinámicas).

---

## 4) Cómo usar el informe

### Filtros principales y su uso

- **Año / Mes / YTD:** Seleccionar periodo de análisis para comparar año actual vs anterior y visualizar acumulados YTD.

- **Cliente / Empresa / Provincia / País:** Filtrar alcance geográfico o por cuenta para analizar concentraciones y comportamiento por mercado.

- **Planta / Almacén:** Restringir datos a centros de distribución para medir rendimiento y operativa local.

- **Artículo / Familia (N1–N5):** Filtrar por jerarquía de producto para análisis por catálogo o por familias específicas.

- **Representante:** Evaluar rendimiento individual y compararlo con promedios de equipo.

- **Tipo de documento (factura/pedido/tipo registro):** Alternar entre vistas de facturación, pedidos o registros internos según necesidad.

### Navegación e interacciones

- **Clic en elementos:** Seleccionar una barra/segmento en cualquier gráfico para filtrar el resto de visualizaciones en la página.

- **Slicers sincronizados:** Los filtros principales (fecha, cliente, planta, artículo) afectan a todas las páginas principales para análisis consistente.

- **Drill-down por jerarquía:** Usar jerarquías temporales y de artículo para bajar de año → mes → día y de familia → artículo.

- **Generador de informes dinámico:** Configurar filas y columnas dinámicas para exportar tablas personalizadas al equipo o para análisis ad-hoc.

### Lectura de KPIs y recomendaciones

- **Facturación actual vs anterior:** Interpretar la variación como indicador de crecimiento; priorizar clientes y familias con caída sostenida.

- **Crecimiento y clientes activos:** Identificar si el crecimiento viene de clientes existentes o de nuevos clientes para dirigir acciones comerciales.

- **Rentabilidad por cliente/artículo:** Detectar productos con alta facturación y bajo margen para revisar precios o costes logísticos.

- **Pedidos retrasados y tiempos de preparación:** Priorizar resolución de causas en plantas con mayor retraso para mejorar servicio y reducir impactos comerciales.

- **Uso del mapa:** Localizar zonas con baja penetración pese a volumen regional alto para planificar acciones comerciales o logísticas.

---

## 5) Glosario breve

- Facturación: Importe total facturado a clientes en el periodo seleccionado.

- Clientes activos: Clientes con al menos una transacción en el periodo analizado.

- Rentabilidad: Beneficio neto calculado por línea/pedido/artículo tras imputar costes y descuentos.

- Margen: Rentabilidad expresada como porcentaje sobre el importe vendido.

- Pedidos retrasados: Pedidos con entrega posterior a la fecha objetivo o con incidencias registradas.

- YTD (Year To Date): Acumulado desde el inicio del año hasta la fecha seleccionada.