## Página: CRM.OPORTUNIDADES

Esta página ofrece una vista operativa de las oportunidades comerciales: volumen, estado por fases, importes probables, tasa de éxito y segmentación por cliente y empresa. Las visualizaciones permiten filtrar por año y mes, analizar el embudo comercial y monitorizar indicadores clave (número de operaciones, importes y tiempos).

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite elegir el año calendario para filtrar todas las visualizaciones de la página.
- **Funcionalidad:** Filtra el conjunto de datos por año elegido, actualizando importes, conteos y series temporales a los registros del año seleccionado.

---

## Visual: Importe de operaciones ganadas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total asociado a las oportunidades marcadas como ganadas en el contexto de filtro activo (por ejemplo, año seleccionado).
- **Funcionalidad:** Mide el valor económico materializado por operaciones cerradas con éxito; se utiliza para comparar con objetivos y para calcular ratios de conversión en valor.

### Cálculo o lógica de la medida
- **Qué expresa:** Valor monetario sumado de las oportunidades con resultado "ganada".
- **Lógica:** Sumar los importes de oportunidades cuyo estado es "ganada", respetando el contexto de filtros (año, cliente, empresa, etc.).

---

## Visual: Número de operaciones ganadas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número de oportunidades con resultado "ganada" en el contexto seleccionado.
- **Funcionalidad:** Indicador de volumen de cierres exitosos; sirve para medir productividad comercial y comparar periodos.

### Cálculo o lógica de la medida
- **Qué expresa:** Cuenta de oportunidades con estado "ganada".
- **Lógica:** Contar identificadores únicos de oportunidad cuyo estado final sea "ganada" y que cumplan los filtros aplicados.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas para filtrar las oportunidades por empresa propietaria o cliente corporativo.
- **Funcionalidad:** Permite focalizar el análisis en una o varias empresas, actualizando todos los KPIs y gráficos a la selección.

---

## Visual: Total de oportunidades (conteo)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número total de oportunidades registradas en el conjunto de datos y según filtros aplicados.
- **Funcionalidad:** Indicador de actividad comercial global; sirve como denominador para ratios y para analizar carga de trabajo.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de oportunidades válidas.
- **Lógica:** Contar registros de oportunidad no nulos dentro del contexto de filtros.

---

## Visual: Número de operaciones perdidas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Count de oportunidades que finalizaron como perdidas según el contexto de filtro.
- **Funcionalidad:** Permite monitorizar las salidas negativas del embudo y analizar causas junto con el equipo comercial.

---

## Visual: Número de operaciones en negociación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Conteo de oportunidades actualmente en fase de negociación.
- **Funcionalidad:** Indica volumen en la fase avanzada del embudo que tiene alta probabilidad de cierre; útil para previsiones.

---

## Visual: Importe de operaciones ganadas (desglose)
- **Tipo:** gráfico (barra o tarjeta por categoría)
- **Qué muestra:** Distribución del importe de operaciones ganadas por dimensión relevante (por ejemplo, por mes o por tipo de oportunidad).
- **Funcionalidad:** Identifica fuentes de ingresos ganados por segmentos temporales o por tipo, facilitando la priorización comercial.

---

## Visual: Selector YTD (Año a fecha)
- **Tipo:** selector / indicador
- **Qué muestra:** Activa el cálculo acumulado año a la fecha para importes y contadores.
- **Funcionalidad:** Permite comparar valores acumulados hasta la fecha actual frente al total del periodo completo.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado desde inicio de año hasta la fecha actual.
- **Lógica:** Incluir registros cuya fecha esté entre el 1 de enero del año seleccionado y la fecha actual.

---

## Visual: Importe probable total
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma del importe probable de todas las oportunidades abiertas en el contexto de filtros.
- **Funcionalidad:** Estimación de pipeline en valor monetario que ayuda a la previsión de facturación potencial.

### Cálculo o lógica de la medida
- **Qué expresa:** Valor potencial del pipeline.
- **Lógica:** Sumar el campo de importe estimado/probable para todas las oportunidades en el ámbito de los filtros.

---

