## Visual: Facturación total (indicador principal)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total facturado según el contexto de filtros aplicados.
- **Funcionalidad:** Sirve como indicador de alto nivel para conocer la magnitud de la facturación en el periodo seleccionado; responde a los filtros de la página (1 filtro aplicado en este visual).

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de las ventas facturadas en el periodo filtrado.
- **Lógica:** 
  1. Agregar los importes de las facturas válidas dentro del rango de fechas/segmentación activa.
  2. Aplicar las condiciones de filtrado (cliente, planta, representante, año/mes, etc.).
  3. Mostrar el resultado como valor agregado único.

---

## Visual: Selección de cliente
- **Tipo:** selector (lista / slicer)
- **Qué muestra:** Listado de clientes disponibles para filtrar el resto de visualizaciones.
- **Funcionalidad:** Permite al usuario seleccionar uno o varios clientes para segmentar todos los indicadores y tablas de la página. No tiene filtros internos adicionales.

---

## Visual: Selección de representante comercial
- **Tipo:** selector (lista / slicer)
- **Qué muestra:** Listado de representantes comerciales.
- **Funcionalidad:** Filtra las métricas y tablas por representante responsable; útil para análisis por fuerza de ventas o asignación de cuentas. No tiene filtros internos adicionales.

---

## Visual: Tabla de clientes por planta con evolución y recencia de compra
- **Tipo:** tabla / matriz detallada
- **Qué muestra:** Para cada combinación cliente–planta muestra fecha de última compra, facturación del año actual, facturación del año anterior, diferencia en importe y tasa de crecimiento.
- **Funcionalidad:** Uso operativo para:
  - Analizar recencia de compra por cliente y planta (identificar clientes activos/inactivos).
  - Comparar rendimiento anual por cliente/planta.
  - Detectar tendencias de crecimiento o pérdida de facturación a nivel granular.
  - Este visual incluye 8 filtros aplicados (contexto de segmento detallado).

### Cálculo o lógica de las medidas implicadas
- **Facturación del año actual**
  - **Qué expresa:** Suma de facturación dentro del año seleccionado o del periodo YTD activo.
  - **Lógica:** Sumar importes de facturas cuyo fecha caiga en el año en curso según el calendario activo, respetando filtros de cliente y planta.
- **Facturación del año anterior**
  - **Qué expresa:** Suma de facturación para el mismo periodo en el año anterior.
  - **Lógica:** Desplazar el contexto temporal un año atrás y sumar importes con los mismos filtros de cliente/planta.
- **Diferencia de facturación**
  - **Qué expresa:** Valor absoluto de variación entre año actual y año anterior.
  - **Lógica:** Restar facturación año anterior de facturación año actual.
- **Crecimiento (% crecimiento)**
  - **Qué expresa:** Porcentaje de variación relativo entre año actual y año anterior.
  - **Lógica:** (Facturación actual − Facturación anterior) / Facturación anterior, gestionando casos de divisor 0 para evitar errores.
- **Fecha de última compra (recencia)**
  - **Qué expresa:** Fecha más reciente en que el cliente realizó una compra en la planta correspondiente.
  - **Lógica:** Tomar la fecha máxima de las ventas por cliente–planta y mostrarla en la tabla; puede usarse para segmentar clientes inactivos.

---

## Visual: Selector de mes (Nombre del mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de mes para filtrar el análisis por mes calendario.
- **Funcionalidad:** Permite elegir uno o varios meses para segmentar series temporales y KPI; aplica 1 filtro en este visual para limitar datos por mes.

---

## Visual: Distribución por tipo de factura
- **Tipo:** gráfico (barra / pastel)
- **Qué muestra:** Proporción o importe facturado separado por tipo de factura (por ejemplo: normal, abono, rectificativa).
- **Funcionalidad:** Identificar qué tipos de documento generan mayor volumen de facturación y detectar impacto de abonos/rectificativas sobre el total.

---

## Visual: Variación anual de la fecha de última compra
- **Tipo:** gráfico de variación / columna por año
- **Qué muestra:** Evolución anual de la métrica vinculada a la fecha de última compra de clientes (por ejemplo, cuenta de clientes por año de última compra o variación porcentual anual).
- **Funcionalidad:** Permite evaluar cambios en la recencia de compras a nivel anual y detectar tendencias de retención o pérdida de clientes. Tiene 1 filtro aplicado que condiciona su contexto.

