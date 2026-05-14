---

## Visual: Total Patrimonio Neto y Pasivo
- **Tipo:** KPI
- **Qué muestra:** Valor agregado del patrimonio neto más el pasivo, representando la financiación total de la empresa en el periodo seleccionado.
- **Funcionalidad:** Permite valorar la estructura financiera total y comparar con otros KPIs de balance para validar la igualdad activo = pasivo + patrimonio.

---

## Visual: Patrimonio Neto
- **Tipo:** KPI
- **Qué muestra:** Magnitud del patrimonio neto (fondos propios) en el periodo seleccionado.
- **Funcionalidad:** Seguimiento del capital propio y de su evolución temporal como indicador de solvencia.

---

## Visual: Amortizaciones
- **Tipo:** KPI
- **Qué muestra:** Importe de amortizaciones del periodo.
- **Funcionalidad:** Control del coste contable asociado a la depreciación de activos, útil para análisis de resultados operativos y cálculo de EBITDA.

---

## Visual: Flujo de caja (mes/año) — CashFlow vs CashFlow Acumulado
- **Tipo:** Gráfico (serie temporal)
- **Qué muestra:** Flujo de caja mensual por año y su acumulado dentro del ejercicio.
- **Funcionalidad:** Visualizar la liquidez mes a mes y la tendencia acumulada para evaluar la capacidad operativa y la estacionalidad del cash flow.
### Cálculo o lógica de la medida
- **Qué expresa:** El cash flow periodal y su sumatorio progresivo dentro del ejercicio.
- **Lógica:** cálculo periódico del flujo de caja; acumulado = suma acumulada por fecha ordenada dentro del ejercicio seleccionado.

---

## Visual: Resultado financiero
- **Tipo:** KPI
- **Qué muestra:** Resultado neto financiero (ingresos menos gastos financieros) del periodo.
- **Funcionalidad:** Evaluar el impacto de las operaciones financieras en el resultado antes e después de impuestos.

---

## Visual: Impuestos y beneficios
- **Tipo:** KPI
- **Qué muestra:** Importe de impuestos y partidas de beneficio relacionadas con fiscalidad del periodo.
- **Funcionalidad:** Determinar carga fiscal y su efecto sobre el resultado del ejercicio.

---

## Visual: Selector de subcuenta
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de subcuentas disponibles para filtrar el informe.
- **Funcionalidad:** Permite segmentar todas las visualizaciones por subcuenta contable seleccionada.

---

## Visual: Selector de año
- **Tipo:** Selector (slicer)
- **Qué muestra:** Años disponibles en el calendario.
- **Funcionalidad:** Filtrar el informe por ejercicio fiscal o año natural.

---

## Visual: Otros resultados
- **Tipo:** KPI
- **Qué muestra:** Importes clasificados como otros resultados no operativos del periodo.
- **Funcionalidad:** Detectar partidas no recurrentes o extraordinarias que afectan el resultado neto.

---

## Visual: Variación de provisiones
- **Tipo:** Gráfico (barra/columna)
- **Qué muestra:** Cambio en el importe de provisiones entre periodos o por categorías.
- **Funcionalidad:** Analizar la evolución de provisiones y su impacto en costes y pasivos.
### Cálculo o lógica de la medida
- **Qué expresa:** Incremento o disminución de provisiones respecto al periodo anterior.
- **Lógica:** variación = importe periodo actual − importe periodo anterior; puede desglosarse por epígrafe.

---

## Visual: Selector de partida del estado de resultados
- **Tipo:** Selector (slicer)
- **Qué muestra:** Identificadores o líneas del estado de resultados (epígrafes de cuenta).
- **Funcionalidad:** Filtrar el detalle del informe por la línea del estado de resultados seleccionada.

---

## Visual: Variación por epígrafe y año (matriz)
- **Tipo:** Matriz / tabla cruzada
- **Qué muestra:** Evolución y variación de epígrafes del balance/resultado por año y mes, con posibilidad de desglose por subcuenta.
- **Funcionalidad:** Comparar epígrafes entre ejercicios y meses; identificar desviaciones significativas.
### Cálculo o lógica de la medida
- **Qué expresa:** Diferencia entre periodos para cada epígrafe y nivel de detalle.
- **Lógica:** Para cada epígrafe y periodo: mostrar valor actual, valor anterior y variación absoluta/porcentual; aplicación de filtros de cuenta y periodo.

