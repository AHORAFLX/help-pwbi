## Página: FIN.DIARIO

### Descripción general
La página "FIN.DIARIO" presenta un panel diario/periodificado de información financiera consolidada por cuentas, subcuentas y accionadores de análisis (fechas, ejercicio, empresa, cliente, proveedor, centro de coste, empleado). Está orientada a revisar saldos contables, movimientos y agregados clave del balance y la cuenta de resultados para análisis operativo y de cierre.

---

## Visual: Selección de mes
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de meses (nombre del mes) para filtrar el resto de visualizaciones por periodo mensual.
- **Funcionalidad:** Permite acotar el análisis a un mes concreto; al seleccionar un mes todas las tarjetas y tablas se actualizan mostrando datos del periodo elegido.

---

## Visual: Selección de trimestre
- **Tipo:** selector (slicer)
- **Qué muestra:** Trimestres del año para filtrar las visualizaciones por trimestre.
- **Funcionalidad:** Facilita el cambio de perspectiva temporal entre trimestres para comparativas y consolidación trimestral.

---

## Visual: Selección de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario para filtrar el resto del informe.
- **Funcionalidad:** Cambia el ámbito temporal global del informe; utilizado para análisis interanual y cierres anuales.

---

## Visual: Selección de ejercicio
- **Tipo:** selector (slicer)
- **Qué muestra:** Ejercicios contables disponibles.
- **Funcionalidad:** Permite seleccionar el ejercicio contable (por ejemplo cierre fiscal) para contextualizar saldos y resultados según el ejercicio elegido.

---

## Visual: Selección de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o unidades legales disponibles en el modelo.
- **Funcionalidad:** Filtra todas las visualizaciones para mostrar datos correspondientes a la empresa seleccionada, útil para entidades multinorma o consolidaciones por compañía.

---

## Visual: Selección de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Clientes registrados en el sistema.
- **Funcionalidad:** Permite filtrar movimientos y saldos por cliente para análisis de crédito, facturación y antigüedad.

---

## Visual: Selección de proveedor
- **Tipo:** selector (slicer)
- **Qué muestra:** Proveedores registrados.
- **Funcionalidad:** Filtra compras, deudas y movimientos relacionados con proveedores seleccionados.

---

## Visual: Selección de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Empleados registrados.
- **Funcionalidad:** Filtra costes de personal, asignaciones y gastos relacionados con empleados seleccionados.

---

## Visual: Selección de centro de coste
- **Tipo:** selector (slicer)
- **Qué muestra:** Centros de coste disponibles en el modelo.
- **Funcionalidad:** Permite segmentar gastos e imputaciones por centro de coste para análisis de rentabilidad por área.

---

## Visual: Tabla de apunte contable (Diario)
- **Tipo:** gráfico (tabla)
- **Qué muestra:** Listado detallado de apunte contable con columnas de subcuenta, apunte, proceso, asiento, documento, fecha, concepto, contrapartida, debe, haber y saldo.
- **Funcionalidad:** Sirve como vista de diario contable detallado. Permite auditar movimientos, revisar imputaciones y comprobar conciliaciones y asientos de diario.
  
### Cálculo o lógica de la medida
- **Qué expresa:** El saldo por apunte y las columnas de debe/haber reflejan la posición contable de cada registro.
- **Lógica:**
  1. Cada fila es un apunte contable con sus importes en debe y haber.
  2. El saldo de fila se calcula como la diferencia acumulada (importe neto) aplicable a la naturaleza de la cuenta.
  3. Los totales se agregan respetando el filtro de periodo/empresa/centro/cliente aplicado.

---

## Visual: Cuenta de resultados (estructura)
- **Tipo:** gráfico (matriz/tabla de cuentas)
- **Qué muestra:** Desglose de la cuenta de resultados por grupos de partida (ingresos, costes, gastos y resultado del ejercicio).
- **Funcionalidad:** Permite analizar la composición del resultado del ejercicio por partidas; útil para localizar cuáles son las líneas que explican variaciones en el resultado.

---

## Visual: Resultado del ejercicio (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Resultado neto del ejercicio (beneficio o pérdida) en el periodo seleccionado.
- **Funcionalidad:** Indicador principal de rentabilidad del periodo que resume el efecto conjunto de ingresos y gastos.

### Cálculo o lógica de la medida
- **Qué expresa:** Resultado neto consolidado del periodo.
- **Lógica:**
  1. Suma de ingresos menos suma de costes y gastos reconocidos en el periodo.
  2. Incluye partidas operativas y no operativas según la configuración del plan de cuentas.

