## Página: C.PENDIENTES

### Visual: Tabla de pedidos por proveedor
- **Tipo:** tabla / selector cruzado  
- **Qué muestra:** Lista de pedidos agrupados por proveedor con identificador de pedido. Proporciona la relación entre proveedor y pedidos para selección y filtrado cruzado.  
- **Funcionalidad:** Permite seleccionar uno o varios proveedores o pedidos para filtrar el resto de visualizaciones de la página; sirve como entrada para analizar líneas pendientes y retrasos asociados a proveedores concretos.

---

### Visual: Selector de opción (vista)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Opción de visualización o modo de la página (por ejemplo, ver por pedidos, por líneas, o por proveedor).  
- **Funcionalidad:** Cambia la configuración de la página o alterna entre distintos niveles de detalle en los visuales (resumen vs detalle). Se utiliza para adaptar el análisis sin requerir navegación adicional.

---

### Visual: Indicador — Líneas pendientes
- **Tipo:** KPI  
- **Qué muestra:** Número total de líneas de pedido que actualmente están pendientes de recepción o cierre.  
- **Funcionalidad:** Ofrece un indicador inmediato del volumen de trabajo pendiente en términos de líneas; se utiliza para evaluar la carga pendiente y comparar con otros indicadores (retrasos, pedidos pendientes).

### Cálculo o lógica de la medida
- **Qué expresa:** Recuento de líneas de pedido cuya recepción o estado final no está completado.  
- **Lógica:**  
  1. Filtrar las líneas de pedido cuyo estado no sea “recibida” o “cerrada”.  
  2. Excluir líneas anuladas o descartadas.  
  3. Contar las líneas resultantes (puede ser suma de unidades de línea o conteo de líneas según configuración).

---

### Visual: Indicador — Pedidos retrasados
- **Tipo:** KPI  
- **Qué muestra:** Número de pedidos cuya fecha de entrega prevista ha sido superada sin haberse completado.  
- **Funcionalidad:** Señala el volumen de pedidos que requieren atención urgente; se utiliza como alarma operativa y para priorizar acciones con proveedores.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de pedidos con fecha de entrega anterior a la fecha actual y que no están cerrados.  
- **Lógica:**  
  1. Seleccionar pedidos con fecha prevista de entrega < fecha actual.  
  2. Excluir pedidos completados o cancelados.  
  3. Contar los pedidos resultantes.

---

### Visual: Selector — Empresa
- **Tipo:** selector (slicer)  
- **Qué muestra:** Empresa o centro operativo asociado a los datos.  
- **Funcionalidad:** Permite filtrar todos los datos de la página por empresa, útil en entornos multiempresa para aislar la información de una entidad concreta.

---

### Visual: Selector — Empleado responsable
- **Tipo:** selector (slicer)  
- **Qué muestra:** Empleado o responsable asociado a pedidos o líneas.  
- **Funcionalidad:** Filtra los pedidos y líneas por persona responsable, facilitando análisis de rendimiento por gestor o comprador.

---

### Visual: Selector — Proveedor
- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de proveedores.  
- **Funcionalidad:** Filtra la página para centrarse en uno o varios proveedores, permitiendo comparar volúmenes pendientes y retrasos entre proveedores.

---

### Visual: Selector — Año
- **Tipo:** selector (slicer)  
- **Qué muestra:** Año natural asociado a la fecha del pedido o línea.  
- **Funcionalidad:** Limita el análisis a un año concreto para comparar periodos anuales o estudiar tendencias por ejercicio.

---

### Visual: Selector — Artículo
- **Tipo:** selector (slicer)  
- **Qué muestra:** Artículos o referencias de inventario.  
- **Funcionalidad:** Permite focalizar el análisis en artículos concretos con líneas pendientes o retrasadas, útil para gestión de stock y priorización logística.

---

### Visual: Selector — Mes
- **Tipo:** selector (slicer)  
- **Qué muestra:** Meses del año en formato nombre (enero, febrero, …).  
- **Funcionalidad:** Filtra por mes para analizar estacionalidad o repasar la evolución mensual de pedidos y líneas pendientes.

---

