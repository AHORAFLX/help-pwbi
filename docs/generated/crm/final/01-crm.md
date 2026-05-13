### Resumen
Esta página presenta el seguimiento de oportunidades gestionadas desde el CRM y su impacto en clientes y ventas. Agrupa indicadores de importe ganado, evolución temporal (mes/año/YTD), estado y tipo de oportunidad, y métricas de clientes activos y crecimiento. Los elementos permiten analizar rendimiento por cliente, empresa, periodo y probabilidad de cierre.

---

## Visual: Importes ganados por cliente
- **Tipo:** gráfico (tabla/matriz)
- **Qué muestra:** *Listado de clientes* con el **importe total ganado** atribuido a cada cliente desde el CRM.
- **Funcionalidad:** Permite identificar los clientes con mayor importe ganado. Seleccionar una fila filtra el resto de visualizaciones (interacciones cruzadas) para centrar el análisis en ese cliente.

---

## Visual: Operaciones ganadas por mes
- **Tipo:** gráfico (columna/serie temporal)
- **Qué muestra:** Número de **operaciones ganadas** desglosadas por *mes (nombre)* a lo largo del periodo seleccionado.
- **Funcionalidad:** Facilita analizar la estacionalidad y detectar meses con picos o caídas en cierres. Puede usarse junto a filtros de año y YTD para comparar periodos.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de **empresas** para filtrar el resto de visualizaciones por empresa.
- **Funcionalidad:** Al seleccionar una o varias empresas, todas las métricas y gráficas del informe se actualizan para mostrar sólo los datos correspondientes a esas empresas.

---

## Visual: Comparativa importe ganado — Año anterior vs Año actual
- **Tipo:** KPI (comparativo)
- **Qué muestra:** **Importe ganado** del año actual frente al importe ganado del **año anterior**, mostrando la diferencia o variación.
- **Funcionalidad:** Evaluar la evolución interanual del importe ganado. Sirve para medir crecimiento o contracción anual y para fijar objetivos de seguimiento.

### Cálculo o lógica de la medida
- **Qué expresa:** Variación del importe ganado entre el año actual y el año anterior.
- **Lógica:**
  1. Sumar importes de oportunidades marcadas como ganadas para el año en curso.
  2. Sumar importes de oportunidades ganadas para el año anterior.
  3. Calcular la diferencia absoluta y el porcentaje de variación respecto al año anterior.

---

## Visual: Filtro Year-to-date (YTD)
- **Tipo:** selector (slicer)
- **Qué muestra:** Estado de filtro *Year-to-date* para aplicar acumulados desde el inicio del año hasta la fecha actual.
- **Funcionalidad:** Activar/desactivar YTD para que las métricas muestren acumulado anual hasta la fecha en curso o el periodo completo según el rango de fechas seleccionado.

### Cálculo o lógica del concepto YTD
- **Qué expresa:** Acumulado de métricas desde el 1 de enero del año seleccionado hasta la fecha final del contexto.
- **Lógica:**
  1. Tomar todas las fechas desde el inicio del año (1 de enero) hasta la fecha de corte.
  2. Agregar los importes/contadores sobre ese rango temporal.
  3. Aplicar los mismos filtros de entidad (empresa, cliente, estado) que estén activos.

---

## Visual: Oportunidades por estado (cantidad)
- **Tipo:** gráfico (barra)
- **Qué muestra:** Conteo de **oportunidades** agrupadas por *estado* (ej. abierto, en negociación, ganado, perdido).
- **Funcionalidad:** Permite ver la distribución de oportunidades según su estado y priorizar acciones operativas. Al clicar un estado, filtra el resto del informe para analizar sólo ese subconjunto.

---

## Visual: Clientes activos — periodo pasado
- **Tipo:** KPI
- **Qué muestra:** Número de **clientes activos** en el periodo pasado (referencia al periodo previo seleccionado).
- **Funcionalidad:** Comparar con clientes activos actuales para medir retención y churn. Puede usarse junto al indicador de crecimiento de clientes.

---

## Visual: Distribución por tipo de oportunidad
- **Tipo:** gráfico (torta/barra)
- **Qué muestra:** Proporción o volumen de **oportunidades** por *tipo de oportunidad* (por ejemplo: nueva venta, renovación, upsell).
- **Funcionalidad:** Identificar qué tipos de oportunidad aportan más volumen y orientar la estrategia comercial según el mix de oportunidades.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de **años** disponibles en los datos del calendario para filtrar todas las métricas por año.
- **Funcionalidad:** Cambiar el año de análisis para comparar periodos, activar comparativas interanuales y controlar el alcance temporal de YTD y demás visualizaciones.

