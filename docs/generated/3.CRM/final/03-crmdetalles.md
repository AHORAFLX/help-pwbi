## Página: CRM.DETALLES

### Visual: Selector período - Año hasta la fecha (YTD) (instancia 1)
- **Tipo:** selector (slicer) / filtro temporal
- **Qué muestra:** Permite seleccionar el año y aplicar una lógica "Year To Date" para restringir los datos al periodo transcurrido del año seleccionado.
- **Funcionalidad:**  
  - Filtra todas las visualizaciones de la página al año y al periodo acumulado hasta la fecha dentro de ese año.  
  - Se utiliza para comparar desempeño acumulado en el año en curso frente a otros años o para ver sólo los datos YTD.

---

### Visual: Filtro por tipo de oportunidad
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de tipos de oportunidad disponibles en el CRM (por ejemplo, venta directa, renovación, upsell).
- **Funcionalidad:**  
  - Permite segmentar el informe por la naturaleza de la oportunidad.  
  - Al seleccionar uno o varios tipos, las gráficas y KPIs se actualizan para mostrar sólo las oportunidades de esos tipos.

---

### Visual: Selector período - Año hasta la fecha (YTD) (instancia 2)
- **Tipo:** selector (slicer) / filtro temporal
- **Qué muestra:** Igual que la otra instancia del selector YTD: controla la visualización a nivel año y año hasta la fecha.
- **Funcionalidad:**  
  - Ofrece un punto de control adicional para sincronizar filtros en la página.  
  - Puede estar ubicado en una zona distinta del informe para accesibilidad rápida sin cambiar el contexto.

---

### Visual: Filtro por cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Relación de clientes registrados en el sistema.
- **Funcionalidad:**  
  - Permite filtrar todas las visualizaciones por uno o varios clientes.  
  - Útil para análisis por cuenta, revisión de pipeline por cliente o para preparar presentaciones enfocadas en un cliente concreto.

---

### Visual: Serie temporal mensual — Importe probable y oportunidades ganadas (con filtros)
- **Tipo:** gráfico combinado (serie temporal por mes)
- **Qué muestra:** Evolución mensual de métricas clave: importe probable (suma) y número de oportunidades cerradas/ganadas, desagregado por año y mes. Incluye contexto por tipo de oportunidad, estado, cliente y responsable.
- **Funcionalidad:**  
  - Analizar la tendencia mensual del importe probable frente a las operaciones ganadas.  
  - Permite comparar años y ver estacionalidad mensual.  
  - Los filtros aplicables (tipo de oportunidad, estado, cliente, empleado) refinan la serie temporal para análisis por segmento o responsable.

### Cálculo o lógica de la medida
- **Qué expresa:**  
  - *Importe probable (suma):* suma de los importes asociados a las oportunidades consideradas como "probables".  
  - *Oportunidades ganadas:* conteo de oportunidades cuyo estado es "ganada".  
  - *Probabilidad de éxito:* valor numérico asociado a cada oportunidad que representa la probabilidad de cierre y que puede usarse para ponderar importes.
- **Lógica:**  
  1. Se agrupan los registros por año y mes calendárico.  
  2. Para cada mes se calcula la suma de los importes probables de las oportunidades incluidas por filtros.  
  3. Se cuenta el número de oportunidades con estado de cierre positivo para obtener las oportunidades ganadas por mes.  
  4. La probabilidad de éxito puede utilizarse como factor de ponderación para estimar importe esperado (importe probable × probabilidad), si el análisis lo requiere.

---

### Visual: Series mensuales — Oportunidades ganadas y suma de importe probable (sin filtros)
- **Tipo:** gráfico de columnas/área por mes
- **Qué muestra:** Representación mensual del número de oportunidades ganadas y la suma de importe probable a nivel de mes y año, sin filtros adicionales activos.
- **Funcionalidad:**  
  - Proporciona una visión global del rendimiento mensual del pipeline cerrado.  
  - Sirve para identificar meses con mayor cierre de ventas y comparar la magnitud económica (importe) de esos cierres.

### Cálculo o lógica de la medida
- **Qué expresa:**  
  - *Suma de importe probable:* valor agregado por mes de los importes asignados a oportunidades.  
  - *Oportunidades ganadas:* total de cierres exitosos contabilizados.
- **Lógica:**  
  1. Agregación mensual de importes para todas las oportunidades.  
  2. Conteo de oportunidades que cumplen la condición de ganadas.  
  3. Presentación temporal por mes y año para facilitar comparación interanual.

---

### Visual: Filtro por empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas (entidades comerciales) vinculadas a las oportunidades.
- **Funcionalidad:**  
  - Permite segmentar el análisis por empresa matriz o entidad comercial.  
  - Al seleccionar una empresa, los KPIs y gráficos se recalculan para mostrar sólo los datos de esa empresa.

---

### Visual: Selector por mes
- **Tipo:** selector (slicer)
- **Qué muestra:** Desplegable o lista de meses del calendario.
- **Funcionalidad:**  
  - Permite filtrar las visualizaciones por mes concreto o rango de meses.  
  - Útil para análisis puntual de períodos mensuales sin cambiar el año.

---

### Visual: Gráfico combinado — Evolución por mes con detalle por cliente y responsable
- **Tipo:** gráfico combinado (línea/columna) por mes
- **Qué muestra:** Evolución mensual del importe probable y la actividad de oportunidades, con posibilidad de desagregar por cliente y por empleado responsable.
- **Funcionalidad:**  
  - Permite identificar qué clientes o qué responsables concentran el importe probable y las oportunidades activas por mes.  
  - Facilita el análisis del rendimiento por responsable y la asignación de cartera por cliente.

### Cálculo o lógica de la medida
- **Qué expresa:**  
  - *Importe probable agregado por mes y por dimensión seleccionada (cliente/empleado).*  
  - *Oportunidades ganadas desagregadas por las mismas dimensiones.*
- **Lógica:**  
  1. Aplicar los filtros de cliente y empleado según la selección.  
  2. Agregar importes y contar oportunidades ganadas por combinación mes–dimensión.  
  3. Visualizar series mensuales comparables por dimensión seleccionada.

---

### Visual: Selector por año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles en el calendario del informe.
- **Funcionalidad:**  
  - Filtra todas las visualizaciones de la página por el año seleccionado.  
  - Permite comparar años distintos activando uno o varios años simultáneamente.

---

### Visual: Filtro por cliente (instancia adicional) / Segmentador rápido
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes (segunda instancia del filtro de cliente).
- **Funcionalidad:**  
  - Proporciona una entrada rápida adicional para filtrar por cliente sin desplazarse por la página.  
  - Sincroniza con otros filtros de cliente para mantener coherencia en el análisis.

---