---

## Visual: Total Activo
- **Tipo:** KPI
- **Qué muestra:** Suma del activo del balance en el periodo seleccionado.
- **Funcionalidad:** Control del tamaño y composición del activo; verificación de la igualdad con pasivo + patrimonio.

---

## Visual: Resultados del ejercicio (acumulado por mes/año)
- **Tipo:** Gráfico (serie temporal)
- **Qué muestra:** Resultado del ejercicio acumulado mes a mes dentro del año.
- **Funcionalidad:** Evaluar la evolución del resultado a lo largo del ejercicio y comparar ritmos de acumulación.
### Cálculo o lógica de la medida
- **Qué expresa:** Resultado acumulado progresivo dentro del ejercicio.
- **Lógica:** suma acumulada ordenada por fecha dentro del año seleccionado.

---

## Visual: Variación EBITDA
- **Tipo:** KPI / gráfico de variación
- **Qué muestra:** Cambios del EBITDA entre periodos o su evolución temporal.
- **Funcionalidad:** Medir la rentabilidad operativa antes de amortizaciones, intereses e impuestos; detectar mejoras o deterioros operativos.
### Cálculo o lógica de la medida
- **Qué expresa:** Diferencia del EBITDA respecto al periodo comparativo.
- **Lógica:** EBITDA actual − EBITDA periodo anterior; puede mostrarse como valor y porcentaje.

---

## Visual: Selector de mes
- **Tipo:** Selector (slicer)
- **Qué muestra:** Meses del calendario para filtrar por periodo mensual.
- **Funcionalidad:** Permitir análisis con enfoque mensual o comparar meses concretos.

---

## Visual: Activo corriente
- **Tipo:** KPI
- **Qué muestra:** Importe del activo corriente del balance.
- **Funcionalidad:** Monitorizar liquidez a corto plazo y componentes circulantes del activo.

---

## Visual: Otros gastos de explotación
- **Tipo:** KPI
- **Qué muestra:** Importes clasificados como otros gastos operativos del periodo.
- **Funcionalidad:** Control y análisis de costes operativos no core.

---

## Visual: Cash Flow (total)
- **Tipo:** KPI
- **Qué muestra:** Flujo de caja agregado en el periodo seleccionado.
- **Funcionalidad:** Indicador rápido de la capacidad de generación de efectivo.

---

## Visual: Compras
- **Tipo:** KPI
- **Qué muestra:** Importe total de compras en el periodo.
- **Funcionalidad:** Seguimiento del consumo de compras para análisis de coste de ventas y eficiencia en aprovisionamiento.

---

## Visual: Ventas
- **Tipo:** KPI
- **Qué muestra:** Volumen de ventas registradas en el periodo.
- **Funcionalidad:** Indicador básico de rendimiento comercial y base para márgenes.

---

## Visual: Selector de cliente
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de clientes para segmentación del análisis.
- **Funcionalidad:** Filtrar métricas financieras y operativas por cliente.

---

## Visual: Activo no corriente
- **Tipo:** KPI
- **Qué muestra:** Valor de activos no corrientes (inmovilizado).
- **Funcionalidad:** Control de inversión en activos fijos y su comparación con amortizaciones.

---

## Visual: Tesorería
- **Tipo:** KPI
- **Qué muestra:** Disponibilidades líquidas o tesorería inmediata.
- **Funcionalidad:** Medir liquidez inmediata y capacidad de pago a corto plazo.

---

## Visual: Margen neto
- **Tipo:** KPI
- **Qué muestra:** Margen neto (resultado neto sobre ventas) del periodo.
- **Funcionalidad:** Evaluar rentabilidad final tras todos los costes e impuestos.

---

## Visual: Resultado del ejercicio
- **Tipo:** KPI
- **Qué muestra:** Resultado neto final del periodo (beneficio o pérdida).
- **Funcionalidad:** Indicador principal de performance económico-financiera.

---

## Visual: Existencias
- **Tipo:** KPI
- **Qué muestra:** Valor de existencias/stock en balance.
- **Funcionalidad:** Control del nivel de inventario y su impacto en capital circulante.

---

