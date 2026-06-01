# Resumen Ejecutivo - Compras

Informe funcional para el seguimiento de compras, proveedores, artículos, pedidos, facturación, stocks y líneas pendientes, con un generador de informes dinámico para análisis ad hoc.

---

## 1) Resumen ejecutivo

- **Objetivo:** Controlar la actividad de compras a nivel mensual y anual, identificar proveedores clave, monitorizar pedidos pendientes y optimizar inventario.

- **Principales KPIs/ámbitos:** Facturación año actual vs anterior; Unidades compradas; Nº de proveedores activos; Pedidos pendientes y retrasados; Valoración y disponibilidad de stock; Media de compra por artículo y proveedor.

- **Audiencia:** Dirección comercial/financiera, equipo de compras, analistas de operaciones y responsables de almacén.

---

## 2) Alcance y fuentes de datos

- **Alcance funcional:** Cobertura desde la generación del pedido hasta la facturación y movimientos de stock; incluye análisis por proveedor, artículo, almacén y empresa.

- **Fuentes de datos:** Sistema ERP de compras (pedidos, líneas, facturas), catálogo de proveedores, catálogo de artículos, movimientos históricos de entradas/salidas de stock y calendario fiscal.

- **Periodicidad/calidad:** Actualización diaria de datos operativos; conciliación y controles de calidad mensuales sobre facturación y stocks.

---

## 3) Estructura por páginas

- Página COMPRAS: **Objetivo:** Visión global de la actividad de compras. **Qué muestra:** YTD y comparativa año anterior, evolución mensual, número de proveedores, desglose por artículo, familia, almacén y empleado, medias de compra y estado de pedidos. **Funcionalidad:** Filtrado por periodo, proveedor, artículo y drill hacia detalles de pedido.

- Página C.PROVEEDORES: **Objetivo:** Evaluar rendimiento de proveedores. **Qué muestra:** Top N proveedores por importe y por cantidad, media de compra por proveedor (unidades y factura), número de artículos suministrados y evolución temporal. **Funcionalidad:** Selección de proveedor para análisis detallado y comparación histórico/pasado.

- Página C.ARTICULOS: **Objetivo:** Análisis a nivel artículo. **Qué muestra:** Historial de compras por artículo, fecha de última compra, clasificación ABC por facturación/compras, stock asociado y medias de compra por artículo. **Funcionalidad:** Identificar artículos con bajo movimiento, reposición necesaria o alto coste.

- Página C.DETALLES PEDIDOS: **Objetivo:** Revisar pedidos y líneas a detalle. **Qué muestra:** Cabeceras y líneas de pedido con números de albarán/factura, fechas, cantidades, importes unitarios, descuentos y estados. **Funcionalidad:** Consultar trazabilidad y resolver incidencias por línea/pedido.

- Página C.FACTURACIÓN: **Objetivo:** Control de facturas de proveedores. **Qué muestra:** Facturación normal vs rectificativa, facturas pendientes de registro, listado de facturas con fechas y totales, y comparativa anual. **Funcionalidad:** Detectar diferencias por tipo de factura y filtrar por proveedor/serie/estado.

- Página C.STOCKS: **Objetivo:** Monitorizar inventario y movimientos. **Qué muestra:** Stock disponible, stock reservado/pedido, valoraciones (coste actual/medio), entradas y salidas históricas por mes y movimientos por artículo/almacén. **Funcionalidad:** Analizar rotaciones, validar valoraciones y preparar reposiciones.

- Página C.PENDIENTES: **Objetivo:** Gestionar líneas de pedido no servidas. **Qué muestra:** Líneas pendientes y retrasadas, selector de vista, días de retraso por línea, totales por proveedor y evolución mensual. **Funcionalidad:** Priorizar reclamaciones y acciones de seguimiento con proveedores.

- Página C.GENERADOR INFORMES: **Objetivo:** Construir informes ad hoc. **Qué muestra:** Tablas dinámicas con filas y columnas configurables, métricas mensuales agregadas y listados por proveedor/empresa. **Funcionalidad:** Exportación y filtrado avanzado para reporting puntual.

---

## 4) Cómo usar el informe

### Filtros principales y su uso

- **Periodo (Año/Mes/YTD):** Seleccionar año o mes para comparar YTD con el periodo anterior.

- **Proveedor:** Filtrar para ver facturación, pedidos y pendientes por proveedor concreto.

- **Artículo / Familia:** Focalizar en artículos o familias para análisis de consumo y valoración de stock.

- **Almacén / Empresa:** Aislar la información por ubicación física o entidad legal.

- **Estado (Cabecera/Línea):** Mostrar solo pedidos/facturas en un estado concreto (pendiente, recepcionado, facturado).

### Navegación e interacciones

- **Cross-filtering:** Hacer clic en un proveedor, artículo o mes para que todos los visuales se actualicen al contexto seleccionado.

- **Drill-through a detalles:** Desde gráficas resumidas navegar a la página de detalles de pedidos para traza completa por pedido/linea.

- **Selector en pendientes:** Usar la tabla selector para alternar vistas (líneas pendientes vs retrasadas) sin recargar filtros globales.

- **Exportación desde generador:** Configurar filas y columnas dinámicas y exportar tablas para análisis externo.

### Lectura de KPIs y recomendaciones

- **Interpretación YTD vs anterior:** Comparar facturación y unidades para identificar variaciones de consumo o impacto de precios.

- **Priorizar proveedores:** Centrar acciones en los top N proveedores que concentran la mayor parte del gasto o las mayores incidencias.

- **Gestionar pendientes:** Revisar líneas con alto número de días de retraso y coordinar con logística y proveedor para evitar roturas de stock.

- **Control de stock:** Verificar diferencias entre stock disponible y stock reservado/pedido para planificar reposición y evitar sobrestock.

---

## 5) Glosario breve

- **Facturación año actual:** Importe total facturado a proveedores en el periodo seleccionado del año en curso.

- **Unidades compradas:** Volumen físico (uds) comprado en el periodo seleccionado.

- **Pedidos pendientes:** Líneas de pedido que aún no han sido recepcionadas o facturadas.

- **Pedidos retrasados:** Pedidos cuyo plazo de entrega supera la fecha prevista y muestran días de retraso.

- **Stock disponible:** Cantidad física en almacén que puede ser utilizada para venta o producción (excluye reservado).

- **Valoración de stock:** Cálculo económico del inventario según coste actual o coste medio.

- **Top N proveedores:** Lista ordenada de proveedores que concentran mayor importe o cantidad comprada.