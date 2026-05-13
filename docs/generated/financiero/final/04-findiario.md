## Visual: Cuenta de resultados (líneas agrupadas)

- **Tipo:** gráfico / tabla resumen
- **Qué muestra:** Desglose de las partidas de la cuenta de resultados agrupadas por su código/clave de balance. Presenta las partidas de ingresos y gastos que conforman el resultado del ejercicio.
- **Funcionalidad:** Permite analizar la composición del resultado operativo y no operativo, identificar partidas relevantes y filtrar o cruzar con otras selecciones temporales o por centro de coste.

---

## Visual: Selector de mes

- **Tipo:** selector (slicer)
- **Qué muestra:** Los nombres de los meses del calendario fiscal.
- **Funcionalidad:** Filtra todas las visualizaciones del informe por mes seleccionado para ver resultados y saldos en el periodo mensual.

---

## Visual: Resultado del ejercicio (total)

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado neto del ejercicio (beneficio o pérdida) para el periodo seleccionado.
- **Funcionalidad:** Indica de forma inmediata la rentabilidad acumulada en el periodo filtrado. Sirve como punto de referencia para comparar con otras métricas (ventas, gastos, tesorería).

---

## Visual: Subcuentas financieras (listado)

- **Tipo:** tabla / selector
- **Qué muestra:** Listado de subcuentas contables o categorías de cuenta para filtrar/seleccionar al detalle.
- **Funcionalidad:** Permite seleccionar subcuentas para revisar apuntes asociados o agregar filtros a los análisis de resultados y balance.

---

## Visual: Gastos de personal (total)

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de los gastos de personal en el periodo seleccionado.
- **Funcionalidad:** Facilita el seguimiento del coste de personal como componente de la cuenta de resultados y su impacto en el margen.

---

## Visual: Compras (total)

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de las compras registradas en el periodo seleccionado.
- **Funcionalidad:** Control del gasto en compras para evaluar consumo de inventario y su relación con las ventas y existencias.

---

## Visual: Disponible (tesorería inmediata)

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Saldo disponible en cuentas líquidas (tesorería) para el periodo seleccionado.
- **Funcionalidad:** Indicador de liquidez inmediata, útil para decisiones de pago y gestión de caja.

---

## Visual: Selector de trimestre

- **Tipo:** selector (slicer)
- **Qué muestra:** Trimestres del año fiscal.
- **Funcionalidad:** Filtra el informe por trimestre para análisis estacionales y comparativos trimestrales.

---

## Visual: Balance de situación (líneas agrupadas)

- **Tipo:** gráfico / tabla resumen
- **Qué muestra:** Desglose de las partidas del balance por sus agrupaciones principales (activo, pasivo, patrimonio).
- **Funcionalidad:** Permite revisar la estructura patrimonial de la entidad y comparar partidas de activo y pasivo en el periodo filtrado.

---

## Visual: Patrimonio neto (total)

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe del patrimonio neto en el momento o periodo seleccionado.
- **Funcionalidad:** Indica la solvencia contable y la posición neta de la empresa; usado para análisis de ratio y estructura de capital.

---

## Visual: Total activo

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma del activo total en el balance para el periodo o fecha seleccionada.
- **Funcionalidad:** Referencia para comparar con el pasivo y calcular ratios como activo/pasivo y estructura financiera.

---

## Visual: Activo corriente

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe del activo corriente (liquidez a corto plazo) en el periodo o fecha seleccionada.
- **Funcionalidad:** Evalúa la capacidad de la empresa para atender obligaciones a corto plazo y gestionar circulante.

---

## Visual: Pasivo no corriente

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe del pasivo a largo plazo registrado en el periodo o fecha seleccionada.
- **Funcionalidad:** Permite analizar compromisos financieros a largo plazo y su efecto en la estructura de capital.

---

## Visual: Otros resultados

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Partidas de resultados extraordinarios o fuera de la actividad principal que afectan al resultado neto.
- **Funcionalidad:** Ayuda a distinguir el resultado recurrente del extraordinario para análisis de sostenibilidad del beneficio.

---

## Visual: Total pasivo y patrimonio

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma del pasivo más el patrimonio neto, equivalente al activo total del balance.
- **Funcionalidad:** Verificación de equilibrio contable y referencia para auditorías internas o informes financieros.

---

## Visual: Pasivo corriente

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe del pasivo a corto plazo en el periodo o fecha seleccionada.
- **Funcionalidad:** Control de obligaciones próximas a vencimiento y planificación de pagos.

---

## Visual: Activo no corriente

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe del activo no corriente (inmovilizado) en la fecha o periodo seleccionado.
- **Funcionalidad:** Seguimiento de inversiones a largo plazo y valoración del inmovilizado en balances.

---

## Visual: Selector de clientes

