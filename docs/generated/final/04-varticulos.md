## Página: V.ARTICULOS

## Visual: Comparativa de ventas por artículo
- **Tipo:** Gráfico comparativo (visual)
- **Qué muestra:** Comparación de ventas entre artículos, mostrando evolución o diferencia entre períodos o categorías seleccionadas.
- **Funcionalidad:** Permite identificar qué artículos tienen mayor o menor rendimiento relativo. Sirve para detectar artículos con variaciones significativas y para priorizar análisis detallados por artículo.

---

## Visual: Selector de provincia
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de provincias para filtrar el resto del informe.
- **Funcionalidad:** Restringe los datos del informe a una o varias provincias, permitiendo análisis geográfico de ventas y stock a nivel provincial.

---

## Visual: Ventas por subfamilia (Familia Nivel 2)
- **Tipo:** Gráfico (barras o columnas)
- **Qué muestra:** Importe total facturado y cantidad total por subfamilia de artículo (Familia Nivel 2).
- **Funcionalidad:** Facilita la comparación del volumen y del valor de ventas entre subfamilias. Permite priorizar subfamilias con mayor facturación o con desequilibrio entre unidades vendidas y valor.

### Cálculo o lógica de la medida
- **Qué expresa:** Valor monetario facturado y número de unidades vendidas por subfamilia.
- **Lógica:** 
  - *Importe facturado:* suma de los importes de las facturas aplicables al periodo y filtros.
  - *Cantidad total:* suma de las unidades vendidas según las líneas de venta filtradas.

---

## Visual: Número de artículos en catálogo
- **Tipo:** KPI / indicador
- **Qué muestra:** Número total de artículos disponibles en el catálogo.
- **Funcionalidad:** Indicador de cobertura de catálogo. Útil para entender el universo de producto frente a artículos vendidos y para medir impacto de surtido.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de artículos únicos en el catálogo.
- **Lógica:** Conteo distinto de referencias de artículo activas en la tabla de artículos, sin considerar filtros de ventas.

---

## Visual: Selector de planta
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de plantas o centros de producción/distribución.
- **Funcionalidad:** Filtra análisis por origen de suministro o centro logístico, permitiendo comparar rendimiento por planta.

---

## Visual: Selector de año
- **Tipo:** Selector (slicer)
- **Qué muestra:** Años disponibles en el calendario del modelo de datos.
- **Funcionalidad:** Cambia el periodo analizado en el informe, aplicando el año seleccionado a todas las visualizaciones temporales.

---

## Visual: Selector por tipo de factura
- **Tipo:** Selector (slicer)
- **Qué muestra:** Tipos de factura (por ejemplo: factura, rectificativa, proforma).
- **Funcionalidad:** Permite incluir o excluir tipos de documento para analizar únicamente ventas facturadas, pendientes o ajustadas según el tipo de documento.

---

## Visual: Top artículos por facturación
- **Tipo:** Gráfico (tabla o barras)
- **Qué muestra:** Artículos ordenados por importe total facturado y unidades vendidas.
- **Funcionalidad:** Identifica los productos más relevantes en términos de facturación y volumen. Permite filtrar por artículo para revisar detalle de ventas.

---

## Visual: Selector de representante
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de representantes comerciales.
- **Funcionalidad:** Filtra el informe por responsable comercial para evaluar desempeño por representante y medir cuota por agente.

---

## Visual: Selector de mes
- **Tipo:** Selector (slicer)
- **Qué muestra:** Nombre de los meses (por orden calendarizado).
- **Funcionalidad:** Permite filtrar por mes concreto o comparar varios meses dentro del periodo seleccionado.

---

## Visual: Jerarquía de familias y artículo
- **Tipo:** Tabla/matriz jerárquica
- **Qué muestra:** Estructura jerárquica desde Familia Nivel 1 a Familia Nivel 2 y detalle por artículo, con columnas de cliente, cantidad total y importe facturado.
- **Funcionalidad:** Navegación por jerarquía de producto para analizar ventas a distintos niveles (categoría, subcategoría, artículo) y su distribución por cliente. Permite drill-down para pasar de agregado a detalle.

