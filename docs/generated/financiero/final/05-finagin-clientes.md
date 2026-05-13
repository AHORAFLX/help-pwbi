---

## Visual: Resultado antes de impuestos
- **Tipo:** KPI
- **Qué muestra:** Importe del resultado antes de impuestos para el periodo seleccionado.
- **Funcionalidad:** Proporciona una cifra rápida del beneficio o pérdida antes de impuestos; sirve como referencia para relacionar la rentabilidad operativa con otros indicadores financieros del panel.

---

## Visual: Activo no corriente
- **Tipo:** KPI
- **Qué muestra:** Valor total del activo no corriente (activos a largo plazo) para el periodo/filtro activo.
- **Funcionalidad:** Permite evaluar la estructura del activo a largo plazo y comparar su peso respecto al total del balance.

---

## Visual: Pendiente no vencido (resumen)
- **Tipo:** KPI
- **Qué muestra:** Importe total pendiente que aún no ha vencido (cobros a plazo no vencidos).
- **Funcionalidad:** Indicador de la liquidez futura a corto plazo; útil para anticipar flujos de cobro próximos.

---

## Visual: Ingresos de explotación
- **Tipo:** KPI
- **Qué muestra:** Ingresos procedentes de la actividad principal de la empresa en el periodo seleccionado.
- **Funcionalidad:** Medida principal de la capacidad de generar ingresos por la actividad operativa.

---

## Visual: Impuestos y beneficios
- **Tipo:** KPI
- **Qué muestra:** Importe neto de impuestos y beneficios (impuestos sobre resultados) para el periodo filtrado.
- **Funcionalidad:** Facilita la valoración del impacto fiscal sobre el resultado neto.

---

## Visual: Otros resultados
- **Tipo:** KPI
- **Qué muestra:** Resultado agregado de partidas clasificadas como otros resultados (no recurrentes o no operativos).
- **Funcionalidad:** Identifica aportaciones extraordinarias o no relacionadas directamente con la operativa.

---

## Visual: Deudas a largo plazo
- **Tipo:** KPI
- **Qué muestra:** Total de deudas y obligaciones financieras con vencimiento a largo plazo.
- **Funcionalidad:** Permite analizar la carga financiera a largo plazo y su impacto en la solvencia.

---

## Visual: Selector mensual (Nombre de mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Meses del calendario para filtrar el informe por mes.
- **Funcionalidad:** Filtra todas las visualizaciones del informe por mes seleccionado; útil para análisis temporal detallado por mes.

---

## Visual: Variación de provisiones
- **Tipo:** KPI
- **Qué muestra:** Cambio en el saldo de provisiones respecto al periodo comparado.
- **Funcionalidad:** Indica aumento o disminución de provisiones (riesgos, incobrables) y su efecto en resultados.

---

## Visual: Otros gastos de explotación
- **Tipo:** KPI
- **Qué muestra:** Total de otros gastos derivados de la explotación no incluidos en partidas principales.
- **Funcionalidad:** Ayuda a identificar costes operativos no centrales que afectan a la rentabilidad.

---

## Visual: Clientes (contador o selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de clientes para filtrar los datos por cliente.
- **Funcionalidad:** Permite segmentar el resto de visualizaciones por cliente seleccionado; esencial para análisis de cartera por cliente.

---

## Visual: Total activo
- **Tipo:** KPI
- **Qué muestra:** Suma total del activo del balance en el periodo/filtro vigente.
- **Funcionalidad:** Indicador global del tamaño del balance, usado para ratios de estructura financiera.

---

## Visual: Ingresos financieros
- **Tipo:** KPI
- **Qué muestra:** Ingresos derivados de actividades financieras (intereses, rendimientos) en el periodo seleccionado.
- **Funcionalidad:** Permite separar la contribución financiera de la operativa.

---

