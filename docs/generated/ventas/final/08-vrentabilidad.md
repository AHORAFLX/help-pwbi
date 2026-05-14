### Descripción general
Página destinada al análisis de la *rentabilidad comercial* a distintos niveles: por año, por representante, por cliente, por artículo/familia, por provincia y por empresa/pedido. Incluye indicadores de rentabilidad actual y anterior, evolución porcentual y tablas detalladas de líneas de pedido/factura para diagnóstico operativo.

---

### Visual: Crecimiento de la rentabilidad
- **Tipo:** gráfico (serie o indicador comparativo)
- **Qué muestra:** Variación porcentual de la rentabilidad entre períodos (habitualmente año contra año).
- **Funcionalidad:** Permite identificar la tendencia de la rentabilidad en el tiempo y detectar mejoras o deterioros relativos entre periodos comparados.

### Cálculo o lógica de la medida
- **Qué expresa:** Incremento o decremento porcentual de la rentabilidad entre el periodo actual y el periodo de comparación.
- **Lógica:**
  1. Sumar la rentabilidad del periodo actual.
  2. Sumar la rentabilidad del periodo de comparación (por ejemplo, año anterior).
  3. Calcular la diferencia absoluta y dividirla por la rentabilidad del periodo de comparación para obtener el porcentaje de crecimiento.
  4. Formatear como porcentaje con signo y posible indicador visual (flecha, color).

---

### Visual: Rentabilidad por cliente y año
- **Tipo:** tabla/matriz
- **Qué muestra:** Importe total facturado, coste actual, rentabilidad total y margen por cliente desglosado por año.
- **Funcionalidad:** Permite comparar la contribución a la rentabilidad por cliente y por ejercicio. Es útil para priorizar clientes rentables y detectar cuentas con alto volumen pero baja rentabilidad.

---

### Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales.
- **Funcionalidad:** Filtra el resto de visualizaciones de la página por representante seleccionado para ver su impacto en facturación, coste y rentabilidad.

---

### Visual: Rentabilidad año anterior (KPI)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor agregado de la rentabilidad correspondiente al año anterior.
- **Funcionalidad:** Punto de referencia para comparar la rentabilidad actual; se utiliza junto con la métrica del año actual y el crecimiento porcentual.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad total acumulada del periodo correspondiente al año anterior.
- **Lógica:**
  1. Filtrar datos por el año precedente al seleccionado.
  2. Sumar la rentabilidad de todas las líneas o documentos incluidos.
  3. Presentar el total como valor absoluto (moneda).

---

### Visual: Rentabilidad año actual (KPI)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor agregado de la rentabilidad correspondiente al año en curso.
- **Funcionalidad:** Medida clave para seguimiento; se compara con el año anterior y con el objetivo para evaluar desempeño.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad total acumulada para el año actual (o periodo seleccionado).
- **Lógica:**
  1. Filtrar por el año activo en el contexto del informe.
  2. Sumar la rentabilidad de todas las operaciones del periodo.
  3. Formatear y mostrar como cifra principal.

---

### Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario.
- **Funcionalidad:** Permite cambiar el contexto temporal de todas las visualizaciones de la página. Es la principal palanca para comparar ejercicios.

---

### Visual: Tabla de pedidos y líneas por empresa
- **Tipo:** tabla detallada
- **Qué muestra:** Información de pedidos y líneas por empresa: identificador del pedido, descripción del pedido y la línea, fechas relevantes (pedido, albarán, facturación, últimas actualizaciones), cliente, planta, representante, artículo, cantidad, importe unitario, descuentos a nivel línea/cabecera/factura, coste actual, rentabilidad y margen.
- **Funcionalidad:** Herramienta de diagnóstico operacional para revisar en detalle las líneas que componen la rentabilidad. Permite filtrar por empresa, estado del pedido, fechas y exportar registros para análisis o conciliación.

---

### Visual: Indicador de facturado
- **Tipo:** selector / indicador
- **Qué muestra:** Estado o filtro relativo a si las líneas están facturadas.
- **Funcionalidad:** Filtra los datos entre elementos facturados y no facturados para aislar la rentabilidad reconocida frente a la potencial.

---

### Visual: Ranking de representantes por facturación y rentabilidad
- **Tipo:** gráfico de barras o tabla con medida
- **Qué muestra:** Importe facturado por representante, coste actual asociado, rentabilidad total y margen.
- **Funcionalidad:** Identificar qué representantes generan mayor facturación y cuáles aportan mayor rentabilidad o margen; útil para decisiones de gestión comercial y comisiones.

---

### Visual: Rentabilidad por familia de artículo y año
- **Tipo:** gráfico o matriz
- **Qué muestra:** Importe facturado, coste actual, rentabilidad y margen desglosado por familia de artículo (nivel 1 y 2) y por año.
- **Funcionalidad:** Permite analizar la rentabilidad por líneas de producto y detectar familias con márgenes altos o erosionados.

---

### Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes.
- **Funcionalidad:** Filtra todas las visualizaciones por cliente seleccionado para analizar su contribución a la rentabilidad.

---

### Visual: Selector de tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de documento/factura (por ejemplo, factura normal, abono, rectificativa).
- **Funcionalidad:** Filtrar el análisis por tipo documental para separar efectos de abonos o rectificaciones sobre la rentabilidad.

---

### Visual: Mapa o selector de provincia
- **Tipo:** selector o mapa
- **Qué muestra:** Provincias geográficas de los clientes/operaciones.
- **Funcionalidad:** Analizar la distribución geográfica de la rentabilidad y detectar zonas con mejor o peor rendimiento.

---

### Visual: Rentabilidad por artículo y año
- **Tipo:** gráfico o matriz
- **Qué muestra:** Importe facturado, coste actual, rentabilidad y margen por artículo individual desglosado por año.
- **Funcionalidad:** Detectar artículos con mayor aportación a la rentabilidad y aquellos con márgenes reducidos que pueden requerir ajuste de precio o coste.

---

### Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o centros legales vinculados a las operaciones.
- **Funcionalidad:** Permite analizar la rentabilidad por entidad jurídica o centro, filtrar tablas y gráficos por empresa seleccionada.

---

### Visual: Indicador YTD (acumulado año en curso)
- **Tipo:** KPI / tarjeta (YTD)
- **Qué muestra:** Rentabilidad acumulada desde inicio de año hasta la fecha actual.
- **Funcionalidad:** Seguimiento de la rentabilidad en periodo acumulado anual para comparar con objetivos o con el mismo periodo del año anterior.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de la rentabilidad desde el primer día del año hasta la fecha de corte.
- **Lógica:**
  1. Filtrar fechas desde el inicio del año hasta la fecha actual (o hasta el mes seleccionado si se usa selector de mes).
  2. Sumar la rentabilidad de las operaciones incluidas.
  3. Presentar como valor acumulado (YTD).

---

### Visual: Selector de tipo de registro
- **Tipo:** selector (slicer)
- **Qué muestra:** Tipos de registro comercial (por ejemplo, pedido, albarán, factura).
- **Funcionalidad:** Filtrar el análisis por el tipo de documento para comparar rentabilidad según el estado documental de la operación.

---

### Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Plantas o centros productivos/logísticos.
- **Funcionalidad:** Filtrar por planta para analizar costes logísticos o de producción que afecten a la rentabilidad.

---

### Visual: Selector de mes (nombre del mes)
- **Tipo:** selector / eje temporal
- **Qué muestra:** Meses por nombre.
- **Funcionalidad:** Permite navegación temporal granular (mes a mes) y configurar comparativas mensuales dentro del año.

---