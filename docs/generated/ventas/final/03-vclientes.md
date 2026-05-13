---

## Visual: Facturación total (KPI resumen)
- **Tipo:** KPI  
- **Qué muestra:** *Suma total de la facturación* en el contexto de filtros aplicados (periodo, cliente, planta, representante, etc.).  
- **Funcionalidad:** Proporciona una cifra agregada de facturación para evaluación rápida del volumen de negocio y sirve como punto de referencia al interactuar con el resto del informe.

---

## Visual: Selección de cliente (selector)
- **Tipo:** selector (slicer)  
- **Qué muestra:** *Listado de clientes* disponibles para filtrar el resto de visualizaciones de la página.  
- **Funcionalidad:** Permite restringir el análisis a uno o varios clientes; actúa como filtro cruzado para tablas, gráficos y KPIs de la página.

---

## Visual: Selección de representante (selector)
- **Tipo:** selector (slicer)  
- **Qué muestra:** *Listado de representantes comerciales* para filtrar el informe.  
- **Funcionalidad:** Facilita el análisis por responsable comercial; al seleccionar un representante se actualizan las métricas y las listas de clientes, plantas y ventas.

---

## Visual: Clientes por planta con última compra y evolución (tabla detallada)
- **Tipo:** tabla / gráfico tabular  
- **Qué muestra:** Para cada combinación *cliente – planta* muestra:
  - *Fecha de la última compra del cliente* en esa planta (fecha mínima registrada de última compra).
  - *Facturación del año actual* y *facturación del año anterior*.
  - *Diferencia de facturación* entre años.
  - *Crecimiento porcentual* interanual.
- **Funcionalidad:** Permite identificar clientes y plantas con mayor/menor actividad reciente, comparar desempeño anual y detectar cambios significativos en facturación por cliente-planta. Sirve para priorizar acciones comerciales y monitorizar pérdida/ganancia de negocio por ubicación.

### Cálculo o lógica de la medida
- **Qué expresa:**
  - *Facturación del año actual* y *del año anterior* son importes agregados por periodo.
  - *Diferencia de facturación* es la variación absoluta entre los dos periodos.
  - *Crecimiento* es la variación relativa (porcentaje) entre ambos periodos.
  - *Fecha de última compra* es la fecha mínima registrada como última compra del cliente en la planta.
- **Lógica:**
  1. Agregar ventas por cliente y planta para el año en curso y para el año anterior.  
  2. Calcular diferencia = Facturación año actual − Facturación año anterior.  
  3. Calcular crecimiento = Diferencia / Facturación año anterior (gestionar división por cero).  
  4. Recuperar la fecha más reciente registrada como última compra por cliente-planta.

---

## Visual: Selección de mes (selector por nombre de mes)
- **Tipo:** selector (slicer)  
- **Qué muestra:** *Meses del año* por nombre para filtrar las visualizaciones por periodo mensual.  
- **Funcionalidad:** Permite limitar el análisis a meses concretos; al seleccionar uno o varios meses actualiza KPIs y tablas para mostrar sólo las ventas y métricas de esos meses.

---

## Visual: Tipo de factura (selector)
- **Tipo:** selector (slicer)  
- **Qué muestra:** *Tipos de factura* (por ejemplo: factura, abono, proforma) disponibles en los datos.  
- **Funcionalidad:** Filtra el conjunto de ventas según el tipo de documento, útil para aislar la facturación neta, devoluciones o documentos no comerciales y evaluar su impacto.

---

## Visual: Variación anual de la última compra (gráfico temporal)
- **Tipo:** gráfico (serie temporal / variación anual)  
- **Qué muestra:** *Evolución anual* de la variable relacionada con la *fecha de última compra del cliente*, normalmente representando el número de clientes con última compra en cada año o la variación de esa métrica año a año.  
- **Funcionalidad:** Mide tendencias en la recencia de compras: permite detectar si el número de clientes activos por año crece o decrece y valorar eficacia de la retención a lo largo de los años.