## Visual: Selector trimestral
- **Tipo:** selector (slicer)
- **Qué muestra:** Trimestres del año para filtrar el informe por trimestre.
- **Funcionalidad:** Facilita análisis por trimestres y comparativas estacionales.

---

## Visual: Detalle de cartera e vencimientos (tabla detallada de efectos)
- **Tipo:** gráfico (tabla)
- **Qué muestra:** Listado de efectos/facturas por cliente con estado de vencimiento, fechas de factura y vencimiento, tipo de efecto, importes totales, importes pagados y pendientes.
- **Funcionalidad:** Permite revisar la situación de cada factura/efecto de la cartera de clientes, identificar vencimientos próximos, evaluar cobros y localizar facturas impagadas o con incidencias. Sirve como fuente para conciliar saldos y preparar acciones de cobro.
### Cálculo o lógica de la medida
- **Qué expresa:** Saldos por efecto: importe total del efecto, importe abonado y saldo pendiente por efecto.
- **Lógica:**
  1. Mostrar cada registro de la cartera con columnas: cliente, fecha de factura, número de factura, fecha de vencimiento, tipo de efecto y estado.
  2. Calcular importe pendiente por efecto como diferencia entre importe total y sumatorio de abonos aplicados.
  3. Determinar estado de vencimiento comparando fecha de vencimiento con la fecha de análisis (vencido / no vencido).
  4. Permitir filtrado por cliente, estado, tipo de efecto y rango de fecha.

---

## Visual: Pendiente vencido (resumen)
- **Tipo:** KPI
- **Qué muestra:** Importe total pendiente que ya ha vencido.
- **Funcionalidad:** Indicador de riesgo de crédito y necesidad de acciones de cobro inmediatas.

---

## Visual: Patrimonio neto
- **Tipo:** KPI
- **Qué muestra:** Valor del patrimonio neto (fondos propios) en el balance.
- **Funcionalidad:** Mide la solvencia contable y sirve de base para ratios de capitalización y endeudamiento.

---

## Visual: Empleado (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empleados para filtrar o asignar responsables.
- **Funcionalidad:** Permite filtrar información por empleado responsable (por ejemplo, comercial o gestor de cuenta) para análisis de rendimiento o cartera asignada.

---

## Visual: Pasivo no corriente
- **Tipo:** KPI
- **Qué muestra:** Total del pasivo no corriente (obligaciones a largo plazo).
- **Funcionalidad:** Complementa el análisis de estructura financiera a largo plazo y la capacidad de endeudamiento sostenido.

---

## Visual: Selector de cliente (lista principal)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista principal de clientes para filtrar el informe.
- **Funcionalidad:** Selector principal para contextualizar todas las métricas y tablas en un cliente concreto.

---

## Visual: Resultado financiero
- **Tipo:** KPI
- **Qué muestra:** Resultado neto de las operaciones financieras (ingresos menos gastos financieros).
- **Funcionalidad:** Indica el efecto neto de la gestión financiera sobre el resultado global.

---

## Visual: Subcuenta (filtro)
- **Tipo:** selector (slicer)
- **Qué muestra:** Subcuentas contables para filtrar información financiera por segmento contable.
- **Funcionalidad:** Ayuda a analizar partidas concretas del plan contable sin tener que cruzar otras dimensiones.

---

## Visual: Identificador de balance (filtro)
- **Tipo:** selector (slicer)
- **Qué muestra:** Selección de versión o identificador del balance (IdBalance) para elegir la estructura o cierre contable.
- **Funcionalidad:** Permite comparar balances por versiones o cierres diferentes (por ejemplo, balances provisionales vs definitivos).

---

## Visual: Total pendiente (indicador global)
- **Tipo:** KPI
- **Qué muestra:** Suma total del importe pendiente de cobro en la cartera de clientes.
- **Funcionalidad:** Indicador principal de morosidad agregada; se utiliza para calcular ratios de cobertura y de riesgo.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de saldos pendientes por cobrar.
- **Lógica:**
  1. Suma de los importes pendientes de todos los efectos de la cartera.
  2. Puede segmentarse por estado de vencimiento o por cliente mediante los selectores del panel.

