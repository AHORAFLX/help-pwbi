---

## Visual: Comparativa de ventas por artículo
- **Tipo:** gráfico
- **Qué muestra:** Comparación de *importe facturado* y *unidades vendidas* por artículo, permitiendo identificar artículos con mayor aportación en ventas.
- **Funcionalidad:** Permite ordenar y filtrar para detectar artículos top, realizar análisis de contribución y segmentar por cliente, familia o periodo mediante el cruce con otros filtros del informe.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *provincias* disponibles en el conjunto de datos.
- **Funcionalidad:** Filtra todo el informe por la provincia seleccionada, útil para análisis geográfico y comparativas regionales.

---

## Visual: Ventas por subfamilia (Familia nivel 2)
- **Tipo:** gráfico
- **Qué muestra:** *Importe facturado* y *cantidad vendida* agregados por subfamilia de artículo (familia nivel 2).
- **Funcionalidad:** Permite identificar subfamilias con mejor rendimiento. El visual incorpora un filtro aplicado que limita el alcance (por ejemplo, a un segmento o periodo concreto), por lo que los resultados reflejan ese ámbito restringido.

---

## Visual: Total de artículos en catálogo
- **Tipo:** KPI
- **Qué muestra:** Número total de *artículos presentes en el catálogo*.
- **Funcionalidad:** Indicador de tamaño de catálogo que sirve como referencia para métricas relativas (por ejemplo, penetración de venta por artículo).

### Cálculo o lógica de la medida
- **Qué expresa:** Cuenta de artículos distintos en el catálogo.
- **Lógica:**
  1. Considera el catálogo vigente según filtros aplicados (empresa, planta, periodo, etc.).
  2. Realiza un conteo de artículos distintos.
  3. Devuelve el total como KPI.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *plantas* o centros de producción/distribución.
- **Funcionalidad:** Filtra el informe por planta para análisis por centro operativo o logístico.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el periodo analizado.
- **Funcionalidad:** Permite seleccionar el año para el que se muestran las métricas del informe; afecta a KPIs de año actual/ anterior y a series temporales.

---

## Visual: Selector de tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de factura (por ejemplo, factura ordinaria, rectificativa, proforma según catálogo de datos).
- **Funcionalidad:** Filtra datos por tipo de documento para aislar ventas facturadas, rectificadas o no facturadas, y evaluar su impacto en la facturación.

---

## Visual: Ventas por artículo (detalle)
- **Tipo:** gráfico / tabla
- **Qué muestra:** *Importe facturado* y *cantidad vendida* por artículo individual, mostrando detalle fino del rendimiento por referencia.
- **Funcionalidad:** Uso para análisis de cartera de producto, detección de outliers y para drill-through a ficha de artículo. Contiene un filtro aplicado que restringe el conjunto mostrado (por ejemplo, top N o segmento seleccionado).

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *representantes comerciales*.
- **Funcionalidad:** Filtra el informe por representante para evaluar rendimiento individual y comisiones asociadas.

---

## Visual: Selector de mes por nombre
- **Tipo:** selector (slicer) / eje temporal
- **Qué muestra:** Meses del año por nombre (enero, febrero, ...).
- **Funcionalidad:** Permite seleccionar o visualizar por mes para análisis estacional y comparativas mensuales. En gráficas temporales sirve como eje o agrupador.

---

## Visual: Matriz de familias y subfamilias
- **Tipo:** matriz / tabla jerárquica
- **Qué muestra:** Desglose jerárquico por *familia nivel 1* y *familia nivel 2*, con agregados de *importe facturado* y *cantidad vendida*, y posibilidad de relacionarlo con clientes y artículos.
- **Funcionalidad:** Facilita el análisis multinivel (del grupo de producto a la subfamilia), permite expandir/contraer niveles y filtrar por cliente o artículo para ver la contribución por segmento.

---

## Visual: Facturación del año actual
- **Tipo:** KPI
- **Qué muestra:** Total de *facturación* acumulada correspondiente al año en curso.
- **Funcionalidad:** Indicador clave para medir el rendimiento anual en curso y compararlo con objetivos o periodos anteriores.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importe facturado para el año seleccionado como “año actual”.
- **Lógica:**
  1. Filtra las ventas por el año en curso (según selector de año o lógica de calendario).
  2. Suma el importe facturado de las facturas válidas.
  3. Devuelve el total acumulado como KPI.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o unidades legales incluidas en el modelo.
- **Funcionalidad:** Cambia el contexto del informe por empresa, útil en entornos multiempresa para comparar resultados entre sociedades.

---

## Visual: Indicador Year-To-Date (YTD)
- **Tipo:** selector / indicador
- **Qué muestra:** Activación o estado de cálculo *acumulado año a la fecha* (YTD).
- **Funcionalidad:** Al activar YTD, las métricas temporales del informe se muestran acumuladas desde el inicio del año hasta la fecha seleccionada. Actúa como conmutador para ver flujos acumulados vs. periodos completos.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado de métricas desde inicio de año hasta la fecha de referencia.
- **Lógica:**
  1. Determina la fecha de corte (hoy o fecha seleccionada).
  2. Acumula los importes desde el 1 de enero del año en curso hasta esa fecha.
  3. Devuelve el valor acumulado para visualización YTD.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *clientes*.
- **Funcionalidad:** Filtra las métricas por cliente seleccionado para análisis de cartera, concentración de ventas y desviaciones por cliente.

---

## Visual: Número de familias (nivel 2)
- **Tipo:** KPI
- **Qué muestra:** Número de *familias de producto de nivel 2* diferentes presentes en los datos filtrados.
- **Funcionalidad:** Indicador de diversidad de subfamilias comercializadas en el periodo o contexto seleccionado.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de subfamilias distintas.
- **Lógica:**
  1. Aplica los filtros contextuales (empresa, periodo, planta, etc.).
  2. Cuenta las subfamilias de producto distintas.
  3. Muestra el total como KPI.

---

## Visual: Número de familias (nivel 1)
- **Tipo:** KPI
- **Qué muestra:** Número de *familias de producto de nivel 1* distintas.
- **Funcionalidad:** Indicador de la amplitud de categorías principales en la oferta comercial.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de familias de primer nivel distintas.
- **Lógica:**
  1. Aplica filtros contextuales.
  2. Cuenta familias nivel 1 distintas.
  3. Presenta el total como indicador.

---

## Visual: Facturación del año anterior
- **Tipo:** KPI
- **Qué muestra:** Total de *facturación* correspondiente al año anterior al seleccionado.
- **Funcionalidad:** Proporciona referencia histórica inmediata para comparar evolución interanual frente a la facturación del año actual.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de importe facturado del año anterior.
- **Lógica:**
  1. Determina el año de referencia anterior al seleccionado.
  2. Suma los importes facturados en ese año.
  3. Devuelve el total para comparación interanual.

---

## Visual: Ventas por familia (nivel 1)
- **Tipo:** gráfico
- **Qué muestra:** *Importe facturado* y *cantidad vendida* agregados por familia de producto de primer nivel.
- **Funcionalidad:** Permite comparar el rendimiento entre categorías principales, detectar familias con mayor participación y orientar decisiones de surtido o promoción.

---

## Visual: Filtro de facturación (estado facturada)
- **Tipo:** selector (slicer)
- **Qué muestra:** Estado de facturación de las operaciones (por ejemplo, *facturada* vs *no facturada*).
- **Funcionalidad:** Filtra los registros para incluir solo las ventas facturadas o excluirlas, lo que es útil para análisis de caja vs. pedidos pendientes.