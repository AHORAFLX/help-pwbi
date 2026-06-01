## Página: VENTAS

---

## Visual: Filtro por tipo de factura
- **Tipo:** selector (slicer).
- **Qué muestra:** Permite filtrar el informe por el *tipo de factura* (por ejemplo: factura, abono, rectificativa).
- **Funcionalidad:** Restringe todas las visualizaciones de la página al subconjunto de operaciones del tipo de factura seleccionado, útil para comparar métricas de facturación y actividad según clase de documento.

---

## Visual: KPI — Facturación año anterior
- **Tipo:** KPI.
- **Qué muestra:** Importe total facturado durante el *año anterior*.
- **Funcionalidad:** Proporciona una referencia histórica inmediata para comparar con la facturación del año actual y medir desempeño interanual.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe agregado de facturación correspondiente al periodo del año inmediatamente anterior.
- **Lógica:** Suma de importes facturados filtrada por el conjunto de fechas que corresponden al año precedente al año seleccionado.

---

## Visual: KPI — Facturación (periodo seleccionado)
- **Tipo:** KPI.
- **Qué muestra:** Importe total facturado en el *periodo actualmente seleccionado* (puede ser mes, YTD, año, según filtros).
- **Funcionalidad:** Indicador de volumen de negocio en el contexto de los filtros aplicados; sirve como cifra principal para seguimiento operativo.

---

## Visual: Selector — Representante de ventas
- **Tipo:** selector (slicer).
- **Qué muestra:** Lista de *representantes comerciales* para filtrar el resto del informe.
- **Funcionalidad:** Permite analizar facturación, pedidos y clientes por responsable de ventas, aislando el desempeño de cada representante.

---

## Visual: Selector — Planta
- **Tipo:** selector (slicer).
- **Qué muestra:** Lista de *plantas* o centros de producción/venta.
- **Funcionalidad:** Filtra el informe por planta para analizar ventas, pedidos y rentabilidad por centro operacional.

---

## Visual: Indicador — Crecimiento de la facturación
- **Tipo:** KPI / indicador (porcentaje y diferencia absoluta).
- **Qué muestra:** Variación de la facturación entre *año actual* y *año anterior*, expresada como porcentaje y diferencia absoluta.
- **Funcionalidad:** Evalúa la evolución del negocio en términos de ingresos, mostrando si la facturación ha aumentado o disminuido interanualmente.

### Cálculo o lógica de la medida
- **Qué expresa:** Tasa de crecimiento de la facturación entre dos periodos anuales comparados.
- **Lógica:**
  1. Calcular la facturación del año actual.
  2. Calcular la facturación del año anterior.
  3. Obtener la diferencia absoluta: facturación actual − facturación anterior.
  4. Obtener el porcentaje de crecimiento: (diferencia absoluta) ÷ facturación anterior.
  5. Presentar ambos valores (absoluto y porcentaje).

---

## Visual: KPI — Facturación año actual
- **Tipo:** KPI.
- **Qué muestra:** Importe total facturado durante el *año en curso*.
- **Funcionalidad:** Valor principal para seguimiento anual; se utiliza para comparar con el año anterior y con objetivos.

---

## Visual: KPI — Clientes activos (año actual)
- **Tipo:** KPI.
- **Qué muestra:** Número de *clientes activos* en el periodo del año actual (clientes con actividad/facturación).
- **Funcionalidad:** Indicador de base de clientes en actividad; útil para seguimiento comercial y para calcular ratios de retención.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de clientes que han registrado actividad comercial en el periodo del año actual.
- **Lógica:**
  1. Identificar clientes con al menos una factura en el periodo.
  2. Contar clientes distintos dentro de ese conjunto.

---

## Visual: Gráfico — Rentabilidad mensual (año actual vs año anterior)
- **Tipo:** gráfico comparativo (líneas o columnas).
- **Qué muestra:** Evolución mensual de la *rentabilidad* para el año actual y el año anterior.
- **Funcionalidad:** Permite comparar mes a mes la rentabilidad entre periodos, detectando estacionalidad y tendencias de margen.
- **Filtro aplicado:** eje temporal por *mes* (1 filtro).

---

## Visual: Selector — Empresa
- **Tipo:** selector (slicer).
- **Qué muestra:** Lista de *empresas* o sociedades dentro del alcance del informe.
- **Funcionalidad:** Filtra todas las métricas por la entidad legal seleccionada, útil en entornos multiempresa.

---

