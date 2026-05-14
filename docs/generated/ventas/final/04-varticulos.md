Esta página ofrece un panorama de la actividad comercial por artículo y por familias de producto, combinando indicadores clave (KPIs), filtros de contexto y visualizaciones de desglose por artículos, familias y clientes. Permite filtrar por dimensión geográfica, temporal, comercial y organizativa para analizar facturación y unidades vendidas a distintos niveles de agregación.

---

## Visual: Comparativa de ventas por artículo
- **Tipo:** gráfico (comparativo por artículo)
- **Qué muestra:** *Importe total facturado* y *cantidad total* por artículo, facilitando la visualización de la relación entre volumen y valor de venta de cada artículo.
- **Funcionalidad:** Permite identificar artículos con mayor facturación o mayor volumen, comparar rendimiento entre artículos y servir como entrada para cruzar con filtros de cliente, provincia o periodo.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de provincias para filtrar el resto de visualizaciones por área geográfica.
- **Funcionalidad:** Filtra el informe por provincia seleccionada, útil para análisis regionales y comparativos territoriales.

---

## Visual: Ventas por Familia Nivel 2
- **Tipo:** gráfico (barra o columna)
- **Qué muestra:** *Importe total facturado* y *cantidad total* agrupados por familia de producto (nivel 2).
- **Funcionalidad:** Permite evaluar la contribución de cada subfamilia al negocio y detectar familias con mayor rotación o valor.

---

## Visual: Número de artículos en catálogo
- **Tipo:** KPI
- **Qué muestra:** Conteo de artículos disponibles en el catálogo.
- **Funcionalidad:** Indicador de tamaño del surtido activo; sirve para medir cobertura de catálogo y comparar con el número de artículos vendidos.
### Cálculo o lógica de la medida
- **Qué expresa:** Número total de referencias únicas del catálogo en el periodo o contexto seleccionado.
- **Lógica:** Conteo distinto de identificadores de artículo aplicando los filtros actuales de página.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de plantas para filtrar datos por centro de producción o distribución.
- **Funcionalidad:** Permite segmentar la facturación y unidades por origen logístico o centro productivo.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años del calendario disponibles para filtrar las visualizaciones por ejercicio.
- **Funcionalidad:** Cambia el contexto temporal del informe para comparar años concretos o ver tendencias por ejercicio.

---

## Visual: Selector de tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de factura (p. ej. contado, crédito, rectificativa) para filtrar las ventas por modalidad.
- **Funcionalidad:** Permite analizar la facturación según la naturaleza documental de la venta y aislar efectos por tipo de factura.

---

## Visual: Ranking de artículos por facturación
- **Tipo:** gráfico o tabla de ranking
- **Qué muestra:** Artículos ordenados por *importe total facturado*, con columna adicional de *cantidad total*.
- **Funcionalidad:** Identifica los artículos más rentables/ventas top, facilita análisis de cannibalización y decisiones de surtido. (Visual incluye un filtro para limitar el número de elementos mostrados).

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales para filtrar por responsable de venta.
- **Funcionalidad:** Permite atribuir ventas a fuerza comercial y comparar rendimiento entre representantes.

---

## Visual: Selector de mes (nombre de mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Nombres de mes para filtrar por periodo mensual.
- **Funcionalidad:** Facilita análisis estacional y comparaciones mes a mes; puede usarse junto a Año para periodos concretos.

---

## Visual: Detalle por familia (Jerarquía Familia Nivel 1 y 2)
- **Tipo:** tabla o matriz (jerarquía de producto)
- **Qué muestra:** Desglose de ventas por *familia nivel 1*, *familia nivel 2*, *artículo* y *cliente*, con *importe total facturado* y *cantidad total*.
- **Funcionalidad:** Explora la jerarquía de producto hasta el nivel de artículo y cliente, detectar cuentas clave por familia y ver contribución detallada dentro de cada categoría.

---

## Visual: Facturación del año actual
- **Tipo:** KPI
- **Qué muestra:** Suma del importe facturado correspondiente al ejercicio en curso.
- **Funcionalidad:** Indicador principal para monitorizar la facturación acumulada del año y comparar con objetivos o periodos previos.
### Cálculo o lógica de la medida
- **Qué expresa:** Total facturado en el año seleccionado o en el año actual si no se filtra.
- **Lógica:** Suma del importe facturado aplicando filtro del año en curso y demás filtros de contexto.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o unidades legales dentro del grupo para filtrar los datos.
- **Funcionalidad:** Cambia el ámbito legal/empresarial del análisis (útil para grupos con varias sociedades).

---

## Visual: YTD (Acumulado año hasta la fecha)
- **Tipo:** selector / indicador temporal
- **Qué muestra:** Estado o activación del modo *Year-To-Date* (acumulado hasta la fecha actual) para las métricas temporales.
- **Funcionalidad:** Cuando está activo, modifica las medidas temporales para mostrar acumulados desde inicio de año hasta la fecha seleccionada; útil para comparar desempeño YTD.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar ventas por cuenta.
- **Funcionalidad:** Permite segmentar la facturación y unidades por cliente, analizar cartera y identificar clientes con mayor consumo.

---

## Visual: Número de familias Nivel 2
- **Tipo:** KPI
- **Qué muestra:** Conteo de familias de producto en nivel 2 presentes en el catálogo/vtas según contexto.
- **Funcionalidad:** Mide la diversidad de subfamilias activas y sirve para comparar estructura de producto entre periodos o geografías.
### Cálculo o lógica de la medida
- **Qué expresa:** Total de familias nivel 2 distintas en el contexto aplicado.
- **Lógica:** Conteo distinto de familias nivel 2 con aplicación de filtros de la página.

---

## Visual: Número de familias Nivel 1
- **Tipo:** KPI
- **Qué muestra:** Conteo de familias de producto en nivel 1 presentes en el catálogo/vtas según contexto.
- **Funcionalidad:** Indicador de la amplitud de categorías principales en el surtido o en ventas.
### Cálculo o lógica de la medida
- **Qué expresa:** Total de familias nivel 1 distintas en el contexto aplicado.
- **Lógica:** Conteo distinto de familias nivel 1 con aplicación de filtros de la página.

---

## Visual: Facturación del año anterior
- **Tipo:** KPI
- **Qué muestra:** Total facturado en el ejercicio anterior al seleccionado.
- **Funcionalidad:** Permite comparar el desempeño del año en curso con el año anterior para calcular variaciones absolutas o porcentuales.
### Cálculo o lógica de la medida
- **Qué expresa:** Total facturado en el año inmediatamente anterior al periodo de referencia.
- **Lógica:** Suma del importe facturado aplicando desplazamiento temporal de -1 año respecto al año seleccionado.

---

## Visual: Ventas por Familia Nivel 1
- **Tipo:** gráfico (barra o columna)
- **Qué muestra:** *Importe total facturado* y *cantidad total* por familia de producto (nivel 1).
- **Funcionalidad:** Visión agregada por categorías principales para detectar qué grandes familias impulsan la facturación.

---

## Visual: Estado de facturación (Facturada / No facturada)
- **Tipo:** selector (slicer) o visual de estado
- **Qué muestra:** Estado de la venta según si está facturada o no.
- **Funcionalidad:** Filtra o segmenta los registros por su estado de facturación, útil para controlar ventas pendientes de facturar y su impacto en el volumen y el importe.