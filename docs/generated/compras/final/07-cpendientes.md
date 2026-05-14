## Visual: Lista de pedidos por proveedor
- **Tipo:** Tabla / lista detallada
- **Qué muestra:** Relación de pedidos agrupados por proveedor con identificador de pedido y artículos asociados, cantidad total por pedido y estado básico de la línea.
- **Funcionalidad:** Permite inspeccionar rápidamente qué pedidos están abiertos por proveedor y navegar hasta la línea de pedido para análisis detallado o acciones operativas (revisión, confirmación, contacto con proveedor).

---

## Visual: Selector de opción
- **Tipo:** Selector (slicer)
- **Qué muestra:** Opciones de visualización o modos de filtrado definidos por el informe (por ejemplo: ver por líneas, por pedidos, por proveedor).
- **Funcionalidad:** Cambia la vista o el modo de análisis del resto de visualizaciones de la página. Se utiliza para alternar entre distintos criterios de agregación o filtros predefinidos.

---

## Visual: Indicador — Líneas pendientes
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Conteo total de líneas de pedido que todavía están pendientes de recepción o cierre.
- **Funcionalidad:** Mide el volumen de trabajo pendiente en términos de líneas de pedido; sirve como métrica de alto nivel para detectar acumulación de aprovisionamiento.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de líneas de pedido que no han sido completamente servidas ni cerradas.
- **Lógica:**
  1. Filtrar las líneas cuyo estado no sea "recibida" ni "anulada".
  2. Excluir líneas con cantidad pendiente igual a 0.
  3. Agregar el conteo de líneas resultantes.

---

## Visual: Indicador — Pedidos retrasados
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número de pedidos que superan la fecha de entrega prevista y aún no están completados.
- **Funcionalidad:** Alerta sobre pedidos con retraso para priorizar gestión con proveedores y logística.

### Cálculo o lógica de la medida
- **Qué expresa:** Cantidad de pedidos cuyo plazo de entrega estimado ha pasado y que permanecen abiertos.
- **Lógica:**
  1. Identificar pedidos con fecha prevista anterior a la fecha actual.
  2. Considerar sólo pedidos cuyo estado sea abierto o parcialmente servido.
  3. Contar pedidos únicos que cumplen estas condiciones.

---

## Visual: Selector — Empresa
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de empresas/centros legales a las que pertenecen los datos.
- **Funcionalidad:** Filtra todas las visualizaciones de la página por la empresa seleccionada para análisis por unidad legal o entidad.

---

## Visual: Selector — Empleado responsable
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de empleados vinculados a pedidos (por ejemplo: comprador asignado).
- **Funcionalidad:** Permite filtrar pedidos y líneas por responsable para medir carga de trabajo o seguimiento por comprador.

---

## Visual: Selector — Proveedor
- **Tipo:** Selector (slicer)
- **Qué muestra:** Listado de proveedores.
- **Funcionalidad:** Filtra el resto de visualizaciones para concentrarse en un proveedor concreto y revisar su historial de pedidos pendientes o retrasos.

---

## Visual: Selector — Año
- **Tipo:** Selector (slicer)
- **Qué muestra:** Años del calendario disponibles en los datos.
- **Funcionalidad:** Permite acotar el análisis a un año concreto para comparar volúmenes y comportamiento por ejercicio.

---

## Visual: Selector — Artículo
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de artículos o referencias.
- **Funcionalidad:** Filtra pedidos y líneas para analizar incidencias por artículo (por ejemplo, identificar artículos con mayor ratio de retraso).

---

## Visual: Selector — Mes (nombre)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Nombres de mes (enero, febrero, …).
- **Funcionalidad:** Limita el análisis a periodos mensuales, útil para ver estacionalidad en pedidos pendientes o picos de retraso.

---

## Visual: Indicador — Pedidos pendientes
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Conteo total de pedidos que aún no están cerrados o completados.
- **Funcionalidad:** Mide el número de pedidos activos pendientes de recepción/gestión, indicador operativo clave para el equipo de compras.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de cabeceras de pedido con entrega pendiente.
- **Lógica:**
  1. Filtrar pedidos cuyo estado sea distinto de "cerrado" o "cancelado".
  2. Contar pedidos únicos que siguen con líneas pendientes o cantidades por recibir.

---

## Visual: Gráfico — Pedidos pendientes por mes
- **Tipo:** Gráfico de columnas / líneas temporal
- **Qué muestra:** Evolución mensual del número de pedidos pendientes.
- **Funcionalidad:** Permite visualizar la tendencia temporal de la carga de pedidos pendientes para detectar meses con mayor presión operativa o efectos estacionales.