---

## Visual: Indicador YTD (estado activado)
- **Tipo:** KPI
- **Qué muestra:** Indicador que refleja si el contexto actual está aplicando el filtro **YTD** y, cuando procede, el valor agregado correspondiente en modo YTD.
- **Funcionalidad:** Proporciona retroalimentación rápida sobre si las métricas mostradas son acumulados YTD y el valor resultante (por ejemplo, importe ganado YTD).

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** listado desplegable de **clientes** para filtrar visualizaciones por cliente.
- **Funcionalidad:** Permite seleccionar uno o varios clientes como contexto de análisis; más específico que la tabla de importes, orientado a filtrar el resto de la página.

---

## Visual: Selector de mes (nombre)
- **Tipo:** selector (slicer)
- **Qué muestra:** *Meses por nombre* para filtrar las visualizaciones por mes calendario.
- **Funcionalidad:** Utilizar para aislar meses concretos y comparar rendimiento mensual. Compatible con el selector de año para análisis por mes-año.

---

## Visual: Clientes activos — periodo actual
- **Tipo:** KPI
- **Qué muestra:** Número de **clientes activos** en el *periodo actual* seleccionado.
- **Funcionalidad:** Medir la base activa actual y, junto con el indicador del periodo pasado, calcular crecimiento o pérdida de clientes.

---

## Visual: Importe de oferta vs importe ganado
- **Tipo:** gráfico (barra apilada/columna comparativa)
- **Qué muestra:** Comparación entre **importe ofertado** y **importe efectivamente ganado**, permitiendo ver la conversión económica de ofertas a cierres.
- **Funcionalidad:** Evaluar la tasa de conversión económica de las ofertas y detectar desviaciones entre volumen ofertado y volumen materializado.

---

## Visual: Crecimiento de clientes
- **Tipo:** KPI (o gráfico de tendencia)
- **Qué muestra:** **Tasa o valor de crecimiento** de la base de clientes en el periodo seleccionado (puede mostrar porcentaje o variación absoluta).
- **Funcionalidad:** Monitorizar la evolución de la cartera de clientes para medir eficacia comercial y estrategia de retención.

### Cálculo o lógica del crecimiento de clientes
- **Qué expresa:** Incremento o decremento en número de clientes entre dos periodos comparables.
- **Lógica:**
  1. Contar clientes activos en el periodo actual.
  2. Contar clientes activos en el periodo de comparación (ej. periodo anterior o año anterior).
  3. Calcular diferencia absoluta y porcentaje respecto al periodo de comparación.

---

## Visual: Importe ganado por tipo de oportunidad
- **Tipo:** gráfico (barra/columna)
- **Qué muestra:** **Importe ganado** desglosado por *tipo de oportunidad*.
- **Funcionalidad:** Identificar qué tipos generan más facturación y orientar recursos comerciales hacia los tipos más rentables.

---

## Visual: Importe probable (no ganado/perdido) vs importe con probabilidad >50%
- **Tipo:** gráfico (columna comparativa / embudo)
- **Qué muestra:** 
  - **Importe de oportunidades probables** que aún no están ganadas ni perdidas.
  - **Importe de oportunidades con probabilidad de cierre mayor al 50%**, indicativo de calidad del pipeline.
- **Funcionalidad:** Valorar la salud del pipeline: diferencia entre lo que es simplemente probabilístico y lo que tiene alta probabilidad de concretarse. Ayuda a priorizar seguimientos comerciales.

### Cálculo o lógica del filtro de probabilidad >50%
- **Qué expresa:** Volumen en importe de oportunidades cuya probabilidad de cierre supera el 50%, frente a las oportunidades en estado intermedio.
- **Lógica:**
  1. Filtrar oportunidades que no están marcadas como ganadas ni perdidas.
  2. Acumular importe de esas oportunidades (importe probable).
  3. Separar las oportunidades cuya *probabilidad de cierre* es mayor al 50% y sumar su importe.
  4. Mostrar ambas series para comparar tamaño del pipeline probable y su porción de alta probabilidad.

---

Nota: Las visualizaciones interactúan entre sí mediante filtros de cliente, empresa, año, mes y estado. Activar o desactivar YTD y seleccionar año/mes modifica los acumulados y comparativas presentadas en los KPIs y gráficos.