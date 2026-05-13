Esta página muestra el estado y los resultados financieros consolidados y desglosados por epígrafe, permitiendo analizar balance, cuenta de resultados, márgenes, flujo de caja y variaciones acumuladas por periodo. Las visualizaciones combinan KPI, series temporales y tablas/desglose por dimensiones (clientes, proveedores, centros de coste, empleados, empresas), facilitando el diagnóstico operativo y financiero.

---

## Visual: Patrimonio neto y pasivo total
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor agregado del patrimonio neto y del pasivo total del balance en el periodo seleccionado.
- **Funcionalidad:** Permite comparar la magnitud del patrimonio frente al total del pasivo; sirve como indicador inmediato de la estructura financiera.

---

## Visual: Patrimonio neto
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe del patrimonio neto en el periodo actual.
- **Funcionalidad:** Indicador principal de recursos propios de la entidad, útil para seguimiento de solvencia y para comparaciones con periodos anteriores.

---

## Visual: Amortizaciones
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de amortizaciones registradas en el periodo seleccionado.
- **Funcionalidad:** Permite evaluar impacto de la depreciación/amortización en resultados; se utiliza para analizar costes no monetarios y su evolución.

---

## Visual: Serie temporal — Flujo de caja (mensual y acumulado)
- **Tipo:** Gráfico de líneas / área
- **Qué muestra:** Flujo de caja por mes y su versión acumulada desde el inicio del ejercicio.
- **Funcionalidad:** Visualiza la evolución mensual del flujo de caja y la acumulación a lo largo del ejercicio para detectar tendencias de liquidez.
### Cálculo o lógica de la medida
- **Qué expresa:** Diferencia entre cobros y pagos por periodo, y su acumulación desde el inicio del ejercicio.
- **Lógica:** 
  1. Calcular flujo de caja en cada mes (entradas menos salidas).
  2. Sumar de forma acumulada mes a mes para obtener la serie acumulada.
  3. Filtrar por periodo seleccionado (año / mes).

---

## Visual: Resultado financiero
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado neto financiero (ingresos menos gastos financieros) en el periodo seleccionado.
- **Funcionalidad:** Indica el impacto de operaciones financieras en el resultado global; útil para analizar coste de financiación y rentabilidad financiera.

---

## Visual: Impuestos y beneficios
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe de impuestos y su efecto en el beneficio del periodo.
- **Funcionalidad:** Mide carga fiscal y su influencia en los resultados netos; se emplea para evaluar la eficiencia fiscal y planificar provisiones.

---

## Visual: Desglose por subcuenta
- **Tipo:** Tabla / matriz
- **Qué muestra:** Detalle de importes por subcuenta financiera seleccionado.
- **Funcionalidad:** Permite analizar el detalle contable por subcuentas para auditoría y conciliación; sirve como punto de entrada para filtrar otras visualizaciones.

---

## Visual: Selector de año
- **Tipo:** Selector (slicer)
- **Qué muestra:** Años disponibles del calendario.
- **Funcionalidad:** Filtra todas las visualizaciones de la página por ejercicio fiscal seleccionado.

---

## Visual: Otros resultados
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultados no recurrentes o partidas clasificadas como “otros resultados” en la cuenta de pérdidas y ganancias.
- **Funcionalidad:** Ayuda a identificar efectos extraordinarios que distorsionan la comparativa operativa.

---

## Visual: Variación de provisiones
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Incremento o disminución de las provisiones en el periodo.
- **Funcionalidad:** Evaluación del ajuste por riesgo y contingencias; útil para comprobar política de provisiones y su efecto en resultados.

---

## Visual: Selector de epígrafe de cuenta de resultados
- **Tipo:** Selector (slicer) / lista
- **Qué muestra:** Epígrafes disponibles en la cuenta de resultados.
- **Funcionalidad:** Permite filtrar la vista por epígrafe contable concreto para analizar su evolución o desglose.

---

