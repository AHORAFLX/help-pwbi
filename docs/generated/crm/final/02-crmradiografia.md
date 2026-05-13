## Visual: Tipo de oportunidad (filtro categórico)
- **Tipo:** selector (slicer) / gráfico categórico
- **Qué muestra:** Lista de tipos de oportunidad comercial disponibles en el CRM, usada para segmentar el resto del informe.
- **Funcionalidad:** Permite filtrar todas las visualizaciones de la página por *tipo de oportunidad* (por ejemplo: nuevo negocio, renovación, upsell). Es el control principal para comparar indicadores por categoría de oportunidad.

---

## Visual: Evolución temporal de oportunidades (año/mes) — Importe probable por periodo
- **Tipo:** gráfico (líneas/columnas por periodo)
- **Qué muestra:** Serie temporal del importe probable de las oportunidades agrupado por *año* y *mes* de la fecha de oportunidad.
- **Funcionalidad:** Sirve para analizar la tendencia temporal del importe probable asociado a las oportunidades, detectar estacionalidad y comparar periodos año a año. Incluye la jerarquía año→mes para navegación temporal.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del *importe probable* atribuido a oportunidades en el periodo seleccionado.
- **Lógica:**
  1. Filtra oportunidades por la jerarquía de fecha (año y mes).
  2. Agrega el importe probable de cada oportunidad en el periodo.
  3. Presenta el resultado por mes dentro del año seleccionado; permite comparar meses de distintos años si se activa esa vista.

---

## Visual: Selector de mes (nombre de mes)
- **Tipo:** selector (slicer) / eje ordinal
- **Qué muestra:** Lista de nombres de los meses en orden cronológico (enero–diciembre).
- **Funcionalidad:** Permite filtrar la página por mes calendario concreto o establecer el orden del eje de tiempo en las visualizaciones temporales.

---

## Visual: Total de clientes (KPI)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número total de clientes en la base de datos.
- **Funcionalidad:** Indicador rápido del volumen de clientes global; sirve como referencia para tasas de conversión y para normalizar métricas por cliente.

---

## Visual: Número de plantas por tipo de oportunidad
- **Tipo:** gráfico (barras agrupadas)
- **Qué muestra:** Conteo de plantas asociadas a oportunidades, desglosado por tipo de oportunidad.
- **Funcionalidad:** Permite identificar qué tipos de oportunidad implican mayor presencia física (más plantas asociadas), útil para dimensionar recursos operativos y territoriales.

### Cálculo o lógica de la medida
- **Qué expresa:** Cuenta de identificadores de planta excluyendo valores nulos.
- **Lógica:**
  1. Para cada oportunidad, se contabiliza si existe una planta asociada.
  2. Se realiza la suma de plantas por tipo de oportunidad, ignorando registros sin planta (nulos).
  3. Resultado: número efectivo de plantas vinculadas por tipo.

---

## Visual: Lista de clientes (selector)
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Relación de clientes disponibles para filtrar el informe.
- **Funcionalidad:** Permite segmentar datos por cliente concreto, para ver su actividad de oportunidades, ofertas y probable facturación.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario del modelo de datos.
- **Funcionalidad:** Filtra todas las visualizaciones a los datos del año seleccionado, facilitando comparativas anuales y análisis por ejercicio.

---

## Visual: Indicador YTD (Year to Date)
- **Tipo:** KPI / indicador binario
- **Qué muestra:** Estado o acumulado *año a la fecha* según el calendario del informe.
- **Funcionalidad:** Diferencia entre valores acumulados hasta la fecha actual dentro del año y valores totales anuales; se usa para comparar desempeño parcial frente al objetivo anual.

---

## Visual: Importe probable (estado comercial específico) — KPI
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma del importe probable asociado a oportunidades que se encuentran en un estado comercial concreto (denominado aquí "estado 4").
- **Funcionalidad:** Mide la cartera potencial en el estado comercial clave (por ejemplo: propuesta enviada o fase avanzada). Se usa para priorizar seguimiento y para estimación de pipeline.

### Cálculo o lógica de la medida
- **Qué expresa:** Agregado monetario del importe probable filtrado por el estado comercial de interés.
- **Lógica:**
  1. Filtra oportunidades por el estado comercial definido (estado 4).
  2. Suma el importe probable de las oportunidades que cumplen ese criterio.
  3. Presenta el total como cifra única para facilitar la evaluación del pipeline en esa fase.

---

## Visual: Lista de empresas (selector)
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Empresas vinculadas a las oportunidades y clientes.
- **Funcionalidad:** Permite filtrar el informe por empresa emisora o cliente corporativo, útil para análisis por cuenta o grupo empresarial.

---

## Visual: Mapa o tabla por provincia y cliente
- **Tipo:** gráfico (mapa o tabla matriz)
- **Qué muestra:** Desglose de clientes por provincia, listando clientes dentro de cada provincia.
- **Funcionalidad:** Facilita el análisis geográfico de la cartera de clientes y la identificación de densidad y concentración regional. Sirve para priorizar acciones comerciales por zona.

---

## Visual: Indicador YTD (segundo control)
- **Tipo:** selector (slicer) / control booleano
- **Qué muestra:** Alternativa para activar/desactivar la vista *YTD* en el resto de visualizaciones.
- **Funcionalidad:** Activa el cálculo y visualización *año a la fecha* en los gráficos y KPI que soportan este modo; permite comparar acumulados parciales frente a totales de periodo.

---

## Visual: Conteo de ofertas totales (KPI)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número total de ofertas registradas en el módulo de ofertas y oportunidades.
- **Funcionalidad:** Indica la actividad comercial en términos de propuestas emitidas; se utiliza para seguimiento de volumen de propuestas y conversión.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de registros de oferta no nulos.
- **Lógica:**
  1. Cuenta las ofertas registradas (excluye identificadores nulos).
  2. Presenta el resultado como total acumulado en el contexto de filtros aplicados (cliente, año, tipo de oportunidad).

---

## Visual: Evolución temporal de ofertas (año/mes) — número de ofertas por periodo
- **Tipo:** gráfico (líneas/columnas por periodo)
- **Qué muestra:** Serie temporal del número de ofertas emitidas, agrupada por año y mes de la fecha de oferta.
- **Funcionalidad:** Permite analizar la cadencia de emisión de ofertas a lo largo del tiempo, detectar picos de actividad comercial y comparar periodos para medir estacionalidad o campañas comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de ofertas por mes dentro de cada año.
- **Lógica:**
  1. Agrupa ofertas por la jerarquía de fecha (año y mes).
  2. Cuenta las ofertas por periodo.
  3. Muestra la serie temporal para análisis de tendencia.

---