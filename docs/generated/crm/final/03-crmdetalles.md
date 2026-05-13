## Visual: Selector "Año hasta la fecha" (YTD)
- **Tipo:** selector (slicer)
- **Qué muestra:** Activa o desactiva el filtro "Año hasta la fecha" para el periodo seleccionado.
- **Funcionalidad:** Permite limitar el análisis al rango acumulado desde el inicio del año hasta la fecha actual. Al activar este control, todos los gráficos y tablas del informe se actualizan para mostrar métricas YTD.

---

## Visual: Selector "Tipo de oportunidad"
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de tipos de oportunidad disponibles en el CRM (por ejemplo: nueva venta, renovación, venta cruzada).
- **Funcionalidad:** Filtra todas las visualizaciones del informe por el tipo de oportunidad seleccionado, permitiendo comparar composición y evolución de pipeline por tipo.

---

## Visual: Selector "Año hasta la fecha" (duplicado)
- **Tipo:** selector (slicer)
- **Qué muestra:** Idéntico al selector YTD anterior; ofrece la misma funcionalidad de filtro sobre el año hasta la fecha.
- **Funcionalidad:** Proporciona un punto de control adicional en la disposición de la página para aplicar el filtro YTD sin desplazarse.

---

## Visual: Selector "Cliente"
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de clientes registrados en el CRM.
- **Funcionalidad:** Filtra el resto de visualizaciones para focalizar el análisis en uno o varios clientes, útil para revisar pipeline, importe probable y operaciones ganadas por cliente.

---

## Visual: Evolución mensual del importe probable y operaciones ganadas
- **Tipo:** gráfico (serie temporal / columnas combinadas)
- **Qué muestra:** Evolución por año y mes del *importe probable* agregado y del número de *operaciones ganadas*.
- **Funcionalidad:** Permite analizar la tendencia temporal del pipeline estimado frente a las operaciones cerradas con éxito. Se puede segmentar por tipo de oportunidad, estado, cliente o responsable para identificar patrones estacionales o el impacto de campañas.

### Cálculo o lógica de la medida
- **Qué expresa:**
  - *Importe probable agregado:* valor estimado de las oportunidades en ese periodo.
  - *Operaciones ganadas (conteo):* número de oportunidades cuyo estado indica cierre exitoso.
- **Lógica:**
  1. Agrupación por año y mes.
  2. Suma del importe probable por periodo.
  3. Conteo de oportunidades con estado "ganada" por periodo.
  4. Aplicación de los filtros de página (tipo, cliente, empleado, estado).

---

## Visual: Oportunidades ganadas por mes
- **Tipo:** gráfico (columnas)
- **Qué muestra:** Número mensual de oportunidades que se han cerrado como ganadas, desglosado por año y mes.
- **Funcionalidad:** Facilita el seguimiento de la conversión efectiva del pipeline a ventas reales en periodo mensual; permite comparar años y evaluar la estacionalidad o efectos de iniciativas comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de oportunidades cuyo estado corresponde a cierre ganado.
- **Lógica:**
  1. Filtrado de registros por estado = ganado.
  2. Agrupación por año y nombre de mes.
  3. Conteo de registros por grupo.

---

## Visual: Selector "Empresa"
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de las empresas (entidades legales o unidades de negocio) asociadas a las oportunidades.
- **Funcionalidad:** Filtra el informe por empresa para analizar pipeline y resultados a nivel de entidad empresarial.

---

## Visual: Selector "Mes" (nombre del mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de nombres de mes (enero, febrero, …) para filtrar por mes del periodo.
- **Funcionalidad:** Permite enfocar las visualizaciones en meses concretos, útil para análisis comparativos mensuales o para seleccionar meses específicos en combinación con el año.

---

## Visual: Pipeline mensual por cliente / tipo / probabilidad
- **Tipo:** gráfico (serie temporal con desagregación / área o columnas apiladas)
- **Qué muestra:** Distribución del importe probable por mes y año, desglosado por cliente, tipo de oportunidad y estado, con referencia a la probabilidad de éxito de cada oportunidad.
- **Funcionalidad:** Ayuda a evaluar la calidad del pipeline (importe vs probabilidad) y a priorizar acciones comerciales por cliente o tipo. Permite visualizar cuánta parte del importe probable tiene mayor probabilidad de convertirse en venta.

### Cálculo o lógica de la medida
- **Qué expresa:** Valores del pipeline ponderado y no ponderado por probabilidad, y su desagregación por dimensiones de cliente, tipo y estado.
- **Lógica:**
  1. Suma del importe probable por mes y dimensionamiento por cliente/tipo/estado.
  2. Cálculo de métricas complementarias basadas en la probabilidad de éxito (por ejemplo, importe ponderado = importe probable * probabilidad de éxito).
  3. Representación acumulada o apilada según la configuración visual.

---

## Visual: Selector "Año"
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años del calendario disponible en el modelo.
- **Funcionalidad:** Filtra todas las visualizaciones para consultar periodos concretos por año o comparar varios años.

---

## Visual: Tabla detallada de oportunidades (estado, cliente, responsable)
- **Tipo:** tabla / matriz
- **Qué muestra:** Listado detallado de oportunidades con desglose por estado, cliente y responsable, incluyendo campos clave como importe probable, probabilidad de éxito y estado de la oportunidad.
- **Funcionalidad:** Sirve para inspección operativa: revisar atributos de cada oportunidad, identificar responsables, y navegar desde el resumen (gráficos) hasta el detalle operativo para acciones comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Valores detallados por oportunidad y agregados por grupo cuando procede.
- **Lógica:**
  1. Filtrado por las selecciones activas de año/mes/tipo/cliente/empresa.
  2. Presentación de columnas clave: cliente, responsable, estado, importe probable, probabilidad de éxito y fecha.
  3. Posibilidad de ordenar y explorar para seguimiento comercial.

---