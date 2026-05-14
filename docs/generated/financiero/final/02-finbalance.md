## Visual: Resultado antes de impuestos
- **Tipo:** KPI
- **Qué muestra:** Importe neto del resultado antes de impuestos para el periodo seleccionado.
- **Funcionalidad:** Permite monitorizar la rentabilidad previa a impuestos; se utiliza como indicador principal para análisis de beneficios y comparación entre periodos.

---

## Visual: Balance de situación (selector de balance)
- **Tipo:** selector (slicer) / filtro de dimensión
- **Qué muestra:** Permite seleccionar el balance o la versión del balance (Id de balance) a analizar.
- **Funcionalidad:** Filtra todas las visualizaciones de la página para mostrar los datos del balance seleccionado.

---

## Visual: Subcuentas financieras
- **Tipo:** tabla / detalle
- **Qué muestra:** Listado de subcuentas contables con sus importes asociados.
- **Funcionalidad:** Desglosa el balance por subcuenta para análisis de detalle y conciliación contable.

---

## Visual: Patrimonio neto
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor total del patrimonio neto en el periodo o ejercicio seleccionado.
- **Funcionalidad:** Indicador clave de la situación patrimonial de la entidad; sirve para evaluar solvencia y composición del pasivo.

---

## Visual: Compras
- **Tipo:** KPI / métrica
- **Qué muestra:** Total de compras registradas en el periodo seleccionado.
- **Funcionalidad:** Utilizado para controlar coste de aprovisionamiento y analizar variaciones de compras por periodo.

---

## Visual: Deudas a corto plazo (Proveedores / pasivo C/P)
- **Tipo:** KPI / métrica
- **Qué muestra:** Importe de obligaciones financieras o pasivos a corto plazo.
- **Funcionalidad:** Indica la carga de deuda inmediata y ayuda en la gestión de liquidez.

---

## Visual: Activo corriente
- **Tipo:** KPI / métrica
- **Qué muestra:** Total del activo corriente disponible en el periodo seleccionado.
- **Funcionalidad:** Sirve para análisis de liquidez y cálculo de ratios cortoplacistas.

---

## Visual: Gastos financieros
- **Tipo:** KPI / métrica
- **Qué muestra:** Importe de gastos financieros (intereses y costes asociados a financiación).
- **Funcionalidad:** Permite evaluar coste de la deuda y su impacto en la cuenta de resultados.

---

## Visual: Patrimonio Neto (detalle combinado)
- **Tipo:** tabla / métrica
- **Qué muestra:** Desglose o valor combinado del patrimonio neto por dimensión relevante.
- **Funcionalidad:** Facilita ver la composición del patrimonio e identificar variaciones por centro o entidad.

---

## Visual: Evolución Pasivo Total por mes/año
- **Tipo:** gráfico de líneas / barras temporal
- **Qué muestra:** Serie temporal del pasivo total y su acumulado por mes y año.
- **Funcionalidad:** Permite analizar la tendencia de las obligaciones totales y comparar valores acumulados a lo largo del año.

---

## Visual: Clientes (saldo / impacto)
- **Tipo:** KPI / métrica
- **Qué muestra:** Total de cartera de clientes o saldo de clientes en el periodo seleccionado.
- **Funcionalidad:** Control de exposición comercial y análisis de impagados o ventas a crédito.

---

## Visual: Pasivo Total acumulado por mes
- **Tipo:** gráfico de columnas acumuladas / área
- **Qué muestra:** Acumulado del pasivo total a lo largo de los meses del año.
- **Funcionalidad:** Visualiza cómo se concentra la deuda a lo largo del ejercicio y facilita comparativas mensuales.

---

## Visual: Resultado del ejercicio
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado neto del ejercicio después de impuestos.
- **Funcionalidad:** Indicador final de rentabilidad; base para análisis de distribución de beneficios y reservas.

---

## Visual: Gastos de personal
- **Tipo:** KPI / métrica
- **Qué muestra:** Total de gastos de personal contabilizados en el periodo.
- **Funcionalidad:** Permite controlar la masa salarial como componente clave de costes fijos.

---

## Visual: Proveedores (serie temporal)
- **Tipo:** gráfico temporal por mes/año
- **Qué muestra:** Evolución del saldo de proveedores por mes y año.
- **Funcionalidad:** Analiza comportamiento de pagos a proveedores y necesidades de tesorería operativa.

---

## Visual: Mes (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Selector de mes por nombre de mes.
- **Funcionalidad:** Filtra las visualizaciones temporales y KPIs al mes elegido.

---

