---

## Visual: Selector "Año hasta la fecha" (YTD) — instancia 1
- **Tipo:** selector (slicer)
- **Qué muestra:** Control para activar/desactivar la vista *Año hasta la fecha* que limita los datos al periodo transcurrido del año en curso.
- **Funcionalidad:** Permite alternar el contexto temporal del resto de visualizaciones entre ver todo el historial disponible o centrarse únicamente en los datos acumulados desde el inicio del año hasta la fecha actual. Se usa para comparar rendimiento acumulado anual frente a periodos completos.

---

## Visual: Selector "Tipo de oportunidad"
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de tipos de oportunidad (categorías comerciales) disponibles en el CRM.
- **Funcionalidad:** Filtra todas las visualizaciones del informe por el tipo de oportunidad seleccionado, habilitando análisis segmentados por categoría comercial (por ejemplo: nuevo negocio, upsell, renovación).

---

## Visual: Selector "Año hasta la fecha" (YTD) — instancia 2
- **Tipo:** selector (slicer)
- **Qué muestra:** Mismo control de *Año hasta la fecha* para aplicar el filtro YTD.
- **Funcionalidad:** Proporciona la misma capacidad de filtrado temporal que la instancia previa; puede estar colocada en otra zona de la página para accesibilidad o para sincronizar con un panel concreto.

---

## Visual: Selector "Cliente"
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de clientes registrados en el CRM.
- **Funcionalidad:** Filtra el análisis por cliente, permitiendo revisar oportunidades, importes probables y operaciones ganadas para uno o varios clientes concretos.

---

## Visual: Evolución mensual de importe probable y operaciones ganadas (con desgloses)
- **Tipo:** gráfico (serie temporal: columnas o líneas combinadas)
- **Qué muestra:** Serie temporal por *año* y *mes* del **importe probable** estimado de las oportunidades y del **número de operaciones ganadas**, con posibilidad de desagregar por tipo de oportunidad, estado, cliente, empleado y probabilidad de éxito.
- **Funcionalidad:** 
  - Visualiza la tendencia mensual del pipeline y de la conversión a operaciones ganadas.
  - Permite identificar meses con mayor importe probable y evaluar si esos meses con mayor importe se transforman en operaciones reales ganadas.
  - Incorpora 2 filtros a nivel de visual (aplicados sobre la visualización específica) que restringen la vista según condiciones predefinidas (por ejemplo, periodo o estado), manteniendo el resto del informe intacto.

### Cálculo o lógica de la medida
- **Qué expresa:** El *importe probable* representa la suma del valor estimado de las oportunidades en pipeline; *operaciones ganadas* es el conteo de oportunidades cuya situación se considera ganada.
- **Lógica:**
  1. Se agregan los importes estimados de cada oportunidad por mes y año.
  2. Se cuenta el número de oportunidades cuyo estado es "ganada" por mes y año.
  3. La *probabilidad de éxito* puede utilizarse como factor para calcular un *importe esperado* (importe probable × probabilidad de éxito) si se requiere una estimación ponderada del pipeline.

---

## Visual: Comparativa mensual de operaciones ganadas e importe probable
- **Tipo:** gráfico (serie temporal)
- **Qué muestra:** Tendencia mensual por año del importe probable y del total de oportunidades ganadas, con posibilidad de filtrar por cliente, empleado y estado.
- **Funcionalidad:** Facilita la comparación entre el valor del pipeline y la materialización de ventas ganadas en cada mes. Útil para validar conversión y estacionalidad en ventas.

### Cálculo o lógica de la medida
- **Qué expresa:** Refleja la relación entre pipeline estimado y resultados cerrados.
- **Lógica:**
  1. Sumar importes probables por mes.
  2. Contar oportunidades con estado "ganada" por mes.
  3. Mostrar ambas series conjuntamente para detectar divergencias.

---

## Visual: Selector "Empresa"
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas (entidades legales o unidades de negocio) relacionadas con las oportunidades.
- **Funcionalidad:** Filtra el informe por empresa, permitiendo segmentar el pipeline y resultados por la entidad comercial responsable.

---

## Visual: Selector "Mes"
- **Tipo:** selector (slicer) / eje temporal
- **Qué muestra:** Meses del año (nombre del mes) para seleccionar un periodo mensual específico.
- **Funcionalidad:** Filtra las visualizaciones por mes concreto; útil para centrarse en el análisis mensual sin alterar el filtro de año o YTD.

---

## Visual: Detalle temporal del pipeline por cliente/tipo/estado/empleado
- **Tipo:** gráfico o tabla detallada (serie temporal con desgloses)
- **Qué muestra:** Evolución por año y mes del pipeline (importe probable) y de las oportunidades ganadas, con capacidad de detalle por cliente, tipo de oportunidad, estado, empleado y probabilidad de éxito.
- **Funcionalidad:** Permite un análisis granular del pipeline por dimisiones comerciales y operativas, facilitando:
  - Identificar responsables y clientes con mayor contribución al importe probable.
  - Filtrar por estado y probabilidad para priorización de acciones comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Muestra el pipeline real y su potencial de cierre según probabilidades asignadas.
- **Lógica:**
  1. Agrupación por año y mes.
  2. Suma de importes probables.
  3. Opcionalmente, cálculo de importe esperado usando probabilidad de éxito como factor de ponderación.
  4. Conteo de oportunidades marcadas como ganadas para comparativa.

---

## Visual: Selector "Año"
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario del modelo.
- **Funcionalidad:** Filtra todo el informe por año seleccionado, permitiendo análisis anuales y comparación interanual cuando se cambian los valores.

---