---

## Visual: Facturación año actual
- **Tipo:** KPI / indicador temporal
- **Qué muestra:** Importe total facturado en el año en curso.
- **Funcionalidad:** Indicador principal de rendimiento anual. Sirve para seguimiento del objetivo anual y comparación con periodos anteriores.

### Cálculo o lógica de la medida
- **Qué expresa:** Total facturado acumulado para el año en curso.
- **Lógica:** Suma de importes de las facturas cuyo fecha pertenece al año seleccionado o al año en curso según el calendario del modelo.

---

## Visual: Selector de empresa
- **Tipo:** Selector (slicer)
- **Qué muestra:** Empresas o entidades del grupo a las que se atribuyen las ventas.
- **Funcionalidad:** Filtra los datos por compañía para análisis por unidad legal o fiscal.

---

## Visual: Selector Year-to-Date (YTD)
- **Tipo:** Selector / conmutador (slicer)
- **Qué muestra:** Activación del cálculo acumulado Year-to-Date.
- **Funcionalidad:** Al activar YTD, muchas visualizaciones muestran valores acumulados desde el inicio del año hasta la fecha seleccionada, facilitando comparaciones temporales acumuladas.

---

## Visual: Selector de cliente
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de clientes.
- **Funcionalidad:** Filtra el informe por cliente para analizar comportamiento de compras, facturación y mix de artículos por cliente.

---

## Visual: Número de familias de nivel 2
- **Tipo:** KPI / indicador
- **Qué muestra:** Número distinto de familias de nivel 2 presentes en las ventas o en el catálogo según el contexto.
- **Funcionalidad:** Mide la amplitud de subfamilias representadas en el análisis; útil para entender diversificación de oferta o cobertura por subcategoria.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de subfamilias distintas.
- **Lógica:** Conteo distinto de identificadores de subfamilia presentes tras aplicar los filtros del informe.

---

## Visual: Número de familias de nivel 1
- **Tipo:** KPI / indicador
- **Qué muestra:** Número distinto de familias de primer nivel.
- **Funcionalidad:** Indicador de cobertura por grandes categorías de producto; sirve para comparativas de diversificación entre periodos o plantillas.

---

## Visual: Facturación año anterior
- **Tipo:** KPI / indicador temporal
- **Qué muestra:** Importe total facturado durante el año anterior al seleccionado.
- **Funcionalidad:** Referencia para comparación interanual y cálculo de variaciones (%) respecto al año actual.

### Cálculo o lógica de la medida
- **Qué expresa:** Total facturado en el año calendario anterior.
- **Lógica:** Suma de importes de facturas cuyo año corresponde al año anterior al periodo activo en el calendario.

---

## Visual: Ventas por familia de primer nivel
- **Tipo:** Gráfico (barras o columnas)
- **Qué muestra:** Importe facturado y cantidad vendida por familia de primer nivel.
- **Funcionalidad:** Permite comparar grandes familias de producto por valor y volumen, identificando categorías clave y su contribución a la facturación total.

---

## Visual: Estado de facturación (facturada / no facturada)
- **Tipo:** Indicador / segmentación
- **Qué muestra:** Proporción o total de ventas que están facturadas frente a otras situaciones (por ejemplo, pedidos no facturados).
- **Funcionalidad:** Permite controlar el grado de facturación real frente a pedidos o entregas pendientes; útil para detectar desviaciones en el ciclo comercial y en la conversión a caja.

---

Notas de uso general
- Las medidas monetarias se interpretan como *importe total facturado* y las medidas de volumen como *cantidad total vendida*.  
- Los selectores (planta, empresa, provincia, representante, cliente, tipo de factura, año y mes) actúan sobre todas las visualizaciones del panel, permitiendo combinaciones de filtros para análisis cruzado.