---

## Visual: Ventas (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Importes totales de ventas en el periodo seleccionado.
- **Funcionalidad:** Indicador para monitorizar facturación y comparar con periodos anteriores o presupuesto.

---

## Visual: Compras (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Importe total de compras registradas en el periodo.
- **Funcionalidad:** Permite evaluar el gasto en aprovisionamiento y comparar con ventas o inventario.

---

## Visual: Gastos de personal (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Total de gastos de personal imputados en el periodo.
- **Funcionalidad:** Indicador de coste laboral que ayuda a monitorizar el impacto de nóminas y cargas sociales en la cuenta de resultados.

---

## Visual: Existencias (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Valor de existencias (inventario) contabilizado en el periodo.
- **Funcionalidad:** Sirve para controlar inversión en stock y relacionarlo con compras y coste de ventas.

---

## Visual: Tesorería (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Posición de tesorería disponible en el periodo (efectivo y equivalentes).
- **Funcionalidad:** Indicador de liquidez inmediata para la gestión de pagos y cobros.

---

## Visual: Disponible (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Liquidez disponible a corto plazo (fondos accesibles).
- **Funcionalidad:** Complementa la tesorería para determinar capacidad de pago inmediata.

---

## Visual: Patrimonio neto (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Patrimonio neto o fondos propios en el cierre del periodo seleccionado.
- **Funcionalidad:** Mide la solvencia contable y la posición neta de la entidad frente a terceros.

---

## Visual: Total activo (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Suma del activo (corriente y no corriente) al cierre del periodo.
- **Funcionalidad:** Indica el tamaño del balance y sirve para ratios de estructura financiera.

---

## Visual: Activo corriente (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Importe del activo a corto plazo.
- **Funcionalidad:** Utilizado para análisis de liquidez y capital circulante.

---

## Visual: Activo no corriente (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Importe del activo a largo plazo (inmovilizado).
- **Funcionalidad:** Ayuda a valorar la inversión en activos fijos y su impacto en la estructura financiera.

---

## Visual: Pasivo corriente (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Obligaciones a corto plazo.
- **Funcionalidad:** Permite evaluar necesidades de financiación a corto plazo y vencimientos próximos.

---

## Visual: Pasivo no corriente (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Deudas y obligaciones a largo plazo.
- **Funcionalidad:** Sirve para analizar la carga financiera estructural y vencimientos a largo plazo.

---

## Visual: Total pasivo y patrimonio (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Suma del patrimonio neto y el pasivo (comprobación del equilibrio del balance).
- **Funcionalidad:** Control de consistencia del balance; debe igualar al total activo.

---

## Visual: Deudas corto plazo (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Importe de deudas y obligaciones a corto plazo.
- **Funcionalidad:** Indicador de presión de pago en el horizonte próximo.

---

## Visual: Deudas largo plazo (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Importe de deudas a largo plazo.
- **Funcionalidad:** Permite evaluar la estructura del pasivo más allá del ejercicio corriente.

---

## Visual: Amortizaciones (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Total de amortizaciones registradas en el periodo.
- **Funcionalidad:** Refleja el gasto por deterioro/uso de activos y su impacto en resultado operativo.

---

## Visual: Variación de provisiones (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Incremento o disminución de provisiones en el periodo.
- **Funcionalidad:** Indica ajustes por riesgos y contingencias que afectan a resultados y previsiones.

---

## Visual: Otros resultados (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Partidas extraordinarias o no operativas que afectan al resultado.
- **Funcionalidad:** Aísla el efecto de partidas no recurrentes para análisis de continuidad operativa.

---

## Visual: Resultado de operaciones continuadas (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Resultado de las operaciones que se consideran continuadas (excluye discontinuadas).
- **Funcionalidad:** Mide la rentabilidad operativa subyacente sin efectos de actividades interrumpidas.

---

## Visual: Clientes (indicador / lista)
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Relación de clientes y su uso como filtro.
- **Funcionalidad:** Filtra movimientos, ventas y saldos por cliente; facilita análisis de cartera y riesgos.

---

## Visual: Proveedores (indicador / lista)
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Relación de proveedores y su uso como filtro.
- **Funcionalidad:** Filtra compras y deudas por proveedor para gestión de pagos y negociación.

---

## Visual: Subcuentas (lista)
- **Tipo:** selector (slicer) / tabla resumen
- **Qué muestra:** Subcuentas contables disponibles para filtrar o agrupar el detalle contable.
- **Funcionalidad:** Permite focalizar el análisis en subcuentas específicas para conciliaciones y verificaciones contables.

