## Visual: Facturación total
- **Tipo:** KPI / tarjeta
- **Qué muestra:** *Importe total facturado* en el periodo seleccionado por los filtros de la página.
- **Funcionalidad:** Permite ver de un vistazo el volumen de facturación vigente y sirve como punto de referencia para comparar con otros indicadores de la página. Actúa como objetivo visual principal y se actualiza según los selectores de cliente, planta, representante, empresa y periodo.

---

## Visual: Lista de clientes (selección)
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Listado de clientes disponibles para filtrar el resto del informe.
- **Funcionalidad:** Permite filtrar todas las visualizaciones de la página por cliente o conjuntos de clientes seleccionados. Facilita el análisis focalizado por cliente y sirve como entrada para tablas y rankings.

---

## Visual: Lista de representantes (selección)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de representantes comerciales para filtrar los datos.
- **Funcionalidad:** Filtra la página por responsable comercial, permitiendo analizar facturación, recencia de compra y clasificación ABC por representante.

---

## Visual: Clientes y plantas — detalle operativo
- **Tipo:** tabla / matriz
- **Qué muestra:** Relación entre cliente y planta con métricas operativas: fecha de última compra, facturación del año actual, facturación del año anterior, diferencia de facturación y crecimiento porcentual.
- **Funcionalidad:** Proporciona un desglose por cliente y por planta para identificar cuentas activas/inactivas, comparar desempeño interanual y detectar variantes de facturación a nivel granular. Es la fuente principal para revisar recencia y evolución de ventas por ubicación.

### Cálculo o lógica de la medida
- **Qué expresa:**
  - *Fecha de última compra:* la fecha más reciente en la que el cliente registró una venta en esa planta.
  - *Facturación del año actual:* importe total facturado en el año seleccionado.
  - *Facturación del año anterior:* importe total facturado en el mismo periodo del año anterior.
  - *Diferencia de facturación:* diferencia absoluta entre facturación del año actual y la del año anterior.
  - *Crecimiento:* variación porcentual entre año actual y año anterior.
- **Lógica:**
  1. Calcular la fecha mínima/máxima relevante por cliente y planta para obtener la última compra (agregación tipo MIN/MAX según la tabla de fechas de cliente).
  2. Sumar las ventas por cliente y planta filtradas por el periodo de interés para obtener facturación del año actual y del año anterior.
  3. Restar facturación (Año Actual − Año Anterior) para obtener la diferencia absoluta.
  4. Dividir la diferencia entre la facturación del año anterior para obtener la variación porcentual (*Crecimiento*), con control de división por cero cuando corresponda.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de mes (por ejemplo, *Enero, Febrero, ...*) para acotar el periodo de análisis.
- **Funcionalidad:** Permite filtrar la página por mes calendario; al seleccionar un mes, actualizan los KPIs y tablas para mostrar métricas del mes elegido.

---

## Visual: Distribución por tipo de factura
- **Tipo:** gráfico (torta, barras o segmentado)
- **Qué muestra:** Reparto de la facturación por *tipo de documento* (por ejemplo, factura, abono, nota de crédito) en el ámbito de los filtros activos.
- **Funcionalidad:** Ayuda a identificar la composición de la facturación por tipos de documento y detectar si hay impacto por abonos o ajustes en el importe total.

---

## Visual: Evolución de la fecha de última compra por año
- **Tipo:** gráfico (línea o columnas)
- **Qué muestra:** Tendencia anual relacionada con la *fecha de última compra* de los clientes — por ejemplo, número de clientes cuya última compra cae en cada año o métricas de recencia agregadas por año.
- **Funcionalidad:** Permite observar cambios en la recencia de compras a lo largo de los años, detectar pérdida de clientes activos o recuperación de clientes en años concretos. Utiliza la jerarquía de fechas por año como eje temporal.

---

## Visual: Ranking de clientes y Pareto (ABC)
- **Tipo:** gráfico combinado / tabla de ranking (gráfico de Pareto)
- **Qué muestra:** Ordenación de clientes por facturación descendente con métricas asociadas: peso en el total, facturación acumulada y clasificación ABC.
- **Funcionalidad:** Identifica los clientes más relevantes por contribución al negocio y prioriza acciones comerciales. Muestra el porcentaje acumulado de clientes y de facturación para aplicar la clasificación ABC y orientar estrategias de gestión de cuentas.

### Cálculo o lógica de la medida
- **Qué expresa:**
  - *Rank del cliente:* posición del cliente ordenado por facturación descendente.
  - *% Clientes acumulado:* porcentaje acumulado de clientes respecto al total (métrica de cobertura).
  - *Importe total facturado:* suma de ventas por cliente en el periodo seleccionado.
  - *Facturado acumulado:* suma acumulada de facturación siguiendo el orden descendente por cliente.
  - *% Facturado acumulado:* porcentaje acumulado del facturado respecto al total de facturación.
  - *Clasificación ABC:* etiqueta A/B/C en función del % facturado acumulado.
- **Lógica:**
  1. Ordenar clientes por *Importe total facturado* en orden descendente.
  2. Calcular suma acumulada de facturación siguiendo ese orden.
  3. Dividir la suma acumulada entre el total de facturación para obtener el *% Facturado acumulado*.
  4. Calcular el *% Clientes acumulado* como conteo acumulado de clientes dividido por el total de clientes.
  5. Asignar clasificación ABC según umbrales de porcentaje acumulado de facturación:
     - **A:** hasta el 80% del facturado acumulado.
     - **B:** mayor al 80% y hasta el 95% del facturado acumulado.
     - **C:** restante (porcentaje acumulado superior al 95%).
  6. El *Rank* es la posición entera derivada del orden por facturación.

---

## Visual: Lista de empresas (selección)
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o sociedades disponibles para filtrar el informe.
- **Funcionalidad:** Permite segmentar el análisis por entidad legal o empresa del grupo, afectando todos los indicadores de la página.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Plantas o ubicaciones de entrega disponibles para filtrar datos.
- **Funcionalidad:** Filtra información por planta, útil para comparar rendimiento por centro operativo y para inspeccionar facturación y actividad por ubicación.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario para filtrar el periodo de análisis.
- **Funcionalidad:** Cambia el contexto temporal del informe al año seleccionado, actualizando facturación, crecimiento interanual y rankings.

---

## Visual: Filtro YTD (Año hasta la fecha)
- **Tipo:** selector / toggle (slicer)
- **Qué muestra:** Opción para filtrar los datos a *Año hasta la fecha* (Year-To-Date) frente al periodo completo.
- **Funcionalidad:** Activa un filtro que limita las métricas al acumulado desde el inicio del año hasta la fecha actual del calendario; útil para comparar YTD frente a periodos completos o año anterior.