## Visual: Variación por ejercicio y epígrafe (jerarquía de fechas)
- **Tipo:** Gráfico combinado / matriz temporal
- **Qué muestra:** Variación de indicadores por año y epígrafe, con posible desagregación mensual y por subcuenta.
- **Funcionalidad:** Analiza variaciones interanuales y mensuales por epígrafe y subcuenta; sirve para diagnósticos de desviaciones presupuestarias.
### Cálculo o lógica de la medida
- **Qué expresa:** Cambio absoluto o relativo del epígrafe entre ejercicios o periodos comparados.
- **Lógica:** 
  1. Agregar importe por epígrafe y periodo.
  2. Calcular diferencia entre periodo actual y periodo de comparación (año anterior o periodo previo).
  3. Mostrar variación absoluta y/o porcentual.

---

## Visual: Activo total
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total del activo del balance en el periodo seleccionado.
- **Funcionalidad:** Indicador de tamaño de activo, útil para ratios de estructura y análisis de inmovilizado vs circulante.

---

## Visual: Resultados acumulados por mes (Resultados ejercicio acumulado)
- **Tipo:** Gráfico de líneas / área
- **Qué muestra:** Resultado del ejercicio por mes y su acumulado a lo largo del año.
- **Funcionalidad:** Permite ver la evolución del resultado y la tendencia acumulada para evaluar desempeño a lo largo del ejercicio.
### Cálculo o lógica de la medida
- **Qué expresa:** Resultado agregado mes a mes y acumulado desde inicio de ejercicio.
- **Lógica:** 
  1. Calcular resultado por mes.
  2. Sumar acumuladamente desde enero hasta el mes seleccionado.
  3. Filtrar por año seleccionado.

---

## Visual: Variación EBITDA
- **Tipo:** KPI / gráfico de barras
- **Qué muestra:** Cambio del EBITDA en el periodo seleccionado o su evolución temporal.
- **Funcionalidad:** Mide la variación de la eficiencia operativa antes de amortizaciones, impuestos y resultados financieros; permite comparaciones operativas.

---

## Visual: Selector de mes
- **Tipo:** Selector (slicer)
- **Qué muestra:** Lista de meses.
- **Funcionalidad:** Filtra visualizaciones temporales por mes concreto o por rango de meses.

---

## Visual: Activo corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total del activo corriente en el periodo seleccionado.
- **Funcionalidad:** Evaluación de liquidez y ciclo operativo corto; se utiliza en indicadores de capital circulante.

---

## Visual: Otros gastos de explotación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Partidas clasificadas como otros gastos de explotación.
- **Funcionalidad:** Permite identificar costes operativos no recurrentes o de soporte no ligados a ventas directas.

---

## Visual: Flujo de caja (CashFlow)
- **Tipo:** KPI / serie temporal
- **Qué muestra:** Flujo de caja del periodo (no necesariamente acumulado).
- **Funcionalidad:** Ver la capacidad de generación de efectivo en el periodo y su comparación con meses anteriores.

---

## Visual: Compras
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de compras en el periodo.
- **Funcionalidad:** Seguimiento de coste de aprovisionamiento y control de gasto de compras.

---

## Visual: Ventas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de ventas en el periodo.
- **Funcionalidad:** Indicador principal de actividad comercial; se usa para calcular márgenes y comparativas temporales.

---

## Visual: Selector de cliente
- **Tipo:** Selector (slicer) / lista
- **Qué muestra:** Clientes disponibles.
- **Funcionalidad:** Filtra las visualizaciones por cliente para analizar venta, cobros y posición individual.

---

## Visual: Activo no corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total del activo no corriente (inmovilizado) en el periodo.
- **Funcionalidad:** Señala la inversión en activos a largo plazo y su peso en la estructura patrimonial.

---

## Visual: Tesorería disponible
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Disponible en tesorería (cash y equivalentes) en el periodo.
- **Funcionalidad:** Indicador de liquidez inmediata para la toma de decisiones financieras.

---

## Visual: Margen neto
- **Tipo:** KPI / tarjeta / serie temporal
- **Qué muestra:** Margen neto del periodo y/o su evolución acumulada.
- **Funcionalidad:** Mide la rentabilidad final sobre ventas; útil para comparativa con objetivos y para seguimiento estratégico.
### Cálculo o lógica de la medida
- **Qué expresa:** Porcentaje o importe que queda como beneficio neto tras todos los costes e impuestos.
- **Lógica:** 
  1. Calcular resultado neto del periodo.
  2. Dividir por ventas del mismo periodo para obtener porcentaje.
  3. Opcionalmente presentar acumulado desde inicio de ejercicio.

---

