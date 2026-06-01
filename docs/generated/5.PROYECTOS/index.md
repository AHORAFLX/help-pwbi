# Resumen Ejecutivo - Proyectos

Dashboard para monitorizar ingresos, gastos, facturación y rentabilidad de proyectos con desglose por cliente, empleado, mes/año y tipo de proyecto.

---

## 1) Resumen ejecutivo

- **Objetivo:** Monitorizar la rentabilidad y evolución económica de los proyectos para apoyar la toma de decisiones comerciales y operativas.

- **Principales KPIs/ámbitos:** Rentabilidad por proyecto, Ingresos actuales vs anteriores, Facturación por cliente, Gastos desglosados por categoría, Horas trabajadas y evolución temporal (mes/año).

- **Audiencia:** Dirección, responsables de proyectos, equipo financiero y analistas de negocio.

---

## 2) Alcance y fuentes de datos

- **Alcance funcional:** Seguimiento de ingresos, gastos, facturación, horas y rentabilidad a nivel de proyecto, cliente y empleado, con filtros temporales por mes y año.

- **Fuentes de datos:** Tablas de proyectos, registros de partes (ingresos/gastos por línea), clientes, empleados, empresas, facturas de clientes y proveedores, ofertas y calendario fiscal.

- **Periodicidad/calidad:** Datos con desglose mensual y anual. Actualización periódica orientada a consolidación mensual y verificación de facturas y partes para garantizar consistencia en rentabilidad.

---

## 3) Estructura por páginas

- **PROYECTOS:** Vista general con lista de clientes, indicadores de rentabilidad por proyecto, comparativa de ingresos actuales y anteriores, filtros por mes y año, y segmentación por empresa, empleado y tipo de proyecto.

- **PROY. PROYECTOS:** Catálogo de proyectos con descripción, totales de oferta, facturación cliente, facturación proveedor, desglose de ingresos y gastos por categoría (material, mano de obra, desplazamientos, externos) y evolución mensual.

- **PROY. DETALLE PROYECTOS:** Información detallada por proyecto: origen y tipo de parte, registros de partes con líneas, fechas, empleado responsable, ingresos y gastos por periodo, rentabilidad por proyecto y horas trabajadas acumuladas.

- **PROY. CLIENTES:** Agrupación por cliente con lista de proyectos asociados, totales de facturación y costes por cliente, desglose por planta, y comparativa ingresos vs gastos por cliente a nivel anual y mensual.

- **PROY. EMPLEADOS:** Desglose de actividad por empleado: horas trabajadas, ingresos y costes de mano de obra, rentabilidad de MO, asignación a proyectos y evolución temporal por mes/año.

---

## 4) Cómo usar el informe

### Filtros principales y su uso

- **Año:** Seleccionar periodo anual para comparar tendencias y consolidar resultados.

- **NombreMes / Mes:** Filtrar por mes para análisis temporal granular.

- **Empresa:** Segmentar información por entidad jurídica o unidad de negocio.

- **Cliente / IdCliente:** Limitar la vista a un cliente concreto para analizar su cartera de proyectos.

- **Empleado:** Visualizar contribución y horas de un empleado determinado.

- **Tipo de proyecto:** Filtrar por tipología para comparar rentabilidades por categoría.

- **EstadoProyecto:** Focalizar en proyectos activos, finalizados o en provisión según necesidades.

- **IdProyecto:** Navegar a nivel de proyecto específico para acceder a la página de detalle.

---

### Navegación e interacciones

- **Selección cruzada:** Hacer clic en un elemento (cliente, proyecto, empleado) filtra el resto de visualizaciones del informe.

- **Drill-through a detalle:** Seleccionar un proyecto permite navegar a la página de detalle para ver partes, línea temporal y desglose de costes.

- **Hover / tooltip:** Pasar el cursor sobre gráficos muestra valores exactos y comparativas temporales.

- **Exportar datos:** Exportar tablas o visuales para conciliación externa o análisis en herramientas adicionales.

- **Comparativas temporales:** Usar combinación Año + Mes para comparar Ingresos actuales vs anteriores o analizar tendencias de gastos.

---

### Lectura de KPIs y recomendaciones

- **Rentabilidad por proyecto:** Priorizar revisión de proyectos con rentabilidad negativa o por debajo del umbral objetivo.

- **Ingresos actuales vs anteriores:** Analizar variaciones mensuales para detectar desviaciones en facturación y anticipar riesgos de liquidez.

- **Desglose de gastos:** Revisar partidas con mayor impacto (material, mano de obra, desplazamientos y externos) para controlar márgenes.

- **Horas trabajadas vs facturación de MO:** Comprobar eficiencia productiva y verificar si la facturación de mano de obra compensa horas registradas.

- **Facturas proveedor vs cliente:** Conciliar facturación y costes para identificar discrepancias que afecten a la rentabilidad.

- **Acción periódica:** Realizar revisiones mensuales de proyectos críticos y consolidación anual para cierre contable.

---

## 5) Glosario breve

- **Rentabilidad proyecto:** Margen económico resultante de ingresos menos costes atribuibles al proyecto.

- **Ingresos:** Cantidad facturada o registrada como ingreso por trabajos realizados en el proyecto.

- **Gastos:** Costes asociados al proyecto, incluidos materiales, mano de obra, desplazamientos y servicios externos.

- **Facturación cliente:** Total de facturas emitidas al cliente por los trabajos del proyecto.

- **Facturación proveedor:** Total de facturas recibidas de proveedores relacionadas con el proyecto.

- **Horas trabajadas:** Suma de horas registradas en partes asociadas al proyecto o empleado.

- **Tipo de proyecto:** Clasificación funcional del proyecto (ej. mantenimiento, implantación, desarrollo).

- **Estado de proyecto:** Situación operativa del proyecto (activo, cerrado, suspendido).

- **Partes / Líneas de parte:** Registros detallados de actividad o consumos que alimentan ingresos y gastos del proyecto.

- **Planta:** Ubicación física o unidad operativa asociada a ejecución y facturación del proyecto.