## Visual: Ventas NPG acumuladas (mes/año)
- **Tipo:** Gráfico (serie temporal)
- **Qué muestra:** Ventas no gestionadas por proyectos (NPG) mes a mes y su acumulado en el ejercicio.
- **Funcionalidad:** Monitorizar el ritmo de ventas no asociadas a proyectos y su progresión acumulada.
### Cálculo o lógica de la medida
- **Qué expresa:** Ventas NPG y la suma acumulada dentro del ejercicio.
- **Lógica:** valor mensual y acumulado = suma progresiva por fecha dentro del ejercicio.

---

## Visual: Selector de empleado
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de empleados para filtrar costes o imputaciones por personas.
- **Funcionalidad:** Segmentar gastos de personal y otros datos relacionados por empleado.

---

## Visual: Deudas a corto plazo
- **Tipo:** KPI
- **Qué muestra:** Importe de deudas con vencimiento a corto plazo.
- **Funcionalidad:** Evaluar pasivo corriente y riesgo de liquidez a corto plazo.

---

## Visual: Compras NPG
- **Tipo:** KPI
- **Qué muestra:** Compras clasificadas como NPG (no por proyecto) en el periodo.
- **Funcionalidad:** Analizar consumos no imputados a proyectos y su impacto en margen.

---

## Visual: Selector de proveedores
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de proveedores para filtrar operaciones de compra y cuentas a pagar.
- **Funcionalidad:** Analizar deuda y compras por proveedor.

---

## Visual: Selector de empresa
- **Tipo:** Selector (slicer)
- **Qué muestra:** Empresas/conjuntos legales disponibles en el modelo.
- **Funcionalidad:** Cambiar el alcance del análisis al nivel de empresa o grupo.

---

## Visual: Resultado de explotación
- **Tipo:** KPI
- **Qué muestra:** Resultado operativo antes de resultados financieros e impuestos.
- **Funcionalidad:** Medir la capacidad de generación de resultado desde la actividad principal.

---

## Visual: Pasivo no corriente
- **Tipo:** KPI
- **Qué muestra:** Deudas y obligaciones a largo plazo.
- **Funcionalidad:** Evaluar la estructura de financiación a largo plazo y su vencimiento.

---

## Visual: Gastos financieros
- **Tipo:** KPI
- **Qué muestra:** Coste financiero por intereses y similares del periodo.
- **Funcionalidad:** Medir carga financiera que reduce el resultado antes de impuestos.

---

## Visual: Disponible (liquidez inmediata)
- **Tipo:** KPI
- **Qué muestra:** Fondos disponibles en caja/bancos.
- **Funcionalidad:** Evaluación rápida de la posición de liquidez inmediata.

---

## Visual: Margen neto y acumulado (mes/año)
- **Tipo:** Gráfico (serie temporal)
- **Qué muestra:** Margen neto por mes y su acumulado en el ejercicio.
- **Funcionalidad:** Observar la evolución de la rentabilidad neta y su tendencia acumulada.
### Cálculo o lógica de la medida
- **Qué expresa:** Margen neto periodo y marginal acumulado.
- **Lógica:** cálculo de margen = resultado neto / ventas; acumulado = suma progresiva del resultado neto (o del margen ponderado) por fecha.

---

## Visual: Margen neto acumulado (alternativo)
- **Tipo:** Gráfico (serie temporal)
- **Qué muestra:** Versión alternativa del margen neto acumulado por mes y año.
- **Funcionalidad:** Comparativa de distintos cálculos o segmentos del margen neto.
### Cálculo o lógica de la medida
- **Qué expresa:** Margen neto acumulado dentro del ejercicio.
- **Lógica:** suma acumulada por fecha; puede aplicar filtros distintos según segmentación.

---

## Visual: Ingresos de explotación
- **Tipo:** KPI
- **Qué muestra:** Ingresos procedentes de la actividad operativa principal.
- **Funcionalidad:** Base para cálculo de márgenes operativos y análisis de ventas por actividad.

---

## Visual: Selector de ejercicio
- **Tipo:** Selector (slicer)
- **Qué muestra:** Ejercicios contables disponibles (etiqueta de ejercicio).
- **Funcionalidad:** Cambiar rápidamente la vista entre ejercicios fiscales.

---

## Visual: Margen bruto y acumulado (mes/año)
- **Tipo:** Gráfico (serie temporal)
- **Qué muestra:** Margen bruto por mes y su acumulado en el ejercicio seleccionado.
- **Funcionalidad:** Analizar rentabilidad sobre ventas antes de gastos operativos.
### Cálculo o lógica de la