---

## Visual: Empresa (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empresas o sociedades dentro del grupo para filtrar el reporting.
- **Funcionalidad:** Permite cambiar el contexto entre empresas del grupo para análisis consolidado o por entidad.

---

## Visual: Pendiente respecto al total (porcentaje)
- **Tipo:** KPI
- **Qué muestra:** Porcentaje que representa el importe pendiente respecto al total relevante (por ejemplo, ventas o saldo total de cartera).
- **Funcionalidad:** Mide el peso relativo de la morosidad en relación con una base (ventas, cartera total), útil para evaluar evolución relativa del riesgo.
### Cálculo o lógica de la medida
- **Qué expresa:** Proporción de importe pendiente sobre una base total.
- **Lógica:**
  1. Dividir el importe pendiente entre la base definida (p.ej. ventas totales o saldo total).
  2. Expresarlo en porcentaje y aplicar el formato de porcentaje en la visual.

---

## Visual: Gastos financieros
- **Tipo:** KPI
- **Qué muestra:** Total de gastos financieros del periodo (intereses y costes financieros).
- **Funcionalidad:** Útil para evaluar carga financiera y su incidencia en resultados.

---

## Visual: Resultado del ejercicio
- **Tipo:** KPI
- **Qué muestra:** Resultado neto del ejercicio después de impuestos y ajustes.
- **Funcionalidad:** Indicador final de rentabilidad del periodo seleccionado.

---

## Visual: Selector de ejercicio (año contable)
- **Tipo:** selector (slicer)
- **Qué muestra:** Ejercicios/periodos contables disponibles para filtrar el informe.
- **Funcionalidad:** Cambia el contexto temporal de todas las visualizaciones al ejercicio seleccionado.

---

## Visual: Activo corriente
- **Tipo:** KPI
- **Qué muestra:** Total del activo corriente (activo a corto plazo).
- **Funcionalidad:** Permite valorar la liquidez inmediata y la composición del activo circulante.

---

## Visual: Ventas
- **Tipo:** KPI
- **Qué muestra:** Total de ventas en el periodo seleccionado.
- **Funcionalidad:** Indicador base para calcular ratios como morosidad relativa y cobertura de cartera.

---

## Visual: Total pasivo y patrimonio neto
- **Tipo:** KPI
- **Qué muestra:** Suma del patrimonio neto y pasivo (igual al total del activo).
- **Funcionalidad:** Control de balance y verificación de equilibrio contable; referencia para ratios de solvencia.

---

## Visual: Pasivo corriente
- **Tipo:** KPI
- **Qué muestra:** Total de pasivos corrientes con vencimiento a corto plazo.
- **Funcionalidad:** Indica obligaciones inmediatas y ayuda a medir la liquidez de corto plazo.

---

## Visual: Resultado de operaciones continuadas
- **Tipo:** KPI
- **Qué muestra:** Resultado neto de las operaciones que la empresa considera continuadas.
- **Funcionalidad:** Separa el impacto de operaciones recurrentes del de operaciones discontinuadas o extraordinarias.

---

## Visual: Disponible (liquidez inmediata)
- **Tipo:** KPI
- **Qué muestra:** Disponible en efectivo y equivalentes (tesorería inmediata).
- **Funcionalidad:** Medida directa de liquidez inmediata para cubrir necesidades de caja.

---

## Visual: Pendiente vencido del total (porcentaje)
- **Tipo:** KPI
- **Qué muestra:** Porcentaje del importe vencido respecto al total de la cartera.
- **Funcionalidad:** Indica intensidad de morosidad relativa y facilita comparativas periódicas.

---

## Visual: Tesorería
- **Tipo:** KPI
- **Qué muestra:** Saldo de tesorería global.
- **Funcionalidad:** Indica capacidad de pago a corto plazo y soporte para operaciones.