## Visual: Gráfico — Facturación mensual (año actual vs año anterior)
- **Tipo:** gráfico comparativo (líneas o columnas).
- **Qué muestra:** Evolución de la *facturación por mes* para el año actual frente al año anterior.
- **Funcionalidad:** Facilita la comparación temporal detallada y la identificación de meses con variaciones significativas en ventas.
- **Filtro aplicado:** eje temporal por *mes* (1 filtro).

---

## Visual: KPI — Clientes nuevos (año actual)
- **Tipo:** KPI.
- **Qué muestra:** Número de *clientes adquiridos* durante el año actual (clientes cuya primera operación se registra en el año).
- **Funcionalidad:** Mide la eficacia de captación de nuevos clientes en el periodo anual.

### Cálculo o lógica de la medida
- **Qué expresa:** Conteo de clientes cuya primera fecha de actividad cae dentro del año en curso.
- **Lógica:**
  1. Para cada cliente, determinar la fecha de la primera operación registrada.
  2. Contar aquellos cuya primera fecha corresponde al año actual.

---

## Visual: Selector — YTD (Year to Date)
- **Tipo:** selector / conmutador.
- **Qué muestra:** Alternativa para activar o desactivar la visualización *Year-to-Date*.
- **Funcionalidad:** Cambia el contexto temporal de las medidas entre acumulado desde inicio de año y periodos completos (mes, trimestre, año).

---

## Visual: Selector — Año
- **Tipo:** selector (slicer).
- **Qué muestra:** Lista de *años* disponibles en el calendario.
- **Funcionalidad:** Filtra todas las métricas por el año seleccionado para comparativas anuales.

---

## Visual: Selector — Cliente
- **Tipo:** selector (slicer).
- **Qué muestra:** Lista de *clientes* para filtrar el informe.
- **Funcionalidad:** Permite analizar el detalle de facturación y actividad por cliente específico.

---

## Visual: Selector — Mes
- **Tipo:** selector (slicer).
- **Qué muestra:** Lista de *meses* del año para aplicar como filtro temporal.
- **Funcionalidad:** Permite focalizar los análisis en meses concretos o comparar meses entre años.

---

## Visual: KPI — Pedidos totales (último periodo)
- **Tipo:** KPI.
- **Qué muestra:** Número total de *pedidos* en el *último periodo* registrado (último mes o último periodo fiscal según configuración).
- **Funcionalidad:** Indica la actividad comercial más reciente y sirve como referencia operativa inmediata.
- **Filtro aplicado:** visual configurado para mostrar el último periodo (1 filtro).

---

## Visual: Tabla / gráfico — Facturación por cliente (año actual)
- **Tipo:** tabla o gráfico (ranking por cliente).
- **Qué muestra:** Facturación del *año actual* desglosada por cliente.
- **Funcionalidad:** Permite identificar clientes clave por volumen de ventas y priorizar acciones comerciales.

---

## Visual: Selector — Provincia
- **Tipo:** selector (slicer).
- **Qué muestra:** Lista de *provincias* asociadas a clientes o operaciones.
- **Funcionalidad:** Filtra el informe geográficamente para analizar distribución de ventas y penetración por territorio.

---

## Visual: KPI — Número de facturas (este año)
- **Tipo:** KPI.
- **Qué muestra:** Número total de *facturas* emitidas durante el año en curso.
- **Funcionalidad:** Indicador de actividad comercial y de carga administrativa; útil para ver volumen de documentación.
- **Filtro aplicado:** visual orientado al año en curso (1 filtro).

---

## Visual: Indicador — Crecimiento de clientes (escala)
- **Tipo:** KPI / indicador porcentual.
- **Qué muestra:** Variación en el número de *clientes* entre periodos comparados, expresada en porcentaje y/o escala relativa.
- **Funcionalidad:** Evalúa la evolución de la base de clientes, apoyando decisiones de retención y captación.

### Cálculo o lógica de la medida
- **Qué expresa:** Tasa de crecimiento de clientes entre dos periodos (p. ej. año actual vs año anterior).
- **Lógica:**
  1. Contar clientes activos en el periodo actual.
  2. Contar clientes activos en el periodo anterior comparable.
  3. Calcular diferencia absoluta y porcentaje respecto al periodo anterior.

---

## Visual: KPI — Clientes activos (periodo pasado)
- **Tipo:** KPI.
- **Qué muestra:** Número de *clientes activos* en el periodo inmediatamente anterior al seleccionado (p. ej. año pasado o periodo previo).
- **Funcionalidad:** Sirve como referencia histórica para medir variaciones en la actividad de clientes y calcular tasas de cambio.
- **Filtro aplicado:** visual orientado al periodo pasado (1 filtro).

---