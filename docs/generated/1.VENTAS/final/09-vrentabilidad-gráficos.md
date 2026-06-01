## Página: V.RENTABILIDAD GRÁFICOS

Descripción general: Página orientada al análisis de la rentabilidad por distintas dimensiones (cliente, artículo, representante, familia, provincia, planta y empresa) y a la evolución temporal de ventas, costes y margen. Incluye selectores (slicers) para acotar el análisis y gráficos que muestran rentabilidad absoluta y relativa.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de provincias para filtrar el informe por ubicación geográfica del cliente o del punto de venta.
- **Funcionalidad:** Permite acotar todos los gráficos de la página al ámbito geográfico seleccionado, facilitando comparativas de rentabilidad por provincia.

---

## Visual: Selector de cliente (1)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar el análisis a uno o varios clientes.
- **Funcionalidad:** Filtra la rentabilidad y métricas de ventas por los clientes escogidos; útil para analizar el impacto de clientes concretos en margen y ventas.

---

## Visual: Selector de tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de documento/factura (por ejemplo: factura, abono, rectificativa) para filtrar las cifras incluidas en el análisis.
- **Funcionalidad:** Permite incluir o excluir determinadas tipologías de documento en el cálculo de facturación, coste y rentabilidad.

---

## Visual: Rentabilidad por representante
- **Tipo:** gráfico (barra / columna)
- **Qué muestra:** Rentabilidad asociada a cada representante comercial.
- **Funcionalidad:** Identifica los representantes con mayor o menor rentabilidad, ayudando a dirigir acciones comerciales o de pricing.
### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad por representante en términos relativos (porcentaje) y/o absolutos (importe de margen).
- **Lógica:**
  1. Sumar ingresos vendidos atribuidos al representante.
  2. Sumar coste asociado al representante (coste en el momento considerado).
  3. Calcular margen absoluto = Ingresos - Coste.
  4. Calcular margen relativo = (Margen absoluto / Ingresos) * 100.
  5. Si los ingresos son cero, el margen relativo se trata como 0% para evitar división por cero.

---

## Visual: Rentabilidad por familia de artículo (Nivel 1)
- **Tipo:** gráfico (barra / columna)
- **Qué muestra:** Rentabilidad agregado por familias de artículo en el primer nivel categórico.
- **Funcionalidad:** Permite priorizar familias con mejor rendimiento y detectar familias deficitarias que requieren acciones (precio, gama, costes).
### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad por familia expresada en importe y porcentaje sobre ventas.
- **Lógica:**
  1. Agregar ventas por familia.
  2. Agregar costes correspondientes por familia.
  3. Margen = Ventas - Costes.
  4. Margen % = (Margen / Ventas) * 100, con control de división por cero.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de plantas o centros de producción/almacen para filtrar el análisis.
- **Funcionalidad:** Permite evaluar cómo la planta influye en coste y rentabilidad, útil para análisis logístico y de aprovisionamiento.

---

## Visual: Indicador de facturación total (Importe facturado)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total facturado en el periodo o contexto seleccionado.
- **Funcionalidad:** Valor de referencia rápido para entender el tamaño del negocio sobre el que se calcula la rentabilidad (base de ventas).

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes para filtrar el resto de visualizaciones por responsable comercial.
- **Funcionalidad:** Al seleccionar uno o varios representantes, actualiza los gráficos de rentabilidad y ventas para centrar el análisis en su cartera.

---

## Visual: Botón/selector Año a la fecha (YTD)
- **Tipo:** selector / interruptor temporal
- **Qué muestra:** Alternativa para activar el cálculo acumulado "Año hasta la fecha" (Year-to-Date).
- **Funcionalidad:** Permite cambiar el contexto temporal de las medidas a acumulado del año en curso, útil para comparaciones YTD frente a periodos previos.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas / entidades legales del grupo para filtrar datos por compañía.
- **Funcionalidad:** Permite aislar la rentabilidad y ventas de una entidad concreta cuando el modelo contiene múltiples empresas.

---

## Visual: Rentabilidad por cliente (tabla o gráfico)
- **Tipo:** gráfico / tabla
- **Qué muestra:** Rentabilidad desagregada por cliente (importe y porcentaje).
- **Funcionalidad:** Facilita la identificación de clientes rentables y clientes que reducen el margen; permite acciones comerciales de focalización o renegociación.
### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad por cliente y su contribución al margen total.
- **Lógica:**
  1. Sumar ventas por cliente en el periodo/contexto.
  2. Sumar coste asociado a esas ventas.
  3. Calcular margen absoluto y margen % = (Ventas - Coste) / Ventas * 100.
  4. Incluir controles para evitar división por cero cuando las ventas sean nulas.

---

## Visual: Evolución mensual de margen, ventas y coste
- **Tipo:** gráfico combinado (eje temporal por año/mes; líneas/columnas)
- **Qué muestra:** Evolución por año y mes de las métricas clave:
  - Margen en el momento (margen calculado con el coste en el momento)
  - Ventas totales vendidas
  - Coste en el momento
- **Funcionalidad:** Analizar tendencias temporales, estacionalidad y la relación entre ventas, coste y margen; permite comparar años y visualizar impacto mensual.
### Cálculo o lógica de las medidas
- **Qué expresa:** Medidas temporales que muestran importes absolutos y ratios derivados.
- **Lógica:**
  1. Vendido total = suma de importes facturados en el periodo.
  2. Coste momento total = suma de costes aplicados en el mismo periodo (coste actualizado al momento).
  3. Margen = Vendido total - Coste momento total.
  4. Margen % sobre ventas = (Margen / Vendido total) * 100.
  5. Alternativamente, Margen % sobre coste = (Margen / Coste momento total) * 100.
  6. Cuando Vendido total o Coste momento total = 0, se evita la división por cero y se representa el ratio como 0% o nulo según política del informe.

---

## Visual: Selector de mes (NombreMes)
- **Tipo:** selector (slicer) con orden mensual
- **Qué muestra:** Meses del año (nombre de mes) para filtrar el periodo por mes.
- **Funcionalidad:** Permite seleccionar meses concretos o rango de meses para ver su impacto en ventas, coste y margen.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el modelo temporal.
- **Funcionalidad:** Cambia el contexto temporal del informe para comparar ejercicios fiscales o analizar tendencias interanuales.

---

## Visual: Rentabilidad por artículo (detalle)
- **Tipo:** gráfico (barra / tabla de detalle)
- **Qué muestra:** Rentabilidad por artículo individual, permitiendo ordenar por margen absoluto o relativo.
- **Funcionalidad:** Identificar artículos estrella y artículos con baja rentabilidad; útil para decisiones de surtido, precio y promociones.
### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad desagregada por artículo en importe y porcentaje.
- **Lógica:**
  1. Agregar ventas por artículo.
  2. Agregar coste por artículo (coste en el momento).
  3. Calcular margen = Ventas - Coste.
  4. Calcular margen % = (Margen / Ventas) * 100, con manejo de casos donde las ventas sean cero.

---