## Visual: Empleado (selector de empleado)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de empleados responsables asociados a pedidos.  
- **Funcionalidad:** Filtra el resto de la página para mostrar sólo los pedidos y líneas gestionadas por el empleado seleccionado. Permite aislar la actividad por responsable para análisis de rendimiento o revisiones operativas.

---

## Visual: Empresa (selector de empresa)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de empresas/entidades comerciales asociadas a los pedidos.  
- **Funcionalidad:** Restringe el informe a una o varias empresas, permitiendo comparar indicadores y revisar detalle de pedidos por entidad.

---

## Visual: Artículo (selector de artículo)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Catálogo de artículos/productos incluidos en los pedidos.  
- **Funcionalidad:** Filtra la vista detallada para mostrar únicamente las líneas de pedido que contienen el artículo seleccionado. Útil para análisis de rotación por SKU y control de incidencias por producto.

---

## Visual: Estado del pedido (cabecera) (selector de estado de cabecera)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Estados posibles de la cabecera del pedido (por ejemplo: pendiente, confirmado, cerrado).  
- **Funcionalidad:** Permite segmentar los pedidos según su estado a nivel de cabecera para controlar pendientes, seguimientos y cierres administrativos.

---

## Visual: Estado de línea (selector de estado de línea)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Estados aplicables a cada línea del pedido (por ejemplo: pendiente, servido, anulado).  
- **Funcionalidad:** Filtra a nivel de línea para analizar discrepancias por línea (por ejemplo, líneas no servidas dentro de pedidos cerrados).

---

## Visual: Proveedor (selector de proveedor)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de proveedores vinculados a los pedidos.  
- **Funcionalidad:** Limita la información a los pedidos y líneas de un proveedor concreto, facilitando análisis de rendimiento, acuerdos comerciales y seguimiento de albaranes/facturas por proveedor.

---

## Visual: Almacén (selector de almacén)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Almacenes o ubicaciones logísticas donde se registran las líneas de pedido.  
- **Funcionalidad:** Filtra pedidos según almacén de destino/gestión para análisis de stock, recepción y logística.

---

## Visual: Mes (selector por nombre de mes)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Nombres de mes del calendario fiscal/operativo.  
- **Funcionalidad:** Filtra la información por mes para análisis temporal de pedidos y entradas. Compatible con comparativos mensuales y revisiones de actividad periódica.

---

## Visual: Año (selector por año)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Años disponibles en el calendario del modelo.  
- **Funcionalidad:** Restringe el conjunto de datos a un año concreto para análisis anual y para activar cálculos temporales (p. ej. YTD).

---

## Visual: YTD (selector año a la fecha)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Indicador/selector que identifica el ámbito "Year-To-Date" (año hasta la fecha).  
- **Funcionalidad:** Aplica un filtro temporal para limitar los datos al periodo acumulado desde el inicio del año hasta la fecha seleccionada. Facilita comparativas acumuladas y seguimiento de objetivos anuales.

---

## Visual: Tabla Detallada de Pedidos y Líneas (detalle por empresa, pedido y línea)
- **Tipo:** gráfico (tabla detallada)  
- **Qué muestra:** Desglose de pedidos y sus líneas con columnas de empresa, número de pedido, estado de la cabecera, fechas (pedido, albarán, actualización de albarán, factura), proveedor, número y descripción de línea, estado de línea, artículo, almacén, cantidad, precio unitario, descuento, importe de línea, y referencias a albaranes y facturas. Incluye agregaciones de importes y contadores (líneas, albaranes, facturas).  
- **Funcionalidad:** Es el visual principal para revisar el detalle operativo de compras. Permite:
  - Examinar cada línea de pedido y sus metadatos (fechas, estados, proveedor, almacén).
  - Ver importes y cantidades agregadas por combinación de empresa/pedido/línea.
  - Navegar para identificar discrepancias entre pedido, albarán y factura.
  - Aplicar los selectores de empresa, proveedor, artículo, empleado, almacén, estado y periodo para acotar el análisis.

### Cálculo o lógica de las agregaciones
- **Qué expresa:** Totales y recuentos asociados a las líneas de pedido (importe de línea total, cantidades suministradas, descuentos aplicados, y recuentos de albaranes/facturas/lineas).  
- **Lógica:**  
  1. La tabla agrupa por identificadores jerárquicos (empresa → pedido → línea) para mostrar el detalle por línea.  
  2. Las columnas numéricas presentan agregaciones por fila/agrupación: suma de cantidad, suma de importe de línea y suma de descuento.  
  3. Las referencias a albaranes y facturas se muestran como valores asociados y en algunos casos como contadores si hay varias entradas por línea (agregación mediante suma o conteo según campo).  
  4. Las fechas reflejan distintos hitos del ciclo de compra: fecha de pedido, fecha de albarán, fecha de actualización del albarán y fecha de factura.  
  5. Los filtros de la página (empresa, proveedor, artículo, empleado, almacén, estados y periodo) afectan la granularidad y los totales mostrados en la tabla.

---