## Visual: Resultado del ejercicio
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado neto final del ejercicio en el periodo seleccionado.
- **Funcionalidad:** Indicador de rentabilidad global; sirve como referencia en comparativas interanuales.

---

## Visual: Existencias
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor de las existencias en el periodo.
- **Funcionalidad:** Control de inventario y su impacto en capital circulante; importante para análisis de rotación de stock.

---

## Visual: Ventas acumuladas (Ventas NPG2 acumulado)
- **Tipo:** Gráfico de líneas / área
- **Qué muestra:** Ventas por mes y su acumulado en el ejercicio (versión NPG2).
- **Funcionalidad:** Permite monitorizar el cumplimiento de objetivos de ventas y la evolución acumulada a lo largo del año.
### Cálculo o lógica de la medida
- **Qué expresa:** Ventas acumuladas desde inicio de ejercicio hasta el periodo seleccionado.
- **Lógica:** 
  1. Sumar ventas mensuales hasta el mes seleccionado.
  2. Mantener consistencia en la definición NPG2 (ventas netas/ajustadas según política interna).

---

## Visual: Selector de empleado
- **Tipo:** Selector (slicer)
- **Qué muestra:** Empleados.
- **Funcionalidad:** Filtra datos relacionados con gastos de personal u otros indicadores por empleado.

---

## Visual: Deudas a corto plazo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de deudas a corto plazo (pasivo circulante).
- **Funcionalidad:** Evaluación de obligaciones a corto plazo y presión sobre tesorería.

---

## Visual: Compras NPG
- **Tipo:** KPI / tarjeta / serie
- **Qué muestra:** Compras ajustadas según la definición NPG.
- **Funcionalidad:** Seguimiento del consumo de proveedores ajustado por criterios internos de contabilización.

---

## Visual: Proveedores
- **Tipo:** Selector (slicer) / tabla
- **Qué muestra:** Lista de proveedores o detalle por proveedor.
- **Funcionalidad:** Filtrado por proveedor para analizar compras, vencimientos y saldos.

---

## Visual: Selector de empresa
- **Tipo:** Selector (slicer)
- **Qué muestra:** Empresas o entidades del grupo consolidadas.
- **Funcionalidad:** Cambia el contexto del informe a la empresa seleccionada para análisis por entidad.

---

## Visual: Resultado de explotación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado operativo antes de resultados financieros e impuestos.
- **Funcionalidad:** Medida de rentabilidad operativa y eficiencia del negocio principal.

---

## Visual: Pasivo no corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de pasivos a largo plazo.
- **Funcionalidad:** Evalúa endeudamiento a largo plazo y estructura financiera estable.

---

## Visual: Gastos financieros
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Coste financiero del periodo (intereses y otros gastos financieros).
- **Funcionalidad:** Permite evaluar coste de la deuda y su impacto en la rentabilidad neta.

---

## Visual: Disponible (liquidez inmediata)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe disponible en cuentas liquidas.
- **Funcionalidad:** Medida de liquidez inmediata para operaciones diarias.

---

## Visual: Margen neto y acumulado por mes
- **Tipo:** Gráfico combinado (margen por mes y acumulado)
- **Qué muestra:** Margen neto desglosado por mes y su acumulado anual.
- **Funcionalidad:** Analizar evolución del margen mensual y comprobar tendencia acumulada.
### Cálculo o lógica de la medida
- **Qué expresa:** Margen neto por mes y suma acumulada desde inicio de ejercicio.
- **Lógica:** 
  1. Calcular margen neto mensual (resultado neto / ventas).
  2. Acumular mensualmente para la serie acumulada.

---

## Visual: Ingresos de explotación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Ingresos relacionados con la actividad principal.
- **Funcionalidad:** Indicador de la capacidad de generar ingresos por la operativa principal.

---

## Visual: Selector de ejercicio
- **Tipo:** Selector (slicer)
- **Qué muestra:** Ejercicios disponibles.
- **Funcionalidad:** Filtra la página por ejercicio contable (año fiscal).

---

## Visual: Margen bruto y acumulado por mes
- **Tipo:** Gráfico de líneas / área
- **Qué muestra:** Margen bruto mensual y su acumulado en el ejercicio.
- **Funcionalidad:** Monitorizar rentabilidad comercial básica antes de gastos operativos.
### Cálculo o lógica de la medida
- **Qué expresa:** Diferencia entre ventas y coste de ventas por periodo y su acumulado.
- **Lógica:** 
  1. Calcular margen bruto mensual.
  2. Calcular acumulado desde inicio de ejercicio.