## Visual: Variación por ejercicio y epígrafe (matriz temporal)
- **Tipo:** matriz / tabla dinámica con jerarquía temporal
- **Qué muestra:** Variación anual por epígrafe de balance con detalle por fecha y subcuenta.
- **Funcionalidad:** Facilita comparar epígrafes de balance entre ejercicios y detectar partidas con cambios significativos.
### Cálculo o lógica de la medida
- **Qué expresa:** Variación interanual o entre ejercicios de cada epígrafe.
- **Lógica:** 
  - Agrupa por ejercicio (año) y epígrafe.
  - Calcula importe por epígrafe en el ejercicio actual y en el anterior.
  - Obtiene diferencia absoluta y porcentaje de variación.

---

## Visual: Pasivo corriente
- **Tipo:** KPI / métrica
- **Qué muestra:** Total del pasivo corriente (obligaciones a corto plazo).
- **Funcionalidad:** Indicador clave para evaluar la necesidad de financiación a corto plazo.

---

## Visual: Patrimonio Neto Acumulado por periodo
- **Tipo:** gráfico temporal acumulado
- **Qué muestra:** Evolución acumulada del patrimonio neto por mes y año.
- **Funcionalidad:** Permite observar la formación de capital propio a lo largo del ejercicio.

---

## Visual: Selector de cuentas de resultados (IdBalance)
- **Tipo:** selector / filtro
- **Qué muestra:** Permite seleccionar la configuración de cuenta de resultados asociada a un IdBalance.
- **Funcionalidad:** Filtra las visualizaciones relacionadas con cuenta de resultados para el IdBalance elegido.

---

## Visual: Deudas largo plazo
- **Tipo:** KPI / métrica
- **Qué muestra:** Total de deudas y obligaciones a largo plazo.
- **Funcionalidad:** Evalúa la estructura de financiación a largo plazo y su impacto en la solvencia.

---

## Visual: Otros resultados
- **Tipo:** KPI / métrica
- **Qué muestra:** Total de resultados no recurrentes o clasificables como “otros”.
- **Funcionalidad:** Identificar impactos extraordinarios que afectan al resultado neto.

---

## Visual: Pasivo corriente (detalle por epígrafe)
- **Tipo:** tabla / desglose
- **Qué muestra:** Desglose del pasivo corriente por partidas o epígrafes.
- **Funcionalidad:** Permite identificar componentes del pasivo corriente y priorizar su gestión.

---

## Visual: Existencias
- **Tipo:** KPI / métrica
- **Qué muestra:** Valor de las existencias o inventarios en el periodo seleccionado.
- **Funcionalidad:** Control de inventario y análisis de rotación de stock.

---

## Visual: Selector de ejercicio
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de ejercicios disponibles para filtrar el informe.
- **Funcionalidad:** Cambia el contexto temporal de todas las visualizaciones a un ejercicio concreto.

---

## Visual: Clientes por periodo y acumulado
- **Tipo:** gráfico de líneas / columnas temporal
- **Qué muestra:** Serie temporal del saldo de clientes y su acumulado por mes y año.
- **Funcionalidad:** Analizar comportamiento comercial y evolución de las cuentas por cobrar.

---

## Visual: Ventas
- **Tipo:** KPI / métrica
- **Qué muestra:** Total de ventas registradas en el periodo seleccionado.
- **Funcionalidad:** Indicador principal de ingresos operativos; base para margenes y análisis comercial.

---

## Visual: Resultado operaciones continuadas
- **Tipo:** KPI / métrica
- **Qué muestra:** Resultado atribuible a operaciones continuadas antes de resultados extraordinarios.
- **Funcionalidad:** Ayuda a diferenciar la rentabilidad operativa recurrente de la no recurrente.

---

## Visual: Ingresos de explotación
- **Tipo:** KPI / métrica
- **Qué muestra:** Total de ingresos derivados de la actividad principal de la empresa.
- **Funcionalidad:** Base para cálculo de margen bruto y análisis de la capacidad generadora de ingresos.

---

## Visual: Clientes acumulado (serie mensual)
- **Tipo:** gráfico temporal acumulado
- **Qué muestra:** Clientes (o saldo de clientes) en formato acumulado por mes.
- **Funcionalidad:** Visualiza la evolución acumulada de la cartera comercial a lo largo del ejercicio.

---

## Visual: Centros de coste (selector)
- **Tipo:** selector / filtro
- **Qué muestra:** Lista de centros de coste para filtrar por unidad organizativa.
- **Funcionalidad:** Permite segmentar KPIs y balances por centro de coste para análisis por unidad.

---

## Visual: Empresa (selector)
- **Tipo:** selector / filtro
- **Qué muestra:** Selector de empresa o entidad consolidada.
- **Funcionalidad:** Filtra el informe por empresa para análisis por compañía dentro del grupo.