### Visual: Indicador — Pedidos pendientes
- **Tipo:** KPI  
- **Qué muestra:** Número total de pedidos que todavía no se han completado.  
- **Funcionalidad:** Mide la cartera activa de pedidos que requieren seguimiento; se usa para dimensionar recursos y priorizar gestión.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de pedidos cuyo estado no es finalizado.  
- **Lógica:**  
  1. Incluir pedidos con estado distinto a “completado” y no cancelados.  
  2. Aplicar filtros de contexto (empresa, proveedor, fecha).  
  3. Contar los pedidos resultantes.

---

### Visual: Gráfico temporal — Pedidos pendientes por mes
- **Tipo:** gráfico de líneas o columnas temporal  
- **Qué muestra:** Evolución mensual del número de pedidos pendientes a lo largo del periodo seleccionado.  
- **Funcionalidad:** Permite identificar tendencias, picos de acumulación y estacionalidad en los pedidos pendientes; útil para planificación y detección de desviaciones en el tiempo.

---

### Visual: Selector — Almacén
- **Tipo:** selector (slicer)  
- **Qué muestra:** Almacenes o ubicaciones logísticas.  
- **Funcionalidad:** Filtra la información por almacén para identificar dónde se concentran las líneas pendientes o los retrasos.

---

### Visual: Indicador / selector — YTD (Año a la fecha)
- **Tipo:** selector / KPI (según implementación)  
- **Qué muestra:** Activación o visualización de datos acumulados "Año a la fecha".  
- **Funcionalidad:** Activa el cálculo YTD para comparar acumulados desde inicio de año hasta la fecha actual; se utiliza para análisis comparativo temporal y seguimiento del progreso anual.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado desde inicio de año hasta fecha actual para la métrica aplicada (por ejemplo, pedidos pendientes YTD).  
- **Lógica:**  
  1. Determinar el primer día del año en el contexto seleccionado.  
  2. Acumular valores desde esa fecha hasta la fecha actual.  
  3. Aplicar los mismos filtros de proveedor/artículo/empresa que el contexto de la página.

---

### Visual: Tabla detallada — Líneas de pedido y métricas
- **Tipo:** tabla / matriz detallada  
- **Qué muestra:** Registro por línea de pedido con columnas de: identificador de pedido y línea, descripción de la línea, días de retraso, importe de la línea, estado de la cabecera, proveedor, cantidad pendiente, y flags de líneas pendientes o retrasadas.  
- **Funcionalidad:** Es el detalle operativo principal para análisis y seguimiento. Permite ordenar, filtrar y exportar las líneas que requieren acción. Es la fuente para investigar causas de retrasos o concentraciones por proveedor, artículo o almacén.

---

### Visual: Gráfico — Pedidos pendientes por proveedor
- **Tipo:** gráfico de barras (o columnas)  
- **Qué muestra:** Distribución del número de pedidos pendientes por proveedor.  
- **Funcionalidad:** Facilita la identificación de proveedores con mayor volumen de pedidos pendientes para enfocar negociaciones o acciones correctoras.

---

### Visual: Selector — Estado del pedido (cabecera)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Estados posibles de la cabecera del pedido (p. ej. generado, en curso, recibido, cerrado).  
- **Funcionalidad:** Filtra el conjunto de pedidos según su estado general, permitiendo aislar exclusivamente pedidos abiertos, en proceso o finalizados.

---

### Visual: Selector — Estado de la línea
- **Tipo:** selector (slicer)  
- **Qué muestra:** Estados de las líneas individuales (p. ej. pendiente, parcial, recibida).  
- **Funcionalidad:** Permite centrarse en líneas en estado concreto, como pendientes o parcialmente recibidas, para gestionar recepciones y discrepancias.

---

### Visual: Indicador — Líneas retrasadas
- **Tipo:** KPI  
- **Qué muestra:** Conteo de líneas cuya fecha de recepción prevista ya ha pasado sin haberse recibido.  
- **Funcionalidad:** Indica la magnitud del problema a nivel de línea, complementando el KPI de pedidos retrasados para diferenciar entre pedidos con varias líneas afectadas y pedidos tardíos en su conjunto.

### Cálculo o lógica de la medida
- **Qué expresa:** Recuento de líneas con plazo vencido y no recibidas.  
- **Lógica:**  
  1. Filtrar líneas con fecha de entrega prevista < fecha actual.  
  2. Excluir líneas marcadas como recibidas o canceladas.  
  3. Contar las líneas resultantes o sumar la cantidad pendiente según la métrica deseada.

---