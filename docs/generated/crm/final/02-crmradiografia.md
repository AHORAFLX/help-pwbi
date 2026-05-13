## Visual: Distribución por tipo de oportunidad
- **Tipo:** gráfico (distribución / barras)  
- **Qué muestra:** Desglose del número de oportunidades agrupadas por tipo de oportunidad.  
- **Funcionalidad:** Permite identificar qué tipos de oportunidades predominan en el pipeline y actúa como filtro contextual para el resto de visualizaciones al seleccionar uno o varios tipos.

---

## Visual: Evolución temporal del importe probable (año/mes)
- **Tipo:** gráfico temporal (eje Año / Mes)  
- **Qué muestra:** Serie temporal del importe probable asociado a oportunidades en *estado 4*, desglosada por año y mes.  
- **Funcionalidad:** Analizar la tendencia mensual y anual del importe probable de las oportunidades en el estado seleccionado; útil para detectar estacionalidad y puntos de inflexión en la generación de valor esperado.  
### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe probable atribuible a oportunidades clasificadas en el estado 4.  
- **Lógica:**  
  1. Filtrar el conjunto de oportunidades por *estado = 4*.  
  2. Sumar el campo importe probable sobre las oportunidades filtradas.  
  3. Agrupar la suma por jerarquía de fecha (Año → Mes) para mostrar la serie temporal.

---

## Visual: Selector por nombre de mes
- **Tipo:** selector (slicer) / eje de tiempo nominal  
- **Qué muestra:** Lista de meses por nombre para seleccionar el periodo mensual de interés.  
- **Funcionalidad:** Permite filtrar todas las visualizaciones por mes natural (por ejemplo, "marzo"), facilitando comparativas mes a mes y el enfoque en periodos concretos.

---

## Visual: Total de clientes
- **Tipo:** KPI / tarjeta numérica  
- **Qué muestra:** Número total de clientes en el modelo o en el contexto de filtros aplicados.  
- **Funcionalidad:** Indicador de volumen de clientes disponible; sirve como referencia global al analizar penetración comercial o cobertura.  
### Cálculo o lógica de la medida
- **Qué expresa:** Recuento de clientes distintos presentes en el modelo de datos.  
- **Lógica:**  
  1. Contar identificadores únicos de cliente.  
  2. Aplicar los filtros de contexto (empresa, provincia, periodo) para obtener el total en el ámbito seleccionado.

---

## Visual: Plantas por tipo de oportunidad
- **Tipo:** gráfico (barras / columnas)  
- **Qué muestra:** Conteo de plantas asociadas a oportunidades, desglosado por tipo de oportunidad.  
- **Funcionalidad:** Permite evaluar la distribución de infraestructura (plantas) vinculada a cada tipo de oportunidad, útil para análisis de cobertura operativa y priorización por tipo.  
### Cálculo o lógica de la medida
- **Qué expresa:** Número de plantas asociadas a oportunidades (excluye valores nulos).  
- **Lógica:**  
  1. Seleccionar registros de oportunidades con identificación de planta no nula.  
  2. Contar las plantas únicas o no nulas según el contexto requerido.  
  3. Agrupar por tipo de oportunidad.

---

## Visual: Lista de clientes
- **Tipo:** tabla / slicer (lista)  
- **Qué muestra:** Relación de clientes (nombres) presentes en el conjunto de datos.  
- **Funcionalidad:** Permite seleccionar clientes concretos para filtrar el informe y consultar detalle asociado a cada cliente (oportunidades, ofertas, importes).

---

## Visual: Selector por año
- **Tipo:** selector (slicer) / eje temporal anual  
- **Qué muestra:** Años disponibles en el calendario para filtrar las visualizaciones por ejercicio.  
- **Funcionalidad:** Cambiar el ámbito temporal del informe a uno o varios años concretos para análisis anual o comparativo entre ejercicios.

---

## Visual: Indicador YTD (Year To Date)
- **Tipo:** KPI / indicador temporal  
- **Qué muestra:** Valor o marcador que indica que la vista está limitada a Year-To-Date (acumulado desde inicio de año hasta la fecha actual o hasta la fecha de corte).  
- **Funcionalidad:** Aplicar o visualizar el contexto acumulado del año en curso; útil para comparar rendimiento parcial del año frente a objetivos o periodos anteriores.  
### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado desde el inicio del año hasta la fecha seleccionada.  
- **Lógica:**  
  1. Determinar el inicio del año para la fecha de contexto.  
  2. Acumular la métrica objetivo (importe, recuento, etc.) desde esa fecha hasta la fecha final del periodo filtrado.  
  3. Respetar filtros de contexto (cliente, empresa, estado).

---

## Visual: Importe probable total (estado 4)
- **Tipo:** KPI / tarjeta monetaria  
- **Qué muestra:** Suma total del importe probable de las oportunidades que están en *estado 4*.  
- **Funcionalidad:** Indicador principal del valor esperado en el pipeline para las oportunidades en ese estado; sirve para monitorizar el volumen económico potencial sobre el que actuar.  
### Cálculo o lógica de la medida
- **Qué expresa:** Valor monetario acumulado del importe probable para oportunidades en estado 4.  
- **Lógica:**  
  1. Filtrar oportunidades por estado = 4.  
  2. Sumar el importe probable de esas oportunidades.  
  3. Aplicar contexto de filtros (fecha, cliente, empresa) para obtener el importe en el ámbito seleccionado.

---

## Visual: Selector por empresa
- **Tipo:** selector (slicer) / tabla (empresas)  
- **Qué muestra:** Lista de empresas disponibles en el modelo para filtrar el informe.  
- **Funcionalidad:** Permite segmentar el análisis por empresa, útil en entornos multi‑empresa para comparar desempeño y pipeline por compañía.

---

## Visual: Clientes por provincia (y detalle por cliente)
- **Tipo:** mapa o tabla geográfica / matriz  
- **Qué muestra:** Distribución de clientes por provincia, con desglose por cliente dentro de cada provincia.  
- **Funcionalidad:** Visualizar la cobertura geográfica de la base de clientes; localizar concentraciones regionales y permitir filtrado por provincia para analizar oportunidades y ofertas locales.

---

## Visual: Número de ofertas registradas
- **Tipo:** KPI / tarjeta numérica  
- **Qué muestra:** Recuento de ofertas registradas en el sistema (excluyendo valores nulos).  
- **Funcionalidad:** Indicador de actividad comercial en términos de propuestas u ofertas emitidas; sirve para medir el ritmo de generación de oportunidades convertidas en ofertas.  
### Cálculo o lógica de la medida
- **Qué expresa:** Número total de ofertas contabilizadas.  
- **Lógica:**  
  1. Contar registros de ofertas con identificador válido (no nulo).  
  2. Aplicar filtros de contexto (fecha, cliente, estado) si procede.

---

## Visual: Evolución temporal de ofertas (año/mes)
- **Tipo:** gráfico temporal (eje Año / Mes)  
- **Qué muestra:** Serie temporal del número de ofertas creadas, desglosada por año y mes.  
- **Funcionalidad:** Permite analizar la tendencia en la generación de ofertas a lo largo del tiempo, identificar picos de actividad comercial y evaluar estacionalidad.  
### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de ofertas por periodo agrupado (Año → Mes).  
- **Lógica:**  
  1. Contar ofertas por fecha de oferta válida.  
  2. Agrupar el conteo por jerarquía de fecha (Año → Mes).  
  3. Aplicar filtros de contexto para obtener la serie en el ámbito seleccionado.