### Cálculo o lógica de la medida
- **Qué expresa:** Variación en la métrica relacionada con la última compra por cliente entre años.
- **Lógica:** 
  1. Agrupar clientes por año de su fecha de última compra.
  2. Contar clientes por año o sumar la métrica asociada.
  3. Calcular la variación interanual: (Valor año actual − Valor año anterior) / Valor año anterior.

---

## Visual: Análisis Pareto / clasificación ABC de clientes
- **Tipo:** gráfico combinado (gráfico de barras con línea acumulada / Pareto)
- **Qué muestra:** Lista de clientes ordenados por facturación con:
  - Importe total facturado por cliente.
  - Contribución acumulada de clientes al total de facturación (% acumulado).
  - % de clientes acumulado y clasificación ABC.
  - Posición de ranking de cliente.
- **Funcionalidad:** Identificar los clientes más relevantes para el negocio (top contributors), analizar la concentración de ventas y asignar ABC de prioridad comercial. Permite ver el punto donde se concentra el 80% (u otro umbral) de la facturación.

### Cálculo o lógica de las medidas implicadas
- **Importe total facturado por cliente**
  - **Qué expresa:** Suma de facturación atribuible a cada cliente en el periodo.
  - **Lógica:** Agregar importes por cliente respetando filtros de fecha y contexto.
- **Facturado acumulado**
  - **Qué expresa:** Suma acumulada de la facturación ordenada descendentemente por cliente.
  - **Lógica:** Ordenar clientes por facturación descendente y calcular la suma acumulada hasta cada posición.
- **% Facturado acumulado**
  - **Qué expresa:** Porcentaje que representa la facturación acumulada respecto al total facturado.
  - **Lógica:** Facturado acumulado / Facturación total del conjunto.
- **% Clientes acumulado**
  - **Qué expresa:** Porcentaje de clientes contabilizados hasta la posición actual respecto al total de clientes del conjunto.
  - **Lógica:** Contador acumulado de clientes ordenados / Total de clientes.
- **Clasificación ABC**
  - **Qué expresa:** Categoría A/B/C asignada en función de la contribución acumulada a la facturación.
  - **Lógica:** 
    1. Calcular % facturado acumulado.
    2. Asignar:
       - A: clientes hasta umbral superior (por ejemplo, ≤ 80% acumulado).
       - B: siguientes hasta umbral intermedio (por ejemplo, 80–95%).
       - C: resto (>95%).
    3. Marcar cada cliente con su categoría correspondiente.
- **Rank de cliente**
  - **Qué expresa:** Posición del cliente en el ranking por facturación.
  - **Lógica:** Numerar clientes tras ordenarlos por facturación descendente.

---

## Visual: Selección de empresa
- **Tipo:** selector (lista / slicer)
- **Qué muestra:** Empresas (entidades jurídicas) disponibles en el modelo.
- **Funcionalidad:** Filtra datos a la entidad legal seleccionada; útil en entornos multiempresa. No tiene filtros adicionales.

---

## Visual: Selección de planta
- **Tipo:** selector (lista / slicer)
- **Qué muestra:** Plantas o centros logísticos/producción asociados a ventas.
- **Funcionalidad:** Permite segmentar análisis por planta para evaluar rendimiento por centro; no tiene filtros adicionales.

---

## Visual: Selector de año
- **Tipo:** selector (lista / slicer)
- **Qué muestra:** Años del calendario disponibles en el modelo.
- **Funcionalidad:** Cambia el contexto temporal de todas las visualizaciones de la página; tiene 1 filtro aplicado.

---

## Visual: Indicador YTD (acumulado año a la fecha)
- **Tipo:** KPI / tarjeta o bandera booleana
- **Qué muestra:** Estado o valor acumulado hasta la fecha dentro del año en curso (Year-To-Date).
- **Funcionalidad:** Indica si las métricas se presentan en modo YTD y muestra el acumulado parcial del año; sirve como referencia rápida para comparativas temporales.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma acumulada de una métrica desde inicio de año hasta la fecha seleccionada u hoy.
- **Lógica:** 
  1. Fijar el inicio del año según el calendario activo.
  2. Sumar los importes desde el inicio de año hasta la fecha final del contexto (fecha seleccionada o fecha actual si se usa dinámico).
  3. Respetar filtros de entidad, cliente, planta y demás segmentaciones de la página.