---

## Visual: Selector de centro de coste
- **Tipo:** Selector (slicer) / lista
- **Qué muestra:** Centros de coste disponibles.
- **Funcionalidad:** Filtra análisis por centro de coste para distribuir gastos y responsabilidades.

---

## Visual: Selector de balance (IdBalance)
- **Tipo:** Selector (slicer) / lista
- **Qué muestra:** Versiones o identificadores del balance.
- **Funcionalidad:** Permite seleccionar diferentes balances configurados (por ejemplo, consolidado o por entidad).

---

## Visual: Flujo de caja acumulado por mes
- **Tipo:** Gráfico de líneas / área
- **Qué muestra:** Flujo de caja acumulado a lo largo del ejercicio por mes.
- **Funcionalidad:** Visualiza acumulación de liquidez y permite anticipar necesidades de tesorería.
### Cálculo o lógica de la medida
- **Qué expresa:** Suma acumulada del flujo de caja desde inicio de ejercicio.
- **Lógica:** 
  1. Sumar flujo mensual hasta el mes seleccionado.
  2. Reflejar tendencia acumulada.

---

## Visual: Resultado antes de impuestos
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado antes de impuestos en el periodo seleccionado.
- **Funcionalidad:** Indicador de rentabilidad antes de cargas fiscales; útil para planificación fiscal.

---

## Visual: Ventas NPG
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Ventas según definición NPG (posible ajuste interno).
- **Funcionalidad:** Seguimiento de ventas ajustadas por políticas contables internas.

---

## Visual: Deudas a largo plazo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de deudas a largo plazo.
- **Funcionalidad:** Valoración del apalancamiento a largo plazo y planificación financiera.

---

## Visual: Ventas NPG2 y acumulado
- **Tipo:** Gráfico de líneas / área
- **Qué muestra:** Ventas NPG2 por mes y su acumulado anual.
- **Funcionalidad:** Permite comparar versiones de ventas ajustadas y su evolución acumulada.
### Cálculo o lógica de la medida
- **Qué expresa:** Ventas NPG2 por periodo y acumulado desde inicio de ejercicio.
- **Lógica:** 
  1. Calcular ventas NPG2 mensuales.
  2. Sumar acumuladamente.

---

## Visual: Clientes (consolidado)
- **Tipo:** Selector (slicer) / tabla
- **Qué muestra:** Lista o detalle por cliente en el contexto del informe financiero.
- **Funcionalidad:** Filtrar por cliente para análisis de ventas, cobros y margen por cliente.

---

## Visual: Selector de trimestre
- **Tipo:** Selector (slicer)
- **Qué muestra:** Trimestres del calendario fiscal.
- **Funcionalidad:** Filtra análisis por trimestre para comparativas periódicas.

---

## Visual: Resultado de operaciones continuadas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado atribuible a operaciones continuadas (excluye resultados discontinuados).
- **Funcionalidad:** Mide la rentabilidad recurrente del negocio principal.

---

## Visual: Gastos de personal
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de gastos de personal en el periodo.
- **Funcionalidad:** Seguimiento de coste laboral como componente fijo de la estructura de costes.

---

## Visual: Resultados (ejercicio y acumulado)
- **Tipo:** Gráfico combinado / línea y acumulado
- **Qué muestra:** Resultados del ejercicio por mes y su acumulado.
- **Funcionalidad:** Comparativa entre resultado mensual y su tendencia acumulada para control de objetivos.

---

## Visual: Pasivo corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total del pasivo corriente.
- **Funcionalidad:** Indica obligaciones a corto plazo y necesidades de financiación.

---

## Visual: Ingresos financieros
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Ingresos financieros del periodo (rendimientos, intereses cobrados, etc.).
- **Funcionalidad:** Contrasta con gastos financieros para computar resultado financiero neto.

---

## Visual: Balance de situación (IdBalance)
- **Tipo:** Tabla / informe
- **Qué muestra:** Estructura del balance de situación según la configuración seleccionada.
- **Funcionalidad:** Permite inspeccionar activos y pasivos por epígrafe