## Visual: Selector de tipo de oportunidad
- **Tipo:** selector (slicer) / leyenda
- **Qué muestra:** Tipos o categorías de oportunidad (por ejemplo: nueva venta, renovación, ampliación).
- **Funcionalidad:** Filtra y segmenta las visualizaciones para comparar comportamiento y valor por tipo de oportunidad.

---

## Visual: Importe de operaciones perdidas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total asociado a oportunidades perdidas en el contexto de filtro.
- **Funcionalidad:** Permite cuantificar la pérdida de valor potencial y analizar impacto económico de oportunidades no materializadas.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de clientes para filtrar oportunidades por cliente concreto.
- **Funcionalidad:** Permite analizar pipeline y resultados por cliente, detectando clientes con mayor volumen o riesgo.

---

## Visual: Eje por mes (serie temporal)
- **Tipo:** gráfico (línea / columnas)
- **Qué muestra:** Evolución mensual de un indicador (importes, número de operaciones o ambos) usando el nombre de mes como eje.
- **Funcionalidad:** Permite visualizar tendencias estacionales y comparar meses dentro del año seleccionado.

---

## Visual: Número de operaciones en análisis
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Conteo de oportunidades en fase de análisis o calificación inicial.
- **Funcionalidad:** Mide la entrada al embudo comercial y permite estimar el flujo futuro de oportunidades.

---

## Visual: Porcentaje de operaciones ganadas
- **Tipo:** KPI / tarjeta / porcentaje
- **Qué muestra:** Ratio de oportunidades ganadas sobre el total de oportunidades evaluadas en el contexto.
- **Funcionalidad:** Indicador de eficacia comercial; se usa para monitorizar la tasa de conversión del embudo.

### Cálculo o lógica de la medida
- **Qué expresa:** Proporción de cierres exitosos.
- **Lógica:**
  1. Contar oportunidades ganadas.
  2. Dividir entre el total de oportunidades (o el total de oportunidades con resultado), y multiplicar por 100 para obtener porcentaje.
  3. Respetar contexto de filtros (fecha, cliente, empresa, etc.).

---

## Visual: Operaciones en fase de presupuesto
- **Tipo:** KPI / tarjeta o gráfico por fase
- **Qué muestra:** Conteo o importe de oportunidades en la fase denominada "presupuesto".
- **Funcionalidad:** Indica carga en la fase de oferta formal; útil para priorizar recursos de preparación de propuestas.

---

## Visual: Operaciones en fase de cualificación
- **Tipo:** KPI / tarjeta o gráfico por fase
- **Qué muestra:** Conteo o importe de oportunidades en fase de cualificación inicial.
- **Funcionalidad:** Permite ver la efectividad del proceso de filtrado de oportunidades y detectar sobrecarga en etapas tempranas.

---

## Visual: Número de operaciones ganadas (repetido / desglose)
- **Tipo:** gráfico / tabla o tarjeta
- **Qué muestra:** Otra visualización del conteo de operaciones ganadas, posiblemente desglosada por dimensión adicional.
- **Funcionalidad:** Proporciona la misma métrica en distinto formato para facilitar comparaciones cruzadas (por ejemplo, por comercial o por segmento).

---

## Visual: Operaciones en análisis (desglose)
- **Tipo:** gráfico (barra / tabla)
- **Qué muestra:** Distribución de oportunidades en fase de análisis por dimensiones como cliente, empresa o mes.
- **Funcionalidad:** Facilita identificar dónde se concentran las oportunidades iniciales y evaluar la calidad del pipeline.

---

## Visual: Número de operaciones en presupuesto (desglose)
- **Tipo:** gráfico (barra / tabla)
- **Qué muestra:** Conteo de oportunidades en etapa de presupuesto por dimensión (por ejemplo, por cliente o tipo).
- **Funcionalidad:** Permite priorizar presentaciones y estimar volumen de trabajo del equipo de presupuestos.

---

## Visual: Tipo de oportunidad vs Importe probable en estado avanzado
- **Tipo:** gráfico (barra apilada o columnas)
- **Qué muestra:** Comparativa del importe probable segmentado por tipo de oportunidad y por estado específico (estado 4: etapa avanzada).
- **Funcionalidad:** Identifica qué tipos de oportunidad generan mayor importe en fases avanzadas, ayudando a focalizar esfuerzos comerciales.

---