- **Tipo:** selector (slicer) / tabla
- **Qué muestra:** Listado de clientes para filtrar ventas, cobros y cuentas por cobrar.
- **Funcionalidad:** Permite focalizar el análisis en clientes específicos y cruzar con ventas, saldos y antigüedad.

---

## Visual: Resultado de operaciones continuadas

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado atribuido a las operaciones continuadas excluyendo resultados extraordinarios.
- **Funcionalidad:** Indicador clave para evaluar la rentabilidad operativa recurrente de la empresa.

---

## Visual: Detalle de apuntes contables (libro diario)

- **Tipo:** tabla detallada
- **Qué muestra:** Registro de apuntes contables con columnas funcionales: subcuenta, número de apunte, proceso, asiento, documento, fecha, concepto, contrapartida, importe en debe, importe en haber y saldo.
- **Funcionalidad:** Permite revisar el libro diario, rastrear asientos individuales, validar comprobantes y conciliar saldos.
  
### Cálculo o lógica de la medida
- **Qué expresa:** Saldo por apunte o por subcuenta sobre la ventana temporal seleccionada.
- **Lógica:** 
  1. Para cada apunte se muestran los importes de debe y haber.
  2. El saldo se obtiene como diferencia acumulada (Debe − Haber) o según la convención contable definida por la entidad.
  3. El historial de saldos puede estar ordenado por fecha de asiento para seguimiento cronológico.

---

## Visual: Ventas (total)

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de ventas en el periodo seleccionado.
- **Funcionalidad:** Medida principal de actividad comercial; se usa para comparar con costes y calcular márgenes.

---

## Visual: Selector de ejercicio (año fiscal)

- **Tipo:** selector (slicer)
- **Qué muestra:** Ejercicios contables disponibles.
- **Funcionalidad:** Filtra todo el informe por ejercicio, facilitando análisis anuales y comparativos entre ejercicios.

---

## Visual: Variación de provisiones

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe de la variación registrada en provisiones durante el periodo.
- **Funcionalidad:** Permite controlar ajustes y provisiones que afectan al resultado y a la valoración del pasivo.

---

## Visual: Selector de empresa

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas o sociedades gestionadas en el modelo.
- **Funcionalidad:** Filtra datos por entidad para análisis multiempresario y consolidado por selección.

---

## Visual: Tesorería (flujo o saldo)

- **Tipo:** KPI / gráfico
- **Qué muestra:** Estado de tesorería o flujos de caja resumen en el periodo seleccionado.
- **Funcionalidad:** Seguimiento de entradas y salidas principales de caja, control de liquidez y planificación de pagos.

---

## Visual: Existencias (valor)

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor total de existencias/inventario en el periodo o fecha seleccionada.
- **Funcionalidad:** Control del stock y su impacto en el activo corriente y en el coste de ventas.

---

## Visual: Clientes (saldo)

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma de saldos a cobrar de clientes en el periodo seleccionado.
- **Funcionalidad:** Seguimiento de la cuenta de clientes para gestión de cobros y análisis de antigüedad.

---

## Visual: Selector de empleado

- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empleados.
- **Funcionalidad:** Permite filtrar gastos de personal y partidas relacionadas por empleado para análisis individual.

---

## Visual: Proveedores (saldo)

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma de saldos a pagar a proveedores en el periodo seleccionado.
- **Funcionalidad:** Control de cuentas a pagar y planificación de pagos y vencimientos.

---

## Visual: Deudas corto plazo

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe de deudas a corto plazo (pasivo corriente).
- **Funcionalidad:** Indicador de obligaciones financieras próximas y su impacto en la liquidez.

---

## Visual: Deudas largo plazo

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe de deudas a largo plazo (pasivo no corriente).
- **Funcionalidad:** Análisis de la estructura de financiación y compromisos financieros futuros.

---

## Visual: Selector de centro de coste

- **Tipo:** selector (slicer) / tabla
- **Qué muestra:** Descripción de centros de coste disponibles.
- **Funcionalidad:** Filtra las visualizaciones por centro de coste para análisis por unidad organizativa o proyecto.

---

## Visual: Amortizaciones (total)

- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de amortizaciones registradas en el periodo.
- **Funcionalidad:** Control del gasto por amortización que afecta al resultado y al valor neto del inmovilizado.

---

## Visual: Selector de ejercicio (repetido)

- **Tipo:** selector (slicer)
- **Qué muestra:** Ejercicios contables (segundo control).
- **Funcionalidad:** Segundo control de filtrado por ejercicio que puede estar ubicado en otra zona del informe para conveniencia del usuario.

---

## Visual: Selector de año

- **Tipo:** selector (slicer)
- **Qué muestra:** Años del calendario fiscal.
- **Funcionalidad:** Filtra todo el informe por año natural/fiscal para análisis anuales y series temporales.