## Página: V.ARTICULOS

---

## Visual: Comparativa de ventas por artículo
- **Tipo:** gráfico comparativo
- **Qué muestra:** Comparación de ventas entre artículos seleccionados, permitiendo ver diferencias en importe facturado y en cantidad vendida.
- **Funcionalidad:** Se utiliza para identificar artículos con comportamiento diferencial respecto a su volumen y valor de ventas. Actúa como elemento analítico principal para comparar rendimientos entre referencias y responde a filtros de la página.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de provincias para filtrar los datos del informe.
- **Funcionalidad:** Filtra todas las visualizaciones de la página por la provincia seleccionada, permitiendo segmentar análisis por área geográfica.

---

## Visual: Ventas por subfamilia de artículo
- **Tipo:** gráfico (barras o columnas)
- **Qué muestra:** Importe total facturado y cantidad total vendida agrupados por *familia nivel 2* (subfamilia).
- **Funcionalidad:** Permite comparar la contribución de cada subfamilia al negocio. Incluye un filtro directo en el visual para aislar subfamilias concretas y afecta al resto de visualizaciones de la página.

---

## Visual: Número de artículos en catálogo
- **Tipo:** KPI / indicador numérico
- **Qué muestra:** Conteo de referencias/artículos disponibles en el catálogo.
- **Funcionalidad:** Indicador de amplitud de surtido; sirve como referencia para evaluar cobertura de catálogo y para comparar con número de artículos vendidos.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de artículos distintos incluidos en el catálogo activo.
- **Lógica:** 
  1. Filtrar el conjunto de artículos según criterios de catálogo (si procede).
  2. Contar artículos distintos dentro del filtro resultante.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de plantas productivas o centros desde los que se gestionan las ventas.
- **Funcionalidad:** Filtra los datos por planta, útil para análisis por centro de producción o distribución.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario del modelo.
- **Funcionalidad:** Permite acotar las visualizaciones al año seleccionado; es el control principal para comparar periodos anuales.

---

## Visual: Selector de tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de documento fiscal (por ejemplo, factura, abono, proforma según el modelo).
- **Funcionalidad:** Filtra las ventas por el tipo de factura, permitiendo excluir o incluir devoluciones, abonos u otros documentos según el análisis.

---

## Visual: Top de artículos por facturación
- **Tipo:** tabla o gráfico de ranking
- **Qué muestra:** Artículos ordenados por importe total facturado y cantidad total vendida.
- **Funcionalidad:** Identificar las referencias más relevantes en términos de facturación y volumen. Incluye un control de filtro interno para limitar el top (por ejemplo, top N).

---

## Visual: Selector de representante comercial
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales.
- **Funcionalidad:** Filtra las ventas por responsable comercial para analizar rendimiento por gestor.

---

## Visual: Selector de mes
- **Tipo:** selector / eje temporal por mes
- **Qué muestra:** Nombres de meses para uso como eje o filtro temporal.
- **Funcionalidad:** Se usa para desagregar tendencias por mes y para seleccionar periodos mensuales concretos en las demás visualizaciones.

---

## Visual: Jerarquía de familia y subfamilia con detalle
- **Tipo:** matriz / gráfico jerárquico
- **Qué muestra:** Ventas desglosadas por *familia nivel 1* y *familia nivel 2*, con posibilidad de desglosar hasta artículo y por cliente; muestra importe facturado y cantidad vendida.
- **Funcionalidad:** Permite navegación descendente (drill-down) desde familias generales hasta artículos y clientes, útil para análisis de estructura del surtido y su impacto en ventas.

---

## Visual: KPI — Facturación año actual
- **Tipo:** KPI / indicador
- **Qué muestra:** Importe total facturado en el año en curso.
- **Funcionalidad:** Indicador clave para seguimiento del desempeño anual; sirve como referencia para comparar con año anterior y YTD.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe de facturas filtradas al año actual.
- **Lógica:** 
  1. Filtrar ventas al rango temporal correspondiente al año en curso.
  2. Sumar el importe de las facturas válidas dentro de ese filtro.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o unidades legales disponibles en el modelo.
- **Funcionalidad:** Filtra el informe por la entidad empresarial, permitiendo análisis por compañía.

---

## Visual: Indicador Year-to-Date (YTD)
- **Tipo:** indicador / control temporal
- **Qué muestra:** Valores acumulados desde el inicio del año hasta la fecha seleccionada (YTD) para las métricas principales.
- **Funcionalidad:** Muestra el acumulado del año en curso hasta la fecha de corte; se utiliza para comparar progreso respecto a objetivos o periodos anteriores.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado del importe facturado desde el 1 de enero hasta la fecha actual o hasta la fecha de selección.
- **Lógica:** 
  1. Establecer el rango desde inicio de año hasta la fecha seleccionada.
  2. Sumar el importe de facturación dentro de ese rango.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes.
- **Funcionalidad:** Filtra las visualizaciones por cliente para análisis por cuenta.

---

## Visual: Número de subfamilias activas
- **Tipo:** KPI / indicador
- **Qué muestra:** Conteo de *familia nivel 2* presentes en el periodo o contexto actual.
- **Funcionalidad:** Mide la diversificación a nivel de subfamilias, útil para entender cobertura de catálogo por subsegmentos.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de subfamilias distintas con actividad en el contexto aplicado.
- **Lógica:** 
  1. Aplicar filtros de periodo y contexto.
  2. Contar subfamilias distintas con ventas o presencia en datos.

---

## Visual: Número de familias nivel 1 activas
- **Tipo:** KPI / indicador
- **Qué muestra:** Conteo de *familia nivel 1* presentes en el periodo o contexto actual.
- **Funcionalidad:** Indicador de cobertura a nivel macro de familias de producto.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de familias principales distintas con actividad en el contexto aplicado.
- **Lógica:** 
  1. Aplicar filtros de periodo y contexto.
  2. Contar familias nivel 1 distintas con ventas o presencia en datos.

---

## Visual: KPI — Facturación año anterior
- **Tipo:** KPI / indicador comparativo
- **Qué muestra:** Importe total facturado en el año anterior.
- **Funcionalidad:** Referencia histórica para comparar la evolución año sobre año junto con la facturación del año actual.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe de facturación correspondiente al año inmediatamente anterior al seleccionado o al año en curso.
- **Lógica:** 
  1. Determinar el periodo que representa el año anterior al contexto actual.
  2. Sumar el importe de facturación dentro de ese periodo.

---

## Visual: Ventas por familia principal
- **Tipo:** gráfico (barras o columnas)
- **Qué muestra:** Importe total facturado y cantidad vendida por *familia nivel 1*.
- **Funcionalidad:** Permite comparar la contribución de cada familia principal al total de ventas y priorizar acciones comerciales por familia.

---

## Visual: Filtro de facturación efectuada
- **Tipo:** selector / indicador binario
- **Qué muestra:** Estado de facturación (por ejemplo, facturado vs no facturado).
- **Funcionalidad:** Filtra los datos para incluir solo operaciones efectivamente facturadas o, en su caso, distinguir entre facturación y otros estados (presupuestos, proformas, abonos). Es útil para asegurar que los análisis de facturación consideren solo operaciones con documento emitido.

---