---

## Visual: Amortizaciones
- **Tipo:** KPI / métrica
- **Qué muestra:** Total de amortizaciones contabilizadas en el periodo.
- **Funcionalidad:** Control del gasto no monetario por depreciación de activos y su impacto en resultados.

---

## Visual: Solvencia
- **Tipo:** KPI / ratio
- **Qué muestra:** Indicador de solvencia global que relaciona activo y pasivo.
- **Funcionalidad:** Evaluación rápida de la capacidad de la empresa para cumplir con sus obligaciones a largo plazo.
### Cálculo o lógica de la medida
- **Qué expresa:** Grado de cobertura del pasivo por el activo total.
- **Lógica:** 
  - Divide el activo total entre el pasivo total.
  - Resultado mayor que 1 indica que el activo cubre completamente el pasivo.

---

## Visual: Variación patrimonial por ejercicio y epígrafe
- **Tipo:** matriz / análisis temporal
- **Qué muestra:** Variación anual de los epígrafes vinculados a patrimonio neto y pasivo.
- **Funcionalidad:** Identificar cambios en la estructura de patrimonio y pasivo entre ejercicios.

---

## Visual: Activo total acumulado por mes
- **Tipo:** gráfico temporal acumulado
- **Qué muestra:** Evolución acumulada del activo total por mes y año.
- **Funcionalidad:** Control de crecimiento o reducción de activos a lo largo del ejercicio.

---

## Visual: Deudas largo plazo (detalle)
- **Tipo:** KPI / métrica
- **Qué muestra:** Importe de deudas a largo plazo desagregado o total.
- **Funcionalidad:** Permite analizar la estructura de pasivo a largo plazo.

---

## Visual: Ratio de endeudamiento
- **Tipo:** KPI / ratio
- **Qué muestra:** Proporción entre deuda total y fondos propios.
- **Funcionalidad:** Mide el apalancamiento financiero y el riesgo asociado a la deuda.
### Cálculo o lógica de la medida
- **Qué expresa:** Nivel de deuda en relación al patrimonio neto.
- **Lógica:** 
  - Divide el pasivo total entre el patrimonio neto.
  - Proporciona una lectura de cuántas unidades de deuda hay por unidad de capital propio.

---

## Visual: Empleados (selector)
- **Tipo:** selector / filtro
- **Qué muestra:** Lista de empleados o número de empleados según dimensión.
- **Funcionalidad:** Filtra o segmenta indicadores por responsables u recursos humanos.

---

## Visual: Total activo
- **Tipo:** KPI / métrica
- **Qué muestra:** Total del activo en el balance.
- **Funcionalidad:** Indicador clave de la dimensión patrimonial de la empresa.

---

## Visual: Liquidez
- **Tipo:** KPI / ratio
- **Qué muestra:** Indicador de capacidad de cubrir obligaciones a corto plazo.
- **Funcionalidad:** Uso para evaluar solvencia inmediata y necesidades de tesorería.
### Cálculo o lógica de la medida
- **Qué expresa:** Relación entre activos corrientes y pasivos corrientes.
- **Lógica:** 
  - Divide activo corriente entre pasivo corriente.
  - Un valor superior a 1 indica cobertura de obligaciones a corto plazo.

---

## Visual: Otros gastos de explotación
- **Tipo:** KPI / métrica
- **Qué muestra:** Total de gastos operativos distintos a personal y amortizaciones.
- **Funcionalidad:** Permite controlar costes operativos variables y evaluar eficiencia.

---

## Visual: Activo total y sus desagregados por mes/año
- **Tipo:** gráfico temporal / combinación
- **Qué muestra:** Serie temporal del activo total y desgloses acumulados por mes y año.
- **Funcionalidad:** Analizar la dinámica del balance y la concentración de activos.

---

## Visual: Tesorería (serie y acumulado)
- **Tipo:** gráfico temporal / acumulado
- **Qué muestra:** Tesorería disponible y su acumulado por mes y año.
- **Funcionalidad:** Seguimiento de caja y equivalentes; esencial para gestión de liquidez operativa.

---

## Visual: Activo no corriente
- **Tipo:** KPI / métrica
- **Qué muestra:** Total de activos no corrientes (inmovilizado).
- **Funcionalidad:** Analizar inversión en activos a largo plazo y su depreciación prevista.

---

## Visual: Activo corriente (detalle)
- **Tipo:** KPI / métrica
- **Qué muestra:** Total del activo corriente con posible desglose.
- **Funcionalidad:** Evaluación de recursos a corto plazo disponibles para la operativa.

---

