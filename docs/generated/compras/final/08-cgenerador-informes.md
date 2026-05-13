---

## Visual: Selección de columnas dinámica (Compras)
- **Tipo:** selector / configuración de tabla
- **Qué muestra:** Lista de columnas disponibles para la visualización de datos de compras; permite activar o desactivar columnas que luego se reflejan en las tablas o matrices del informe.
- **Funcionalidad:** Controla qué atributos y medidas aparecen en las tablas de compras sin necesidad de modificar el modelo. Se utiliza para personalizar matrices según el análisis requerido (por ejemplo, mostrar u ocultar unidades, importes por año o indicadores de retraso).

---

## Visual: Tabla proveedores por empresa — vista analítica (multifiltro)
- **Tipo:** tabla / matriz
- **Qué muestra:** Relación entre proveedores y empresas con métricas de compras asociadas: facturación total, facturación del año en curso y número de líneas pendientes de facturar. Incluye múltiples filtros aplicados por contexto para segmentación detallada.
- **Funcionalidad:** Permite analizar el rendimiento de proveedores por empresa y detectar proveedores con mayor riesgo (p. ej., muchas líneas pendientes). Sirve para comparar importes históricos frente a la actividad del año actual y para priorizar acciones de gestión de compras.

### Cálculo o lógica de la medida
- **Qué expresa:**
  - *Facturación total:* Suma de importes facturados a proveedores en el período histórico considerado.
  - *Facturación año actual:* Suma de importes facturados filtrados al año en curso.
  - *Líneas pendientes de facturar:* Conteo de líneas de pedido de compra que aún no han sido facturadas.
- **Lógica:**
  1. *Facturación total:* sumar el campo importe de facturas para el conjunto de registros seleccionados por filtros de proveedor/empresa.
  2. *Facturación año actual:* aplicar filtro de calendario al año corriente y sumar importes.
  3. *Líneas pendientes:* filtrar líneas de pedido cuyo estado sea “pendiente de factura” y devolver la cuenta de líneas.

---

## Visual: Tabla proveedores por empresa — vista filtrada (foco puntual)
- **Tipo:** tabla / lista
- **Qué muestra:** Lista de proveedores (por empresa) con métricas clave enfocadas a un contexto concreto (por ejemplo, período o estado de la orden), mostrando principalmente facturación total, facturación del año y líneas pendientes.
- **Funcionalidad:** Versión filtrada de la matriz para centrarse en un subconjunto (solo un filtro activo). Se utiliza para análisis rápido sobre un proveedor o empresa seleccionada, facilitando decisiones operativas puntuales.

### Cálculo o lógica de la medida
- **Qué expresa:**
  - *Facturación del año actual:* volumen facturado en el año actual dentro del filtro aplicado.
  - *Líneas pendientes de facturar:* volumen o cantidad de líneas aún sin factura dentro del filtro aplicado.
- **Lógica:**
  1. Aplicar el filtro activo (p. ej., empresa o proveedor).
  2. Calcular la suma de importes para el año actual.
  3. Contar las líneas cuyo estado indique pendiente dentro del subconjunto filtrado.

---

## Visual: Tabla proveedores por empresa — lista operativa (vista simplificada)
- **Tipo:** tabla / tarjeta compacta
- **Qué muestra:** Versión simplificada de la relación proveedor–empresa, orientada a presentación de métricas prioritarias (facturación año actual y pendientes) con un único filtro para navegación.
- **Funcionalidad:** Ofrece una vista condensada para usuarios que necesitan la información esencial de forma rápida, ideal para dashboards operativos o para integrarse como elemento dentro de otros paneles.

---

## Visual: Tabla proveedores por empresa — panel completo (filtros extendidos)
- **Tipo:** tabla / matriz avanzada
- **Qué muestra:** Mapa completo de proveedores vs empresas con las mismas métricas de facturación y pendientes, expuesto con mayor granularidad y soporte para un conjunto amplio de filtros (38) que permiten segmentación por múltiples dimensiones (periodos, categorías, estados, etc.).
- **Funcionalidad:** Herramienta de análisis profunda para auditoría o control, permitiendo combinar múltiples criterios de filtro y obtener vistas altamente específicas de la actividad de compras por proveedor y por empresa.

### Cálculo o lógica de la medida
- **Qué expresa:**
  - *Facturación total y por año:* resumen de importes en función del contexto temporal.
  - *Líneas pendientes:* indicador operacional de trabajo por facturar.
- **Lógica:**
  1. Aplicar la selección de filtros múltiples (empresa, periodo, categoría, estado, etc.).
  2. Calcular sumas y recuentos sobre el subconjunto resultante.
  3. Mostrar resultados agregados por proveedor y/o por empresa según el diseño de la matriz.

---

## Visual: Selección de filas dinámica (Compras)
- **Tipo:** selector / configuración de tabla
- **Qué muestra:** Lista de filas o atributos disponibles para incluir como filas en matrices o tablas de compras; permite reorganizar la jerarquía de filas para distintas vistas analíticas.
- **Funcionalidad:** Controla la estructura de las tablas de compras (p. ej., alternar entre agrupar por proveedor, por familia de artículo o por orden de compra) sin cambiar el modelo de datos, facilitando análisis verticales u horizontales rápidos.

---

## Visual: Evolución mensual de compras
- **Tipo:** gráfico de series temporales (línea/columna)
- **Qué muestra:** Tendencias mensuales de múltiples indicadores de compras a lo largo del año: facturación total, facturación del año actual y anterior, facturación por tipo (acreedor/normal), unidades compradas actuales y anteriores, medias de compra por proveedor y por artículo, líneas pendientes y retrasadas, y número de proveedores activos en el año.
- **Funcionalidad:** Permite comparar el comportamiento mensual de las compras entre años, detectar estacionalidades, localizar picos de actividad o problemas (p. ej., incremento de líneas retrasadas) y evaluar la evolución de la base de proveedores. El eje temporal está en meses (nombre del mes), facilitando análisis por periodo.

### Cálculo o lógica de las medidas clave
- **Qué expresa:**
  - *Facturación total:* importe facturado por mes.
  - *Facturación año actual / año anterior:* importes filtrados por el año correspondiente.
  - *Facturado acreedor / normal:* desagregación del importe por tipo de facturación.
  - *Unidades compradas actuales / anteriores:* número de unidades recibidas por mes y por año.
  - *Media de compra por proveedor / por artículo:* promedio de importe o unidades por proveedor o por artículo en el período.
  - *Media de compra por artículo (actual):* importe medio facturado por artículo en el año actual.
  - *Líneas pendientes y retrasadas (facturación y unidades):* recuento/importe de líneas que están pendientes de facturar o que superan la fecha prevista de entrega.
  - *Número de proveedores año actual:* cantidad de proveedores con actividad en el año en curso.
- **Lógica:**
  1. Agrupar los registros por mes (nombre de mes) según la tabla de calendario.
  2. Para cada indicador temporal:
     - Aplicar filtros de año cuando proceda (año actual vs anterior).
     - Sumar importes o unidades según el indicador.
     - Para medias: dividir la suma de importes/unidades entre el conteo de proveedores o artículos relevantes.
     - Para pendientes/retrasadas: filtrar líneas por estado (pendiente/retrasada) y calcular suma o recuento.
  3. Representar cada serie en el gráfico para facilitar comparación entre indicadores y entre años.

---