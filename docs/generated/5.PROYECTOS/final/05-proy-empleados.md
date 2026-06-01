## Página: PROY. EMPLEADOS

### Visual: Selector de año (Calendario — Año)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años del calendario del modelo para filtrar los datos temporales del informe.
- **Funcionalidad:** Permite limitar el análisis a uno o varios años concretos. Afecta a todas las visualizaciones temporales de la página (meses, horas y datos agregados por año).

---

### Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empleados disponibles en el modelo para aplicar filtros por persona.
- **Funcionalidad:** Filtra el resto de visualizaciones para mostrar información asociada únicamente al empleado seleccionado (proyectos, horas trabajadas, facturación y rentabilidad de mano de obra).

---

### Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de clientes para filtrar los datos por cliente.
- **Funcionalidad:** Restringe el análisis a uno o varios clientes, permitiendo ver proyectos, partes y métricas económicas relacionadas con esos clientes.

---

### Visual: Selector de proyecto
- **Tipo:** selector (slicer)
- **Qué muestra:** Relación de proyectos por su descripción para filtrar el informe por proyecto específico.
- **Funcionalidad:** Permite analizar métricas y detalles (horas, facturación, gasto y rentabilidad) a nivel de proyecto seleccionado.

---

### Visual: Resumen por empleado — Ingresos, gastos y rentabilidad de mano de obra
- **Tipo:** tabla/gráfico (resumen agregado por empleado)
- **Qué muestra:** Agregados por empleado que incluyen totales de ingresos de mano de obra, gastos de mano de obra y rentabilidad de mano de obra.
- **Funcionalidad:** Proporciona una vista comparativa de la contribución económica de cada empleado en términos de facturación, coste y margen en mano de obra. Sirve para identificar empleados con mayor facturación o mayor rentabilidad relativa.

### Cálculo o lógica de la medida
- **Qué expresa:** Totales económicos asociados a la mano de obra por empleado.
- **Lógica:** 
  1. Se agrupan los registros por empleado.
  2. Se suman los importes de ingreso por mano de obra para obtener la facturación total de mano de obra.
  3. Se suman los costes asociados a mano de obra para obtener el gasto total.
  4. La rentabilidad de mano de obra se calcula como la diferencia (o margen) entre facturación y gasto o como porcentaje sobre facturación, según la convención del modelo.

---

### Visual: Selector de mes (Calendario — Mes)
- **Tipo:** selector / eje temporal
- **Qué muestra:** Nombres de los meses del calendario para filtrar o dividir la información por periodo mensual.
- **Funcionalidad:** Permite navegación temporal detallada dentro del año seleccionado, para analizar tendencias mensuales en horas, facturación y rentabilidad.

---

### Visual: Selector de tipo de proyecto
- **Tipo:** selector (slicer) / filtro categórico
- **Qué muestra:** Categorías de tipo de proyecto (por ejemplo: desarrollo, mantenimiento, consultoría).
- **Funcionalidad:** Facilita el análisis segmentado por tipo de proyecto, permitiendo comparar métricas (horas, ingresos, costes y rentabilidad) entre distintos tipos.

---

### Visual: Selector de empresa o centro (Empresa)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empresas, filiales o unidades organizativas presentes en el modelo.
- **Funcionalidad:** Permite acotar el análisis a una entidad concreta, útil cuando el modelo contiene datos de varias empresas o centros productivos.

---

### Visual: Horas trabajadas por tipo de hora
- **Tipo:** gráfico (barra o pastel)
- **Qué muestra:** Distribución de horas trabajadas desagregada por tipo de hora (por ejemplo: facturable, no facturable, formación).
- **Funcionalidad:** Muestra la composición del tiempo trabajado, ayudando a identificar qué proporción del esfuerzo es facturable y qué parte corresponden a actividades internas o no facturables. Se utiliza para evaluar la eficiencia y asignación del tiempo.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de horas trabajadas segmentadas por tipo.
- **Lógica:**
  1. Se agrupan las líneas por tipo de hora.
  2. Se suman las horas registradas en cada tipo.
  3. El gráfico representa esas sumas como valores absolutos o porcentuales sobre el total de horas.

---

### Visual: Detalle de partes y líneas por empleado (detalle operativo)
- **Tipo:** tabla detallada
- **Qué muestra:** Línea por línea de partes vinculadas a empleados, mostrando proyecto, línea de parte, fecha, tipo de hora, hora registrada, cliente y planta asociada, así como métricas agregadas: horas trabajadas, importe facturado de mano de obra, gasto de mano de obra y rentabilidad de mano de obra.
- **Funcionalidad:** Permite analizar de forma granular cada registro de trabajo por empleado: identificar cuándo y en qué proyecto se ha trabajado, qué se facturó, coste asociado y margen resultante. Es la base para auditorías de parte, conciliaciones y análisis de desempeño por proyecto/parte.

### Cálculo o lógica de la medida
- **Qué expresa:** Valores desglosados y agregados a nivel de línea de parte.
- **Lógica:**
  1. Cada fila representa una línea de parte con su fecha y atributos descriptivos.
  2. Las horas se suman a nivel de línea para obtener el total de tiempo imputado.
  3. Los importes facturados y los costes de mano de obra se registran por línea y se agregan para obtener totales por empleado, proyecto o periodo.
  4. La rentabilidad se obtiene restando gastos de la facturación a nivel de línea o bien calculando el margen relativo sobre la facturación.

---