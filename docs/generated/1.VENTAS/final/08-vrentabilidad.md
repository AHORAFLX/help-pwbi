## Página: V.RENTABILIDAD

## Visual: Crecimiento de la rentabilidad
- **Tipo:** KPI / indicador de variación
- **Qué muestra:** Variación porcentual de la rentabilidad entre el periodo seleccionado y el periodo de comparación (habitualmente año sobre año).
- **Funcionalidad:** Permite evaluar la evolución relativa de la rentabilidad en el tiempo. Se utiliza para identificar tendencias positivas o negativas y priorizar análisis por periodos con mayor deterioro o mejora.

### Cálculo o lógica de la medida
- **Qué expresa:** Cambio porcentual entre la rentabilidad del periodo actual y la del periodo de referencia.
- **Lógica:**  
  1. Sumar la rentabilidad neta del periodo actual.  
  2. Sumar la rentabilidad neta del periodo de comparación (por ejemplo año anterior).  
  3. Calcular (Rentabilidad actual − Rentabilidad anterior) / Rentabilidad anterior.  
  4. Formatear como porcentaje; gestionar divisiones por cero devolviendo 0 o nulo según la política de la empresa.

---

## Visual: Rentabilidad por año y cliente
- **Tipo:** tabla/matriz multidimensional
- **Qué muestra:** Para cada cliente y año seleccionado, muestra métricas clave: facturación anual, coste en el momento considerado, rentabilidad absoluta y margen porcentual.
- **Funcionalidad:** Análisis detallado por cliente y año para identificar clientes más rentables, clientes con alta facturación pero bajo margen, y comparar desempeño interanual. Se puede ordenar, filtrar por planta u otros criterios y hacer drill-down por año.

### Cálculo o lógica de las medidas principales
- **Qué expresa (Rentabilidad):** Beneficio neto generado por cliente en el periodo.
- **Lógica (Rentabilidad):** Suma de importes netos facturados menos suma de costes asociados en el periodo seleccionado.  
- **Qué expresa (Margen):** Porcentaje que representa la rentabilidad sobre la facturación.  
- **Lógica (Margen):** (Rentabilidad / Facturación) × 100, con control de división por cero.

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales disponibles para filtrar el informe.
- **Funcionalidad:** Filtra todas las visualizaciones del informe por el representante seleccionado, permitiendo analizar rentabilidad y ventas por responsable comercial.

---

## Visual: Rentabilidad — año anterior
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor absoluto de la rentabilidad correspondiente al año anterior (o periodo de comparación definido).
- **Funcionalidad:** Referencia de desempeño pasado usada para comparación con el periodo actual y cálculo de variaciones.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad acumulada en el periodo de comparación (año anterior).
- **Lógica:** Agregación de rentabilidad neta sobre el rango temporal que corresponde al año anterior completo o al periodo equivalente.

---

## Visual: Rentabilidad — año actual
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor absoluto de la rentabilidad correspondiente al año en curso (o periodo actual seleccionado).
- **Funcionalidad:** Permite comparar frente a la rentabilidad del periodo anterior y calcular el crecimiento mostrado en el indicador de variación.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad acumulada en el periodo actual.
- **Lógica:** Agregación de rentabilidad neta sobre el rango temporal seleccionado (año en curso o periodo definido por el filtro).

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario para filtrar el resto del informe.
- **Funcionalidad:** Cambia el contexto temporal de todas las visualizaciones para comparar periodos por año.

---

## Visual: Detalle de pedidos por empresa
- **Tipo:** tabla detallada
- **Qué muestra:** Listado de pedidos y líneas con información: empresa, identificador de pedido, descripción del pedido y de la línea, fechas relevantes (pedido, albarán, factura), cliente, planta, cantidad, importe unitario, descuentos, coste en el momento, rentabilidad y margen.
- **Funcionalidad:** Permite inspección a nivel de línea de pedido para auditoría y análisis de desviaciones en coste, descuentos aplicados y su efecto en la rentabilidad. Admite orden y filtrado por múltiples columnas y sirve como origen de filas para exportación o investigación de casos concretos.