---

## Visual: Clientes (cuentas por cobrar) — agrupación por cliente
- **Tipo:** KPI / tabla resumen
- **Qué muestra:** Saldos de clientes (cartera) consolidados por cliente.
- **Funcionalidad:** Visualiza la exposición por cliente y permite priorizar acciones de cobro.

---

## Visual: Proveedores (cuentas por pagar) — agrupación por proveedor
- **Tipo:** KPI / tabla resumen
- **Qué muestra:** Saldos pendientes con proveedores agrupados.
- **Funcionalidad:** Ayuda a priorizar pagos y negociar vencimientos.

---

## Visual: Movimiento por subcuenta y apunte (detalle compactado)
- **Tipo:** gráfico (tabla/matriz compacta)
- **Qué muestra:** Vista resumen de movimientos por subcuenta con totales de debe, haber y saldo.
- **Funcionalidad:** Permite una revisión rápida del comportamiento por subcuenta antes de entrar en el apunte detallado.

---

## Visual: Documento / concepto (filtro contextual)
- **Tipo:** selector (slicer) / campo de contexto
- **Qué muestra:** Documentos y conceptos para filtrar movimientos contables.
- **Funcionalidad:** Aísla movimientos por documento o concepto, útil en auditoría y seguimiento documental.

---

## Visual: Asiento / proceso (filtro contextual)
- **Tipo:** selector (slicer) / campo de contexto
- **Qué muestra:** Asientos y procesos asociados a registros contables.
- **Funcionalidad:** Filtra por asiento o proceso para rastrear lotes de registro y origen de movimientos.

---

## Visual: Contrapartida (campo de detalle)
- **Tipo:** gráfico (campo en tabla)
- **Qué muestra:** Contrapartida asociada a cada apunte contable.
- **Funcionalidad:** Facilita el rastreo de doble partida y la conciliación entre cuentas.

---

## Visual: Centros de coste (lista)
- **Tipo:** selector (slicer)
- **Qué muestra:** Centros de coste disponibles para segmentar imputaciones.
- **Funcionalidad:** Permite distribuir y analizar costes por unidad organizativa o proyecto.

---

## Visual: Empleado (lista/selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Empleados para filtrar imputaciones relacionadas con personal.
- **Funcionalidad:** Útil para analizar costes por empleado o imputaciones directas.

---

## Visual: Clientes agregados (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Total agregado de saldos o importe relacionado con la agrupación de clientes.
- **Funcionalidad:** Indicador resumen de exposición comercial.

---

## Visual: Proveedores agregados (tarjeta)
- **Tipo:** KPI
- **Qué muestra:** Total agregado de obligaciones con proveedores.
- **Funcionalidad:** Resumen de pasivos comerciales a corto plazo.

---

## Visual: Existencias (detalle por categoría)
- **Tipo:** gráfico (tabla o KPI por grupo)
- **Qué muestra:** Valor de existencias desglosado por categoría o familia.
- **Funcionalidad:** Ayuda a identificar qué familias de producto suponen mayor inversión en stock.

---

## Visual: Amortizaciones (detalle por activo)
- **Tipo:** gráfico (tabla)
- **Qué muestra:** Amortizaciones por tipo de activo o cuenta de inmovilizado.
- **Funcionalidad:** Permite revisar el gasto de amortización por activo y comprobar políticas contables.

---

## Visual: Tesorería (detalle por cuenta)
- **Tipo:** gráfico (tabla/KPI)
- **Qué muestra:** Saldo de tesorería desglosado por cuentas bancarias o cajas.
- **Funcionalidad:** Facilita la conciliación bancaria y el control de liquidez por cuenta.

---

## Visual: Comprobación de balance (totalidad)
- **Tipo:** gráfico (tarjeta/métrica de control)
- **Qué muestra:** Indicador de equilibrio entre total activo y total pasivo + patrimonio.
- **Funcionalidad:** Señala si existe desajuste en el balance y sirve como chequeo de integridad de datos.

---

### Notas técnicas y consideraciones
- Los slicers de fecha y ejercicio son los filtros maestros; su selección condiciona todos los KPIs y tablas.
- La tabla de apunte contable es la fuente de detalle para auditoría; utilizarla para trazabilidad de cifras mostradas en KPIs.
- Los KPIs de balance y cuenta de resultados están pensados para visibilidad rápida; para investigación usar las tablas o la segmentación por subcuenta y contrapartida.