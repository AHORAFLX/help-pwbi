### Visual: Selector de Año
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Permite seleccionar el año calendario para filtrar todo el informe.
- **Funcionalidad:** Filtra las métricas y tablas de facturación por el año elegido. Es la dimensión temporal principal para comparar periodos actuales y anteriores.

---

### Visual: Selector de Mes (Nombre del mes)
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de meses por nombre para aplicar filtro mensual sobre los datos.
- **Funcionalidad:** Restringe el análisis al/los meses seleccionados; útil para ver periodos concretos dentro del año seleccionado.

---

### Visual: Selector YTD (Acumulado año)
- **Tipo:** *selector (slicer) / indicador funcional*
- **Qué muestra:** Control para activar o indicar el cálculo *Year To Date* (acumulado desde inicio de año hasta la fecha seleccionada).
- **Funcionalidad:** Cuando está activo, las medidas muestran valores acumulados desde el 1 de enero hasta la fecha final seleccionada. Sirve para comparar acumulados anuales frente a periodos equivalentes del año anterior.

---

### Visual: Selector de Proveedor
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de proveedores para segmentar las compras y facturación por proveedor.
- **Funcionalidad:** Filtra todas las visualizaciones a las facturas y medidas relacionadas con el(s) proveedor(es) seleccionado(s). Permite identificar proveedores con mayor facturación o rectificaciones.

---

### Visual: Selector de Almacén
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de almacenes para filtrar las operaciones por ubicación de stock.
- **Funcionalidad:** Limita el análisis a movimientos y facturación asociados a un almacén concreto; útil para atribuir coste/consumo por ubicación.

---

### Visual: Selector de Artículo
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de artículos/productos para focalizar el análisis en referencias concretas.
- **Funcionalidad:** Al seleccionar uno o varios artículos, las métricas y la tabla de facturas muestran únicamente las entradas que incluyen esos artículos, facilitando análisis de gasto por referencia.

---

### Visual: Selector de Empleado
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Listado de empleados vinculados a procesos de compra/gestión de facturas.
- **Funcionalidad:** Filtra facturas y estados por responsable o usuario asociado, permitiendo revisar actividad por gestor.

---

### Visual: Selector de Empresa
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Empresas del grupo o unidades legales disponibles en el modelo.
- **Funcionalidad:** Permite analizar la facturación por unidad legal; condiciona todas las medidas y la vista de detalle a la empresa seleccionada.

---

### Visual: Selector Estado de Línea
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Estados posibles de las líneas de factura (por ejemplo: pendiente, contabilizada, anulada).
- **Funcionalidad:** Filtra las líneas mostradas en el informe para centrarse en el estado operativo deseado; útil para auditoría y control de procesos.

---

### Visual: Selector Estado de Cabecera
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Estados de cabecera de factura (por ejemplo: provisional, cerrada, rectificada).
- **Funcionalidad:** Filtra facturas completas por su estado administrativo, ayudando a gestionar pendientes y rectificaciones.

---

### Visual: KPI — Facturación normal (periodo actual)
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Importe total de facturación de tipo *normal* para el periodo actual seleccionado.
- **Funcionalidad:** Indicador principal para ver el volumen de compras facturadas en condiciones normales en el periodo; sirve como referencia para comparativas con el periodo anterior o con otros tipos de factura.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe de las facturas catalogadas como *normales* en el periodo de filtrado.
- **Lógica:**
  1. Filtrar facturas por tipo = normal y por periodo temporal seleccionado.
  2. Sumar el importe total de cada factura.
  3. Aplicar los filtros de proveedor, artículo, almacén, empresa y estados activos.

---

### Visual: KPI — Facturación normal (periodo anterior)
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Importe total de facturación normal para el periodo equivalente del periodo anterior.
- **Funcionalidad:** Permite comparar la evolución año a año o periodo a periodo de la facturación normal.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe de facturas normales en el periodo comparable del año anterior.
- **Lógica:**
  1. Determinar el periodo equivalente en el año anterior en función del filtro temporal actual.
  2. Filtrar facturas por tipo = normal y por ese periodo anterior.
  3. Sumar los importes y aplicar mismos filtros de segmentación que para el periodo actual.

---

### Visual: KPI — Facturación rectificativa (periodo actual)
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Total facturado en facturas rectificativas (notas de crédito / rectificaciones) en el periodo actual.
- **Funcionalidad:** Monitoriza el volumen de rectificaciones, permitiendo identificar devoluciones o ajustes que afectan a la facturación de compras.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe agregado de facturas marcadas como rectificativas en el periodo activo.
- **Lógica:**
  1. Filtrar facturas por tipo = rectificativa y periodo seleccionado.
  2. Agregar importes (tener en cuenta signo si las rectificaciones restan importe).
  3. Aplicar filtros adicionales (proveedor, almacén, artículo, empresa).

---

### Visual: KPI — Facturación rectificativa (periodo anterior)
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Importe de rectificaciones en el periodo equivalente del año anterior.
- **Funcionalidad:** Facilita la comparación del comportamiento de rectificaciones entre periodos.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes de rectificaciones en el periodo comparable anterior.
- **Lógica:**
  1. Calcular el periodo equivalente del año anterior.
  2. Filtrar por tipo = rectificativa en ese periodo.
  3. Agregar importes y aplicar filtros de segmentación.

---

### Visual: KPI — Facturación a acreedores (periodo actual)
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Total neto de facturación dirigida a acreedores/proveedores en el periodo actual.
- **Funcionalidad:** Mide la obligación con acreedores generada en el periodo, útil para tesorería y control de cuentas por pagar.

### Cálculo o lógica de la medida
- **Qué expresa:** Importes de facturas que se imputan como deuda a acreedores en el periodo seleccionado.
- **Lógica:**
  1. Identificar facturas clasificadas como dirigidas a acreedores.
  2. Filtrar por periodo activo y sumar los importes correspondientes.
  3. Considerar filtros de proveedor y empresa para segmentación.

---

### Visual: KPI — Facturación a acreedores (periodo anterior)
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Monto de facturación a acreedores en el periodo equivalente del año anterior.
- **Funcionalidad:** Permite evaluar la evolución de las obligaciones con acreedores respecto al periodo anterior.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importes dirigidos a acreedores en el periodo anterior equivalente.
- **Lógica:**
  1. Determinar periodo equivalente en año anterior.
  2. Filtrar facturas de acreedores en ese periodo y sumar importes.
  3. Aplicar los mismos filtros de segmentación.

---

### Visual: Tabla de facturas (detalle)
- **Tipo:** *tabla / matriz*
- **Qué muestra:** Detalle de facturas de compras con columnas clave:
  - Identificador interno de factura
  - Número de factura
  - Número de factura proveedor
  - Fecha de factura
  - Fecha de actualización de la factura
  - Descripción de la factura
  - Nombre del proveedor
  - Serie de factura
  - Tipo de factura
  - Observaciones de la factura
  - Importe total de la factura
- **Funcionalidad:** Vista detallada para inspección registro a registro, permite ordenar, filtrar, exportar y realizar comprobaciones operativas y de auditoría. Es la fuente para validar las cifras agregadas mostradas en los KPIs.

---

Cada visual actúa de forma conjunta: los *selectores* (años, meses, proveedores, almacenes, artículos, empleados, empresas, estados) establecen el contexto y filtran las *tarjetas KPI* y la *tabla de detalle*. Las métricas de tipo actual/anterior y normal/rectificativa/acreedor están diseñadas para comparativas temporales y control operativo, mostrando importes acumulados o puntuales según la selección temporal (incluyendo la opción YTD para acumulados anuales).