---

## Visual: Selector — Almacén
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de almacenes o ubicaciones logísticas.
- **Funcionalidad:** Filtra pedidos y líneas por almacén de destino, útil para identificar problemas logísticos en ubicaciones concretas.

---

## Visual: Indicador — YTD (año a la fecha)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor acumulado año a la fecha de una métrica relevante (por ejemplo, pedidos o líneas pendientes).
- **Funcionalidad:** Ofrece contexto temporal comparativo, mostrando la magnitud acumulada desde inicio de año hasta la fecha actual.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado desde el 1 de enero del año seleccionado hasta la fecha actual.
- **Lógica:**
  1. Determinar el periodo desde el inicio de año hasta la fecha actual.
  2. Agregar la métrica base (conteo de pedidos/ líneas o suma de cantidades) sobre ese periodo.

---

## Visual: Tabla detallada de líneas de pedido
- **Tipo:** Tabla / matriz detallada
- **Qué muestra:** Registro por línea de pedido con columnas clave: identificador de pedido, identificador de línea, descripción de la línea, días de retraso, importe de la línea, estado de la cabecera, proveedor y cantidad solicitada. Incluye agregaciones por pedido y línea.
- **Funcionalidad:** Sirve para análisis operativo y auditoría: localizar líneas con mayor importe, más días de retraso o cantidad pendiente; base para conciliación y acciones con proveedor.

---

## Visual: Gráfico — Proveedores por número de pedidos pendientes
- **Tipo:** Gráfico de barras
- **Qué muestra:** Comparativa entre proveedores del número de pedidos actualmente pendientes.
- **Funcionalidad:** Identifica proveedores con mayor volumen de pedidos sin completar para priorizar negociaciones o medidas correctoras.

---

## Visual: Indicador — Estado de las cabeceras de pedido
- **Tipo:** Gráfico de pastel / tarjeta de filtro
- **Qué muestra:** Distribución por estado de las cabeceras de pedido (por ejemplo: abierto, cerrado, cancelado, en revisión).
- **Funcionalidad:** Permite evaluar el estado global del parque de pedidos y filtrar el resto de visualizaciones por estado específico.

---

## Visual: Indicador — Estado de las líneas de pedido
- **Tipo:** Gráfico de pastel / tarjeta de filtro
- **Qué muestra:** Distribución por estado de las líneas (por ejemplo: pendiente, recibida parcialmente, recibida total, anulada).
- **Funcionalidad:** Complementa la visión por cabecera mostrando la granularidad a nivel de línea; útil para entender si los retrasos son por líneas concretas.

---

## Visual: Indicador — Líneas retrasadas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Conteo de líneas de pedido cuyo retraso en días es superior a 0 (es decir, con fecha prevista pasada y no servidas).
- **Funcionalidad:** Señala el volumen de líneas vencidas que requieren intervención inmediata.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de líneas que han superado su fecha prevista de entrega y no están cerradas.
- **Lógica:**
  1. Calcular diferencia entre fecha prevista y fecha actual para cada línea.
  2. Considerar sólo aquellas con diferencia positiva (días de retraso > 0) y estado abierto.
  3. Contar líneas que cumplen estas condiciones.

---

## Visual: Gráfico combinado — Mes y pedidos pendientes
- **Tipo:** Gráfico combinado (mes vs. pedidos pendientes)
- **Qué muestra:** Relación entre el mes (eje temporal) y la cantidad de pedidos pendientes en cada mes; puede incluir barras y una línea de tendencia.
- **Funcionalidad:** Detectar picos mensuales y verificar si existen meses con un aumento sostenido de pedidos pendientes, facilitando planificación de compras y recursos.

---

Notas de uso general
- Los *selectores* (empresa, empleado, proveedor, artículo, almacén, año y mes) actúan como filtros maestros que afectan a KPI, tablas y gráficos de la página para obtener análisis segmentados.
- Las *tarjetas KPI* (líneas pendientes, líneas retrasadas, pedidos pendientes, pedidos retrasados, YTD) ofrecen puntos de control operativo; combinar estas métricas con filtros por proveedor y mes permite priorizar acciones.
- La *tabla detallada* es la fuente de verdad para acciones operativas: contiene las columnas necesarias para contactar proveedor, cuantificar impacto económico y calcular días de retraso por línea.