### Cálculo o lógica de la medida
- **Qué expresa:** Variación interanual del conteo o proporción de clientes cuya última compra se registra en cada año.  
- **Lógica:**
  1. Agrupar clientes por año de su fecha de última compra (tomando la fecha mínima/última según modelo).  
  2. Contar clientes por año.  
  3. Calcular variación año a año como diferencia absoluta y/o porcentaje respecto al año previo.

---

## Visual: Curva ABC / ranking de clientes (gráfico Pareto)
- **Tipo:** gráfico (barras + línea acumulada / Pareto)  
- **Qué muestra:** Clasificación y ranking de clientes por facturación con:
  - *Ranking de clientes* ordenado por facturación descendente.
  - *Importe total facturado* por cliente.
  - *Facturado acumulado* y *% facturado acumulado* que demuestra la contribución acumulada de los clientes.
  - *% clientes acumulado* que muestra la proporción de clientes abarcada a medida que avanza el ranking.
  - *Clasificación ABC* derivada de la contribución acumulada (ej. A: top X%, B: siguiente segmento, C: resto).
- **Funcionalidad:** Identifica clientes clave que concentran la facturación (regla Pareto), facilita segmentación ABC para priorizar recursos comerciales y medir la concentración del negocio.

### Cálculo o lógica de la medida
- **Qué expresa:**
  - *Ranking* ordena clientes por facturación total descendente.
  - *Facturado acumulado* suma progresiva de la facturación según el ranking.
  - *% facturado acumulado* es la proporción del acumulado respecto al total de facturación.
  - *% clientes acumulado* es la proporción de clientes hasta una posición del ranking.
  - *Clasificación ABC* asigna categoría en función de umbrales del % facturado acumulado.
- **Lógica:**
  1. Calcular importe total facturado por cliente.  
  2. Ordenar clientes de mayor a menor por importe.  
  3. Calcular suma acumulada del importe y dividirla por el total para obtener % acumulado.  
  4. Calcular % clientes acumulado como (posición acumulada / total de clientes).  
  5. Asignar clasificación ABC según umbrales predefinidos del % facturado acumulado (p. ej., A: hasta 80%, B: 80–95%, C: >95% — ajustar umbrales según política).

---

## Visual: Selección de empresa (selector)
- **Tipo:** selector (slicer)  
- **Qué muestra:** *Listado de empresas* o unidades legales que agrupan datos.  
- **Funcionalidad:** Filtra el informe por la entidad jurídica o unidad de negocio, afectando facturación, listados de clientes y demás visualizaciones.

---

## Visual: Selección de planta (selector)
- **Tipo:** selector (slicer)  
- **Qué muestra:** *Listado de plantas* (centros logísticos o puntos de venta/producción).  
- **Funcionalidad:** Permite segmentar el análisis por ubicación física; al seleccionar una planta se actualizan ventas y actividades relacionadas con esa ubicación.

---

## Visual: Selección de año (selector)
- **Tipo:** selector (slicer)  
- **Qué muestra:** *Años disponibles* en el calendario de ventas.  
- **Funcionalidad:** Cambia el contexto temporal del informe permitiendo comparar ejercicios completos o filtrar por un año específico.

---

## Visual: Año hasta la fecha (YTD) (selector / conmutador)
- **Tipo:** selector (slicer / conmutador lógico)  
- **Qué muestra:** *Control YTD* que permite aplicar o eliminar el criterio "Año hasta la fecha" en las medidas temporales.  
- **Funcionalidad:** Cuando está activado hace que las medidas temporales se calculen acumuladas desde el inicio del año hasta la fecha seleccionada; cuando está desactivado las medidas se muestran por periodo completo o según otro filtro temporal.

### Cálculo o lógica de la medida (YTD)
- **Qué expresa:** Determina si las agregaciones temporales se deben calcular acumuladas desde el inicio del año natural hasta la fecha seleccionada.  
- **Lógica:**
  1. Si el selector YTD está activo, limitar los datos al rango desde el 1 de enero del año seleccionado hasta la fecha de corte.  
  2. Agregar ventas en ese rango para producir métricas YTD.  
  3. Si está inactivo, usar el periodo explícito seleccionado (mes, trimestre, año completo).

---