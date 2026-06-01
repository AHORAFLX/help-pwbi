## Página: CRM.RADIOGRAFIA

## Visual: Distribución de oportunidades por tipo
- **Tipo:** gráfico (distribución: barras o sectores)
- **Qué muestra:** Número de oportunidades agrupadas por tipo de oportunidad.
- **Funcionalidad:** Permite identificar qué tipos de oportunidad concentran el mayor volumen de registros y priorizar el análisis por categoría. Sirve como filtro implícito al seleccionar una categoría para que el resto de visualizaciones de la página se actualicen según el tipo seleccionado.

---

## Visual: Evolución temporal del importe probable (por Año/Mes, estado específico)
- **Tipo:** gráfico temporal (líneas o columnas con jerarquía Año > Mes)
- **Qué muestra:** Evolución mensual y anual del importe probable asociado a oportunidades en el estado específico referido como "estado 4".
- **Funcionalidad:** Analizar tendencias del importe probable en esa fase del ciclo comercial. Facilita la comparación interanual y la detección de estacionalidad o picos mensuales. Incluye interacción por jerarquía de fechas para navegar entre vista anual y detalle mensual.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe estimado de las oportunidades que se encuentran en el estado 4, agregada por periodo (año/mes).
- **Lógica:**
  1. Filtrar oportunidades que estén en el estado identificado como "estado 4".
  2. Agrupar por la jerarquía temporal (Año, Mes).
  3. Sumar el importe probable de las oportunidades filtradas para cada periodo.

---

## Visual: Selector de mes (Nombre del mes)
- **Tipo:** selector (slicer) o eje de desglose mensual
- **Qué muestra:** Lista de meses por su nombre para selección.
- **Funcionalidad:** Filtrar la página por mes natural para centrar el análisis en periodos concretos. Afecta a todos los gráficos temporales y KPI que estén vinculados a la tabla de calendario.

---

## Visual: Total de clientes (indicador)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Conteo total de clientes activos en el conjunto de datos.
- **Funcionalidad:** Indicador de alto nivel para medir la base de clientes. Actúa como referencia para ratios y para validar impactos de segmentaciones aplicadas en la página.

---

## Visual: Oportunidades por tipo y número de plantas asociadas
- **Tipo:** gráfico combinado (barras con medida secundaria) o tabla agregada
- **Qué muestra:** Relación entre el tipo de oportunidad y el número de plantas vinculadas a esas oportunidades.
- **Funcionalidad:** Evaluar si ciertos tipos de oportunidad implican mayor número de plantas (sitios/ubicaciones). Permite priorizar esfuerzos comerciales según la complejidad o alcance geográfico de la oportunidad.

### Cálculo o lógica de la medida
- **Qué expresa:** Recuento de plantas asociadas a las oportunidades, por tipo de oportunidad.
- **Lógica:**
  1. Para cada tipo de oportunidad, identificar las plantas vinculadas.
  2. Contar únicamente los identificadores de planta no nulos para reflejar plantas efectivamente asociadas.
  3. Mostrar el agregado junto al número de oportunidades por tipo.

---

## Visual: Lista de clientes (selección)
- **Tipo:** tabla o selector (lista)
- **Qué muestra:** Listado de clientes disponibles en el conjunto de datos.
- **Funcionalidad:** Permite seleccionar uno o varios clientes para filtrar el resto de visualizaciones y analizar oportunidades, ofertas y métricas asociadas a clientes concretos.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles en el calendario de datos.
- **Funcionalidad:** Filtrar toda la página por ejercicio fiscal o calendario; habilita comparativas por ejercicio y limita los datos temporales al año seleccionado.

---

## Visual: Indicador Year-to-Date (YTD) — control o marcador
- **Tipo:** selector / indicador lógico (YTD)
- **Qué muestra:** Estado Year-to-Date para filtrar o distinguir datos acumulados hasta la fecha actual del año.
- **Funcionalidad:** Activar o desactivar la vista acumulada YTD para comparar rendimiento parcial del año frente a periodos completos.

### Cálculo o lógica de la medida
- **Qué expresa:** Determina si un registro cae dentro del acumulado del año hasta la fecha actual.
- **Lógica:**
  1. Comparar la fecha del registro con la fecha actual.
  2. Incluir registros cuyo año sea el mismo que el año actual y cuya fecha sea menor o igual a la fecha actual.
  3. Al activar YTD, aplicar este filtro a las agregaciones temporales.

---

## Visual: Importe probable total en estado 4 (tarjeta)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total estimado de las oportunidades que se encuentran en el estado 4.
- **Funcionalidad:** Valor agregado de pipeline en la fase identificada como estado 4. Sirve para seguimiento del volumen económico en esa etapa y como referencia rápida para decisiones comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma agregada del importe probable para oportunidades en la fase denominada estado 4.
- **Lógica:**
  1. Filtrar las oportunidades por estado = 4.
  2. Sumar el campo de importe probable de las oportunidades filtradas.
  3. Mostrar el resultado formateado como valor monetario.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer) o lista
- **Qué muestra:** Listado de empresas disponibles en el modelo.
- **Funcionalidad:** Filtrar la página por empresa para segmentar indicadores y analizar oportunidades/ofertas por entidad empresarial.

---

## Visual: Distribución de clientes por provincia
- **Tipo:** gráfico geográfico o tabla agrupada por provincia
- **Qué muestra:** Número o lista de clientes organizados por provincia del cliente.
- **Funcionalidad:** Identificar concentración geográfica de clientes. Soporta decisiones de cobertura comercial y logística, y permite filtrar por provincia para analizar oportunidades asociadas.

---

## Visual: Indicador de número de ofertas registradas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Conteo total de ofertas registradas en el sistema (ofertas no nulas).
- **Funcionalidad:** Medir la actividad comercial en términos de propuestas emitidas. Permite seguimiento de la ejecución comercial y comparar volumen de ofertas entre periodos.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de ofertas existentes (considerando únicamente identificadores de oferta presentes).
- **Lógica:**
  1. Contar los identificadores de oferta que no sean nulos.
  2. Mostrar el total como indicador de actividad de oferta.

---

## Visual: Evolución temporal del número de ofertas (por Año/Mes)
- **Tipo:** gráfico temporal (líneas o columnas con jerarquía Año > Mes)
- **Qué muestra:** Número de ofertas registradas por mes y por año.
- **Funcionalidad:** Analizar la cadencia de emisión de ofertas a lo largo del tiempo, detectar picos de actividad y comparar periodos. Incluye jerarquía temporal para alternar vista anual y detalle mensual.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de ofertas por periodo temporal.
- **Lógica:**
  1. Agrupar ofertas por fecha de oferta en la jerarquía Año > Mes.
  2. Contar el número de registros de oferta en cada periodo.
  3. Representar la serie temporal para facilitar comparativas.

---