---

## Visual: Resultado de explotación
- **Tipo:** KPI
- **Qué muestra:** Resultado operativo antes de resultados financieros e impuestos.
- **Funcionalidad:** Mide la rentabilidad derivada del negocio principal.

---

## Visual: Deudas a corto plazo
- **Tipo:** KPI
- **Qué muestra:** Total de deudas y obligaciones con vencimiento a corto plazo.
- **Funcionalidad:** Sirve para evaluar presión financiera inmediata y necesidades de refinanciación.

---

## Visual: Amortizaciones
- **Tipo:** KPI
- **Qué muestra:** Importe de amortizaciones del periodo.
- **Funcionalidad:** Refleja la carga por depreciación de activos y su impacto en resultados y en el valor neto contable.

---

## Visual: Compras
- **Tipo:** KPI
- **Qué muestra:** Total de compras registradas en el periodo.
- **Funcionalidad:** Indicador de consumo y rotación de aprovisionamientos, útil en análisis de margen.

---

## Visual: Existencias
- **Tipo:** KPI
- **Qué muestra:** Valor de existencias/stock al cierre del periodo filtrado.
- **Funcionalidad:** Control de inventario y su impacto en el activo corriente.

---

## Visual: Selector de cuenta de resultados (IdBalance)
- **Tipo:** selector (slicer)
- **Qué muestra:** Identificadores de configuraciones de cuentas de resultados para seleccionar estructura de informe de resultados.
- **Funcionalidad:** Permite alternar entre diferentes estructuras o versiones del estado de resultados.

---

## Visual: Distribución de pendiente por cliente (gráfico por cliente: pendiente / no vencido / vencido)
- **Tipo:** gráfico
- **Qué muestra:** Distribución del importe pendiente por cliente, con desagregación entre pendiente no vencido y pendiente vencido.
- **Funcionalidad:** Facilita identificar clientes con mayor exposición y priorizar acciones de cobro.
### Cálculo o lógica de la medida
- **Qué expresa:** Estado de la cartera por cliente.
- **Lógica:**
  1. Para cada cliente, sumar los importes pendientes.
  2. Separar esos importes según estado de vencimiento (vencido vs no vencido).
  3. Representar en barras o columnas apiladas para comparar magnitudes entre clientes.

---

## Visual: Selector de año (calendario)
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario para filtrar el informe.
- **Funcionalidad:** Cambia el contexto temporal entre años completos para comparativas anuales.

---

## Visual: Gastos de personal
- **Tipo:** KPI
- **Qué muestra:** Total de gastos de personal en el periodo seleccionado.
- **Funcionalidad:** Permite analizar el peso de la masa salarial en los costes operativos.

---

## Visual: Proveedores
- **Tipo:** KPI o selector (según contexto de uso)
- **Qué muestra:** Listado o total relacionado con proveedores; en modo selector permite filtrar, en modo KPI muestra importe total asociado.
- **Funcionalidad:** Si es selector, filtra por proveedor; si es KPI, sirve para comparar pasivos con proveedores frente a cartera de clientes.

---

## Visual: Pendiente no vencido (detalle financiero)
- **Tipo:** KPI
- **Qué muestra:** Importe total pendiente que todavía no ha alcanzado la fecha de vencimiento.
- **Funcionalidad:** Estimación de flujos de cobro futuros a corto plazo.

---

## Visual: Centros de coste (descripción)
- **Tipo:** selector (slicer)
- **Qué muestra:** Centros de coste disponibles para filtrar los datos por área o departamento.
- **Funcionalidad:** Permite segmentar costes e ingresos por centro, facilitando análisis de responsabilidad.

---

## Visual: Incobrable
- **Tipo:** KPI
- **Qué muestra:** Importe clasificado como incobrable (provisión o pérdida esperada).
- **Funcionalidad:** Indica el importe de riesgo que ya se considera pérdida y permite ajustar provisiones y resultados.

---