## Visual: Número de operaciones en cualificación (desglose)
- **Tipo:** gráfico (barra / tabla)
- **Qué muestra:** Conteo de oportunidades en fase de cualificación por dimensiones relevantes.
- **Funcionalidad:** Ayuda a medir la efectividad de la captación y el proceso de priorización de leads.

---

## Visual: Porcentaje de operaciones perdidas
- **Tipo:** KPI / tarjeta / porcentaje
- **Qué muestra:** Ratio de oportunidades que se han perdido respecto al total.
- **Funcionalidad:** Indicador de riesgo y eficiencia comercial; complementa la métrica de operaciones ganadas para entender el balance del embudo.

### Cálculo o lógica de la medida
- **Qué expresa:** Proporción de oportunidades que acabaron en pérdida.
- **Lógica:**
  1. Contar oportunidades con resultado "perdida".
  2. Dividir entre el total de oportunidades relevantes y multiplicar por 100.
  3. Aplicar contexto de filtros.

---

## Visual: Selector año (segunda aparición)
- **Tipo:** selector (slicer)
- **Qué muestra:** Otra instancia del selector de año para facilitar el filtrado desde distintas zonas del informe.
- **Funcionalidad:** Permite cambiar el año sin desplazarse, manteniendo la consistencia en el filtrado de la página.

---

## Visual: Media de días hasta ganar una oportunidad
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Promedio de días transcurridos desde la apertura de la oportunidad hasta su cierre como ganada.
- **Funcionalidad:** Mide la duración media del ciclo de venta para oportunidades exitosas; útil para mejorar procesos y estimar tiempos de cierre.

### Cálculo o lógica de la medida
- **Qué expresa:** Días promedio de ciclo para oportunidades ganadas.
- **Lógica:**
  1. Para cada oportunidad ganada, calcular diferencia entre fecha de cierre y fecha de creación.
  2. Calcular la media aritmética de esas diferencias dentro del contexto de filtros.

---

## Visual: Operaciones en negociación (desglose)
- **Tipo:** gráfico (barra / tabla)
- **Qué muestra:** Detalle de oportunidades en fase de negociación por dimensiones (cliente, mes, tipo).
- **Funcionalidad:** Proporciona visibilidad del pipeline en la fase con mayor probabilidad de conversión, útil para priorizar seguimientos.

---

## Visual: Importe probable por tipo de oportunidad (pipeline por tipo)
- **Tipo:** gráfico (columnas apiladas / treemap)
- **Qué muestra:** Distribución del importe probable entre los distintos tipos de oportunidad.
- **Funcionalidad:** Visualiza la composición del pipeline por tipo, ayudando a detectar en qué tipos hay mayor valor latente y dónde enfocar recursos.

---

## Visual: Número de operaciones en cualificación (contador)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Conteo simple de oportunidades en la fase de cualificación.
- **Funcionalidad:** Medida rápida del volumen de leads en proceso de evaluación.

---

## Visual: Porcentaje de operaciones perdidas (segunda aparición)
- **Tipo:** KPI / tarjeta / porcentaje
- **Qué muestra:** Alternativa de la misma métrica de pérdida, posiblemente en otro contexto o formato.
- **Funcionalidad:** Refuerza el seguimiento de tasa de pérdida desde distintos ángulos del informe.

---

## Visual: Selector de año (tercera aparición)
- **Tipo:** selector (slicer)
- **Qué muestra:** Tercera instancia del selector de año para accesibilidad dentro de la página.
- **Funcionalidad:** Permite cambiar el periodo de análisis desde múltiples ubicaciones del lienzo.

---

## Visual: Media de días para ganar oportunidad (segunda instancia)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Repetición del indicador de tiempo medio hasta cierre positivo.
- **Funcionalidad:** Facilita la comparación temporal o por segmentos sin necesidad de cambiar de página.

---

Notas generales de uso
- Los selectores de año, cliente y empresa actúan como filtros globales que afectan a todas las visualizaciones.
- Los KPIs (conteos, importes, porcentajes y medias) están pensados para ofrecer una visión rápida del estado del pipeline; los gráficos por mes o por tipo permiten el análisis detallado y la segmentación.
- Las medidas de porcentaje y acumulados (YTD) se deben interpretar siempre en el contexto de los filtros aplicados (año, cliente, empresa, tipo).