### Cálculo o lógica de las medidas mostradas
- **Qué expresa (Importe línea calculado):** Importe final de la línea tras descuentos y ajustes.  
- **Lógica (Importe línea calculado):** Suma del importe unitario por cantidad menos descuentos de línea y cabecera aplicables.  
- **Qué expresa (Rentabilidad por línea):** Beneficio de la línea en términos absolutos.  
- **Lógica (Rentabilidad por línea):** Importe final de la línea − Coste en el momento.  
- **Qué expresa (Margen por línea):** Porcentaje de rentabilidad sobre el importe final de la línea.  
- **Lógica (Margen por línea):** (Rentabilidad por línea / Importe línea calculado) × 100, con control de división por cero.

---

## Visual: Estado facturación (facturada / no facturada)
- **Tipo:** selector / filtro
- **Qué muestra:** Estado de facturación de las líneas o pedidos (por ejemplo facturada vs pendiente).
- **Funcionalidad:** Permite segmentar el análisis entre operaciones ya facturadas y operaciones aún por facturar, para evaluar impacto en rentabilidad reconocida frente a pendiente.

---

## Visual: Ventas por representante (importe calculado)
- **Tipo:** gráfico de barras / ranking
- **Qué muestra:** Importe total calculado (ventas) por representante, junto con coste agregado, rentabilidad y margen por representante.
- **Funcionalidad:** Identificar representantes con mayor facturación y comparar su rentabilidad. Facilita la evaluación del rendimiento comercial en términos de volumen y rentabilidad.

---

## Visual: Rentabilidad por familia de artículo y año
- **Tipo:** gráfico (barra apilada o líneas cruzadas) por familia y año
- **Qué muestra:** Facturación, coste, rentabilidad y margen desglosados por familia de producto (nivel 1 y 2) y comparados por año.
- **Funcionalidad:** Detectar familias de producto con mayor contribución económica y aquellas con problemas de margen. Permite priorizar acciones por categoría.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes disponibles para filtrar el informe.
- **Funcionalidad:** Centrar el análisis en uno o varios clientes para analizar su comportamiento de facturación y rentabilidad.

---

## Visual: Tipo de factura
- **Tipo:** selector (slicer) o segmentación
- **Qué muestra:** Clasificación por tipo de factura (por ejemplo normal, rectificativa, etc.).
- **Funcionalidad:** Filtrar datos por tipo de documento para analizar impacto de devoluciones, rectificaciones o facturas especiales sobre la rentabilidad.

---

## Visual: Distribución por provincia
- **Tipo:** selector / mapa (según diseño)
- **Qué muestra:** Provincias como dimensión geográfica para filtrar o visualizar la distribución territorial de la facturación y la rentabilidad.
- **Funcionalidad:** Analizar desempeño por zona geográfica y localizar áreas con potencial de mejora en margen o volumen.

---

## Visual: Rendimiento por artículo y año
- **Tipo:** gráfico o tabla de detalle por artículo
- **Qué muestra:** Para cada artículo y año muestra facturación, coste, rentabilidad y margen; incluye familias asociadas para contexto.
- **Funcionalidad:** Permite identificar artículos más y menos rentables, analizar rotación y priorizar gestión de surtido en función del margen.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o sociedades del grupo disponibles en el informe.
- **Funcionalidad:** Cambia el ámbito legal/contable del análisis para comparar desempeño entre empresas del grupo.

---

## Visual: Acumulado año a la fecha (YTD)
- **Tipo:** selector / indicador (YTD)
- **Qué muestra:** Contexto de acumulado hasta la fecha dentro del año (Year-To-Date) frente al total anual.
- **Funcionalidad:** Alternar la vista entre valores acumulados hasta la fecha y valores por periodo completo para comparar evolución intraanual.

---

## Visual: Tipo de registro
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de registro en ventas (por ejemplo pedidos, albaranes, facturas o líneas específicas).
- **Funcionalidad:** Filtrar el análisis por el tipo de registro para evaluar impacto de cada proceso en la rentabilidad.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Plantas o centros productivos/almacenes.
- **Funcionalidad:** Filtrar datos por planta para analizar costes logísticos y su influencia en la rentabilidad por ubicación.

---

## Visual: Selector de mes por nombre
- **Tipo:** selector (slicer) o eje temporal
- **Qué muestra:** Meses por nombre para filtrar o desglosar la serie temporal.
- **Funcionalidad:** Analizar estacionalidad mensual y comparar meses concretos entre años.