## Visual: Proveedores por mes (serie)
- **Tipo:** gráfico temporal por mes/año
- **Qué muestra:** Evolución del saldo de proveedores por mes y año.
- **Funcionalidad:** Seguimiento de pagos y plazo medio a proveedores.

---

## Visual: Fondo de maniobra
- **Tipo:** KPI / métrica
- **Qué muestra:** Diferencia entre activo corriente y pasivo corriente.
- **Funcionalidad:** Indicador de estabilidad operativa a corto plazo; muestra exceso o déficit de circulante.
### Cálculo o lógica de la medida
- **Qué expresa:** Capacidad para financiar la operativa con recursos corrientes.
- **Lógica:** 
  - Resta pasivo corriente al activo corriente.
  - Resultado positivo indica disponibilidad neta a corto plazo.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Selector por año del calendario.
- **Funcionalidad:** Filtra todas las visualizaciones por año fiscal.

---

## Visual: Proveedores (total)
- **Tipo:** KPI / métrica
- **Qué muestra:** Total de obligaciones con proveedores.
- **Funcionalidad:** Control del pasivo comercial y análisis de necesidades de pago.

---

## Visual: Activo no corriente (detalle)
- **Tipo:** tabla / desglose
- **Qué muestra:** Desglose del inmovilizado por epígrafes o subcuentas.
- **Funcionalidad:** Permite identificar partidas significativas de inversión a largo plazo.

---

## Visual: Impuestos / beneficios
- **Tipo:** KPI / métrica
- **Qué muestra:** Importe de impuestos sobre beneficios o cargas fiscales del periodo.
- **Funcionalidad:** Evaluación del impacto fiscal en el resultado del ejercicio.

---

## Visual: Disponible (tesorería líquida)
- **Tipo:** KPI / métrica
- **Qué muestra:** Tesorería inmediata disponible (efectivo y equivalentes).
- **Funcionalidad:** Indicador de liquidez inmediata para pagos urgentes.

---

## Visual: Pasivo no corriente
- **Tipo:** KPI / métrica
- **Qué muestra:** Total del pasivo no corriente (deudas y obligaciones a largo plazo).
- **Funcionalidad:** Análisis de la estructura financiera a largo plazo y riesgos asociados.

---

## Visual: Resultado de explotación
- **Tipo:** KPI / métrica
- **Qué muestra:** Resultado operativo antes de resultados financieros y extraordinarios.
- **Funcionalidad:** Medida de la rentabilidad de la actividad principal de la empresa.

---

## Visual: Patrimonio Neto (serie y acumulado)
- **Tipo:** gráfico temporal acumulado
- **Qué muestra:** Evolución del patrimonio neto y su acumulado por mes y año.
- **Funcionalidad:** Visualiza la creación de recursos propios y su evolución dentro del ejercicio.

---

## Visual: Tesorería acumulada por mes
- **Tipo:** gráfico temporal acumulado
- **Qué muestra:** Tesorería acumulada por mes, mostrando tendencia de caja.
- **Funcionalidad:** Ayuda a prever necesidades de liquidez y planificar pagos.

---

## Visual: Total PN y Pasivo
- **Tipo:** KPI / métrica combinada
- **Qué muestra:** Suma del patrimonio neto más pasivo (pasivo total + patrimonio).
- **Funcionalidad:** Verifica que el total de pasivos y patrimonio iguala al activo total; control de equilibrio contable.

---

## Visual: Ingresos financieros
- **Tipo:** KPI / métrica
- **Qué muestra:** Total de ingresos financieros (rendimientos, intereses cobrados).
- **Funcionalidad:** Complemento del resultado financiero para análisis de resultados no operativos.

---

## Visual: Deudas corto plazo
- **Tipo:** KPI / métrica
- **Qué muestra:** Total de deudas a corto plazo (obligaciones vencibles en el periodo próximo).
- **Funcionalidad:** Control de vencimientos próximos y planificación de tesorería.

---

## Visual: Selector por trimestre
- **Tipo:** selector (slicer)
- **Qué muestra:** Selector del trimestre del calendario.
- **Funcionalidad:** Filtra visualizaciones por trimestre para análisis estacional.

---

## Visual: Variación en provisiones
- **Tipo:** KPI / métrica
- **Qué muestra:** Cambio en las provisiones registradas en el periodo.
- **Funcionalidad:** Evaluación de ajustes por contingencias y su impacto en resultados.

---

## Visual: Tesorería (métrica)
- **Tipo:** KPI / métrica
- **Qué muestra:** Valor de tesorería operativa en el periodo seleccionado.
- **Funcionalidad:** Control puntual de la caja disponible.

---

## Visual: