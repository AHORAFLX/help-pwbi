---

## Visual: Resultado antes de impuestos
- **Tipo:** KPI
- **Qué muestra:** Importe del resultado antes de impuestos del periodo seleccionado.
- **Funcionalidad:** Permite monitorizar la rentabilidad previa a impuestos; sirve como referencia rápida en el análisis financiero y como comparador con otros resultados (operativo, neto).

---

## Visual: Activo no corriente
- **Tipo:** KPI
- **Qué muestra:** Valor total del activo no corriente (inmovilizado, inversiones a largo plazo) en el balance.
- **Funcionalidad:** Indicador del peso de los activos de larga duración en la estructura patrimonial; útil para análisis de solvencia y necesidades de inversión.

---

## Visual: No vencido del total (Cartera)
- **Tipo:** KPI / segmento del portfolio
- **Qué muestra:** Porción del volumen total de cartera que aún no ha vencido.
- **Funcionalidad:** Permite evaluar riesgo a corto plazo de impago y comparar con la porción vencida para priorizar gestión de cobros.

---

## Visual: Ingresos de explotación
- **Tipo:** KPI
- **Qué muestra:** Importe de los ingresos operativos generados por la actividad principal.
- **Funcionalidad:** Medida clave de desempeño operacional; se utiliza para calcular márgenes y comparar evolución temporal.

---

## Visual: Impuestos / beneficios
- **Tipo:** KPI
- **Qué muestra:** Importe neto de impuestos o beneficios fiscales asociados al periodo.
- **Funcionalidad:** Ayuda a entender el impacto fiscal en los resultados y a calcular resultados netos del ejercicio.

---

## Visual: Otros resultados
- **Tipo:** KPI
- **Qué muestra:** Importes correspondientes a resultados no recurrentes o auxiliares fuera de la explotación principal.
- **Funcionalidad:** Permite aislar impactos extraordinarios para análisis de resultados subyacentes.

---

## Visual: Deudas a largo plazo
- **Tipo:** KPI
- **Qué muestra:** Total de deudas con vencimiento a largo plazo inscritas en el pasivo.
- **Funcionalidad:** Indicador de apalancamiento a largo plazo; esencial para análisis de estructura financiera y riesgo de refinanciación.

---

## Visual: Selector Mes (Calendario.NombreMes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Meses del año disponibles para filtrar el informe.
- **Funcionalidad:** Permite filtrar todas las visualizaciones por mes; facilita análisis por periodos mensuales y comparativos.

---

## Visual: Variación de provisiones
- **Tipo:** KPI
- **Qué muestra:** Variación neta en provisiones (incrementos o liberaciones) en el periodo.
- **Funcionalidad:** Mide la evolución del esfuerzo de provisión por riesgos y pérdidas esperadas; útil para validar política de cobertura.

---

## Visual: Otros gastos de explotación
- **Tipo:** KPI
- **Qué muestra:** Importe de gastos operativos que no están incluidos en subcapítulos principales (gastos generales, servicios externos, etc.).
- **Funcionalidad:** Permite descomponer la estructura de costes operativos y detectar desviaciones respecto al presupuesto.

---

## Visual: Clientes (lista/slicer)
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Listado de clientes disponibles para filtrar el análisis.
- **Funcionalidad:** Permite segmentar el informe por cliente para ver balances, cartera y medidas asociadas a cada cliente.

---

## Visual: Total Activo
- **Tipo:** KPI
- **Qué muestra:** Suma total del activo del balance en el periodo seleccionado.
- **Funcionalidad:** Referencia principal para garantizar equilibrio con pasivo y patrimonio; base para ratios de liquidez y estructura.

---

## Visual: Ingresos financieros
- **Tipo:** KPI
- **Qué muestra:** Rendimientos financieros obtenidos (intereses activos, rendimientos de inversiones financieras).
- **Funcionalidad:** Complementa el análisis de resultados con la contribución financiera al resultado antes de impuestos.

---

## Visual: Selector Trimestre (Calendario.Trimestre)
- **Tipo:** selector (slicer)
- **Qué muestra:** Trimestres del periodo disponible en el modelo.
- **Funcionalidad:** Filtra el informe por trimestre para análisis estacional y comparaciones trimestrales.

---

## Visual: Detalle de cartera por factura y vencimiento
- **Tipo:** tabla detallada (tabla/matriz)
- **Qué muestra:** Listado de efectos/facturas con columnas de cliente, fecha de vencimiento, tipo de efecto, estado, identificador de factura, fecha de factura, número de factura cliente, importe total, importe a cuenta e importe pendiente.
- **Funcionalidad:** Permite visualizar y localizar facturas individuales, analizar antigüedad, identificar facturas vencidas y priorizar acciones de cobro. Posibilita ordenación y filtrado por cliente, estado o fecha.
### Cálculo o lógica de la medida
- **Qué expresa:** Agregaciones por factura de los importes cargados, pagados y pendientes.
- **Lógica:**
  1. *Importe total:* suma del importe bruto de la factura.
  2. *Importe a cuenta:* suma de los pagos registrados a cuenta de esa factura.
  3. *Importe pendiente:* diferencia entre importe total y pagos a cuenta.

---

## Visual: Pendiente vencido (portafolio)
- **Tipo:** KPI
- **Qué muestra:** Importe total pendiente que se encuentra vencido.
- **Funcionalidad:** Indicador de morosidad; se utiliza para medir la exposición a impagos y para estimar provisiones necesarias.

---

## Visual: Patrimonio neto
- **Tipo:** KPI
- **Qué muestra:** Total del patrimonio neto según balance (capital, reservas y resultado retenido).
- **Funcionalidad:** Indicador de solvencia y capacidad de absorción de pérdidas; base para cálculo de ratios de endeudamiento.

---

## Visual: Empleado (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empleados para segmentación.
- **Funcionalidad:** Filtra los datos por empleado (útil si existen imputaciones de costes o responsables asociados a transacciones).

---

## Visual: Pasivo no corriente
- **Tipo:** KPI
- **Qué muestra:** Total del pasivo a largo plazo.
- **Funcionalidad:** Permite analizar obligaciones financieras de largo plazo frente al patrimonio y activos no corrientes.

---

## Visual: Selección de cliente (lista)
- **Tipo:** selector (slicer)
- **Qué muestra:** Alternativa para seleccionar cliente en filtros del informe.
- **Funcionalidad:** Filtrar el resto de visualizaciones por cliente seleccionado; facilita análisis por cuenta cliente.

---

## Visual: Resultado financiero
- **Tipo:** KPI
- **Qué muestra:** Resultado neto procedente de las actividades financieras (ingresos menos gastos financieros).
- **Funcionalidad:** Permite aislar el impacto del área financiera en el resultado total y valorar el coste financiero.

---

## Visual: Subcuenta (desglose)
- **Tipo:** selector / lista
- **Qué muestra:** Desglose por subcuenta contable o categoría contable aplicable.
- **Funcionalidad:** Permite filtrar o agrupar información financiera por subcuentas para análisis detallado del plan contable.

---

## Visual: Selector de Balance (IdBalance - balance de situación)
- **Tipo:** selector (slicer)
- **Qué muestra:** Selección del tipo de balance o versión del balance a visualizar.
- **Funcionalidad:** Cambia el contexto del balance mostrado en la página (por ejemplo, distintos layouts o versiones de informe de balance).

---

## Visual: Importe pendiente total (suma)
- **Tipo:** KPI
- **Qué muestra:** Suma total del importe pendiente de cobro de la cartera (todos los clientes).
- **Funcionalidad:** Medida central para monitorizar el volumen expuesto en cartera y su evolución.
### Cálculo o lógica de la medida
- **Qué expresa:** Agregación del importe pendiente por todas las facturas.
- **Lógica:**
  1. Se suman los importes pendientes por cada efecto/factura.
  2. Se respeta el contexto de filtros de cliente, periodo y estado de cartera aplicados en la página.

---

## Visual: Empresa (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas o sociedades dentro del grupo para filtrar datos.
- **Funcionalidad:** Permite segmentar el informe por sociedad para consolidación o análisis por entidad.

---

## Visual: Pendiente respecto al total (porcentaje)
- **Tipo:** KPI / indicador porcentual
- **Qué muestra:** Proporción del importe pendiente respecto al total de alguna referencia (por ejemplo, total facturado o total cartera).
- **Funcionalidad:** Permite evaluar la importancia relativa de la cartera pendiente con respecto al total y detectar desviaciones en la gestión de cobros.

---

## Visual: Gastos financieros
- **Tipo:** KPI
- **Qué muestra:** Total de gastos financieros incurridos en el periodo.
- **Funcionalidad:** Contrasta con ingresos financieros para obtener el resultado financiero y analizar coste de la financiación.

---

## Visual: Resultados del ejercicio
- **Tipo:** KPI
- **Qué muestra:** Resultado neto del ejercicio después de impuestos y ajustes.
- **Funcionalidad:** Indicador final de desempeño económico; usado para análisis de rentabilidad y para cierre contable.

---

## Visual: Selector Ejercicio (año contable)
- **Tipo:** selector (slicer)
- **Qué muestra:** Ejercicios contables disponibles para filtrar (años fiscalmente definidos).
- **Funcionalidad:** Permite seleccionar el ejercicio contable a analizar; impacta todas las cifras temporales del informe.

---

## Visual: Activo corriente
- **Tipo:** KPI
- **Qué muestra:** Total del activo corriente (tesorería, clientes, existencias).
- **Funcionalidad:** Base para ratios de liquidez y análisis de capacidad a corto plazo para afrontar obligaciones.

---

## Visual: Ventas
- **Tipo:** KPI
- **Qué muestra:** Importe total de ventas en el periodo seleccionado.
- **Funcionalidad:** Medida primaria de actividad comercial, utilizada para cálculo de márgenes y comparativas temporales.

---

## Visual: Total Patrimonio Neto y Pasivo
- **Tipo:** KPI
- **Qué muestra:** Suma total del patrimonio neto más el pasivo, equivalente al total del pasivo y neto.
- **Funcionalidad:** Verifica la igualdad contable con el total activo; ayuda en la validación del balance.

---

## Visual: Pasivo corriente
- **Tipo:** KPI
- **Qué muestra:** Total de las obligaciones a corto plazo.
- **Funcionalidad:** Importante para evaluar la presión de vencimientos en el corto plazo y gestionar liquidez.

---

## Visual: Resultado de operaciones continuadas
- **Tipo:** KPI
- **Qué muestra:** Resultado asociado a las operaciones que la empresa mantiene de forma ordinaria, excluyendo resultados discontinuados.
- **Funcionalidad:** Indicador de desempeño recurrente de la compañía, útil para valoración y proyección.

---

## Visual: Disponible (liquidez inmediata)
- **Tipo:** KPI
- **Qué muestra:** Importes líquidoss (caja y bancos) disponibles en el periodo.
- **Funcionalidad:** Medida directa de liquidez inmediata; utilizada para gestión de tesorería.

---

## Visual: Pendiente vencido del total (portafolio)
- **Tipo:** KPI
- **Qué muestra:** Porción del importe pendiente que está vencido expresada respecto al total (valor absoluto o porcentaje según visual).
- **Funcionalidad:** Mide la severidad de la morosidad para priorizar gestión de cobros.

---

## Visual: Tesorería
- **Type:** KPI
- **Qué muestra:** Total de tesorería disponible (caja, bancos y equivalentes).
- **Funcionalidad:** Base para planificación de pagos y análisis de liquidez.

---

## Visual: Resultado de explotación
- **Tipo:** KPI
- **Qué muestra:** Resultado operativo (beneficio o pérdida) generado por la explotación antes de resultados financieros e impuestos.
- **Funcionalidad:** Indicador de eficiencia operativa y contribución del negocio principal al resultado total.

---

## Visual: Deudas C/P (corto plazo)
- **Tipo:** KPI
- **Qué muestra:** Total de deudas con vencimiento a corto plazo.
- **Funcionalidad:** Permite evaluar necesidades de financiación a corto plazo y riesgo de liquidez.

---

## Visual: Amortizaciones
- **Tipo:** KPI
- **Qué muestra:** Importe de la amortización registrada en el periodo.
- **Funcionalidad:** Refleja el consumo de activos y afecta a la base impositiva y al cálculo del resultado operativo.

---

## Visual: Compras
- **Tipo:** KPI
- **Qué muestra:** Importe total de compras realizadas en el periodo.
- **Funcionalidad:** Indicador de consumo de inventario y coste directo asociado a la producción/venta.

---

## Visual: Existencias
- **Tipo:** KPI
- **Qué muestra:** Valor total de existencias en el balance.
- **Funcionalidad:** Fundamental para análisis de rotación de inventario y necesidades de stock.

---

## Visual: Selector de Cuenta de resultados (IdBalance)
- **Tipo:** selector (slicer)
- **Qué muestra:** Opciones de identificador de cuenta de resultados para cambiar vista o desglose.
- **Funcionalidad:** Permite alternar entre diferentes vistas o niveles de detalle del estado de resultados.

---

## Visual: Cartera por cliente: pendiente, no vencido y vencido
- **Tipo:** tabla / matriz
- **Qué muestra:** Para cada cliente, saca los importes totales pendientes y desglosados en no vencido y vencido.
- **Funcionalidad:** Facilita priorización por cliente mostrando exposición total y antigüedad de la deuda.
### Cálculo o lógica de la medida
- **Qué expresa:** Agregaciones del importe pendiente por cliente con segmentación por estado de vencimiento.
- **Lógica:**
  1. *Pendiente (total por cliente):* suma de importes pendientes de todas las facturas del cliente.
  2. *Pendiente no vencido:* suma de importes cuya fecha de vencimiento es futura respecto al contexto temporal.
  3. *Pendiente vencido:* suma de importes cuya fecha de vencimiento es anterior o igual a la fecha de corte.

---

## Visual: Selector Año (Calendario.Año)
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario para filtrar el informe.
- **Funcionalidad:** Permite seleccionar año fiscal para análisis anual y comparaciones interanuales.

---

## Visual: Gastos de personal
- **Tipo:** KPI
- **Qué muestra:** Total de gastos de personal registrados en el periodo.
- **Funcionalidad:** Permite analizar el impacto de la nómina en los costes operativos y calcular ratios de productividad.

---

## Visual: Proveedores
- **Tipo:** KPI / slicer
- **Qué muestra:** Listado de proveedores o importe agregado relacionado con proveedores.
- **Funcionalidad:** Si actúa como selector, filtra datos por proveedor; si es KPI, muestra exposición a proveedores.

---

## Visual: Pendiente no vencido (portafolio)
- **Tipo:** KPI
- **Qué muestra:** Importe total pendiente que todavía no ha vencido.
- **Funcionalidad:** Complementa la visión de morosidad mostrando la porción que aún no requiere acción inmediata.

---

## Visual: Centros de coste (descripción)
- **Tipo:** selector (slicer)
- **Qué muestra:** Descripciones de centros de coste disponibles para segmentación.
- **Funcionalidad:** Permite analizar cifras por centro de coste y atribuir costes/ingresos a unidades de negocio.

---

## Visual: Incobrable
- **Tipo:** KPI
- **Qué muestra:** Importe clasificado como incobrable dentro del portfolio (provisiones/incidencias).
- **Funcionalidad:** Indica el volumen estimado de pérdidas definitivas sobre la cartera; importante para provisiones y ajuste de resultados.

---