Página dedicada al seguimiento diario del estado financiero: resumen de resultados, balance, tesorería, movimientos contables y selectores temporales y organizativos para filtrar la información.

---

### Visual: Selector de mes
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Permite seleccionar uno o varios meses para filtrar el resto de visualizaciones por periodo mensual.
- **Funcionalidad:** Usar para acotar el análisis al/los mes(es) de interés; afecta KPIs de resultados, balance y el libro mayor por fecha.

---

### Visual: Selector de trimestre
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Permite seleccionar trimestres fiscales para agrupar la información por trimestre.
- **Funcionalidad:** Facilita comparativas trimestrales y agrega periodos para análisis de tendencia en resultados y balances.

---

### Visual: Selector de año
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Permite seleccionar el año fiscal o calendario para filtrar todas las métricas.
- **Funcionalidad:** Cambia el ámbito temporal del informe; imprescindible para ver resultados anuales, comparativas y saldos históricos.

---

### Visual: Selector de ejercicio fiscal
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Permite elegir el ejercicio contable (ejercicio fiscal) aplicable a las visualizaciones.
- **Funcionalidad:** Alternativa o complemento al selector de año para empresas con ejercicios no coincidentes con calendario.

---

### Visual: Selector de empresa
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de empresas disponibles en el modelo para filtrar la información por entidad.
- **Funcionalidad:** Permite analizar datos consolidados o por entidad individual; afecta balances, resultados y asiento/partidas.

---

### Visual: Selector de cliente
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Permite seleccionar uno o varios clientes para filtrar operaciones y saldos asociados.
- **Funcionalidad:** Útil para revisar saldos por cliente, movimientos relacionados y analizar impacto en la tesorería.

---

### Visual: Selector de empleado
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Lista de empleados para filtrar información vinculada a gastos de personal o imputaciones.
- **Funcionalidad:** Permite aislar costes de personal y revisar imputaciones contables por empleado.

---

### Visual: Selector de centros de coste
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Listado de centros de coste para segmentar gastos e imputaciones.
- **Funcionalidad:** Filtra el informe por unidad organizativa para análisis por centro de coste y control presupuestario.

---

### Visual: Subcuenta (selector)
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Permite seleccionar subcuentas contables para filtrar el detalle del libro mayor y agregados por cuenta.
- **Funcionalidad:** Usar para focalizar en una subcuenta concreta y ver sus movimientos, saldos y aportación al balance/resultados.

---

### Visual: Libro mayor — asiento y apunte (tabla de movimientos)
- **Tipo:** *tabla detallada*
- **Qué muestra:** Relación de apuntes contables con columnas de proceso, asiento, documento, fecha, concepto, contrapartida, debe, haber y saldo.
- **Funcionalidad:** Permite inspeccionar el detalle transaccional diario; sirve para conciliaciones, auditoría y rastreo de origen de saldos. Soporta filtros por fecha, subcuenta, empresa, cliente y centro de coste.
  
  ### Cálculo o lógica de la medida
  - **Qué expresa:** Cada fila representa un apunte contable con su impacto en debe/haber y el saldo resultante.
  - **Lógica:** 
    1. Filtrado por periodo/entidad/subcuenta según selectores.
    2. Orden cronológico por fecha y referencia de asiento.
    3. Cálculo acumulado de saldo por subcuenta para mostrar evolución (saldo por apunte).

---

### Visual: Resultado del ejercicio (indicador)
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Valor neto del resultado del ejercicio para el periodo seleccionado (beneficio o pérdida).
- **Funcionalidad:** Indicador principal de rentabilidad; usar para seguimiento periódico y comparaciones por periodo o ejercicio.

---

### Visual: Resultado de operaciones continuadas
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Resultado atribuible a las operaciones continuadas, excluyendo partidas extraordinarias.
- **Funcionalidad:** Valor clave para análisis operativo y comparabilidad; permite evaluar la actividad recurrente de la empresa.

---

### Visual: Otros resultados
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Suma de resultados extraordinarios o partidas no recurrentes que afectan al resultado total.
- **Funcionalidad:** Identificar impacto de eventos no recurrentes en el resultado global; ayuda a separar efecto operativo del extraordinario.

---

### Visual: Ventas
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Total de ventas registradas en el periodo seleccionado.
- **Funcionalidad:** Medir facturación y alimentar análisis de margen y comparativas temporales.

---

### Visual: Compras
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Total de compras contabilizadas en el periodo seleccionado.
- **Funcionalidad:** Evaluar nivel de aprovisionamiento y coste de mercancías/servicios; útil en análisis de margen bruto.

---

### Visual: Gastos de personal
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Importe total de gastos de personal registrados en el periodo seleccionado.
- **Funcionalidad:** Control de masa salarial y su impacto en costes operativos; filtrar por empleado o centro de coste para detalle.

---

### Visual: Amortizaciones
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Total de amortizaciones contabilizadas en el periodo.
- **Funcionalidad:** Valorar impacto en resultados y en la estructura del balance; revisar programación de amortizaciones.

---

### Visual: Variación de provisiones
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Incremento o reducción neta de provisiones en el periodo.
- **Funcionalidad:** Detectar ajustes de cobertura de riesgos y su efecto en resultados y pasivo.

---

### Visual: Tesorería (saldo de caja/bancos)
- **Tipo:** *KPI / tarjeta o gráfico resumido*
- **Qué muestra:** Saldo de tesorería disponible (efectivo y equivalentes) en el periodo seleccionado.
- **Funcionalidad:** Seguimiento diario de liquidez; sirve para decisiones de pago, financiación y conciliación bancaria.

---

### Visual: Disponible (liquidez inmediata)
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Liquidez disponible a corto plazo, similar al concepto de caja y bancos disponibles.
- **Funcionalidad:** Indicador operativo para evaluar capacidad de atender obligaciones inmediatas.

---

### Visual: Existencias (stock)
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Valor total de existencias o inventario en el periodo seleccionado.
- **Funcionalidad:** Control de inventario y análisis de rotación; útil para gestión de compras y coste de ventas.

---

### Visual: Clientes (saldo total)
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Saldo total de cuentas por cobrar de clientes.
- **Funcionalidad:** Medir exposición comercial y necesidades de financiación a corto plazo; combinar con selector de cliente para detalle.

---

### Visual: Proveedores (saldo total)
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Saldo total de cuentas por pagar a proveedores.
- **Funcionalidad:** Control de pagos pendientes y planificación de tesorería; filtrar por proveedor para conciliación.

---

### Visual: Deudas a corto plazo
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Total de obligaciones financieras y pasivos a corto plazo.
- **Funcionalidad:** Evaluación de vencimientos próximos y presión sobre la liquidez.

---

### Visual: Deudas a largo plazo
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Total de pasivos financieros y deudas con vencimiento a largo plazo.
- **Funcionalidad:** Analizar estructura financiera y endeudamiento a largo plazo; útil para ratios de solvencia.

---

### Visual: Patrimonio neto
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Valor del patrimonio neto en el periodo seleccionado (capital, reservas, resultado).
- **Funcionalidad:** Medir solvencia y recursos propios; indicador clave en análisis de balance.

---

### Visual: Total activo
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Suma del activo total del balance en el periodo seleccionado.
- **Funcionalidad:** Evaluar tamaño del balance y base de activos disponibles para la actividad.

---

### Visual: Activo corriente
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Importe de los activos corrientes (efectivo, existencias, clientes) a corto plazo.
- **Funcionalidad:** Medir liquidez operacional y capacidad de financiación de corto plazo.

---

### Visual: Activo no corriente
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Importe de activos no corrientes (inmovilizado, inversiones a largo plazo).
- **Funcionalidad:** Evaluar inversión a largo plazo y capacidad productiva.

---

### Visual: Pasivo corriente
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Total de pasivos a corto plazo (proveedores, deudas C/P).
- **Funcionalidad:** Control de vencimientos y gestión de liquidez para próximos periodos.

---

### Visual: Pasivo no corriente
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Total de pasivos a largo plazo.
- **Funcionalidad:** Analizar la estructura financiera y compromisos a largo plazo.

---

### Visual: Total patrimonio neto y pasivo
- **Tipo:** *KPI / tarjeta*
- **Qué muestra:** Suma del patrimonio neto y el pasivo total — comprobación de igualdad con el activo.
- **Funcionalidad:** Validación contable del balance; indicador de consistencia de datos.

---

### Visual: Cuenta de resultados (agrupación)
- **Tipo:** *gráfico o tabla de agregación*
- **Qué muestra:** Desglose por partidas principales de la cuenta de resultados (ingresos, gastos, resultado operativo).
- **Funcionalidad:** Analizar composición del resultado; navegar por partidas para identificar fuentes de variación.

---

### Visual: Balance de situación (agrupación)
- **Tipo:** *gráfico o tabla de agregación*
- **Qué muestra:** Desglose por bloques del balance (activo, pasivo, patrimonio).
- **Funcionalidad:** Proporciona vista estructurada del balance para análisis por bloques y control de balanceo.

---

### Visual: Total activo / pasivo por bloques (varias tarjetas)
- **Tipo:** *KPI / tarjetas múltiples*
- **Qué muestra:** Valores consolidados de totales por bloques (Total Activo, Total PN y Pasivo, Total Activo Corriente/No Corriente, etc.).
- **Funcionalidad:** Permiten ver de un vistazo la estructura del balance y validar que totales se corresponden.

---

### Visual: Patrimonio y partidas relacionadas (detalle)
- **Tipo:** *KPI / tarjeta o tabla resumida*
- **Qué muestra:** Partidas específicas del patrimonio neto (capital, reservas, resultado).
- **Funcionalidad:** Control y análisis del patrimonio y su evolución en el periodo.

---

### Visual: Clientes / Proveedores (listados o resumen)
- **Tipo:** *tabla o tarjeta resumen*
- **Qué muestra:** Listado o agregación de saldos por clientes/proveedores.
- **Funcionalidad:** Facilita la gestión de cobros y pagos; se utiliza junto con selectores para profundizar por entidad.

---

### Visual: Empresas / Ejercicios (duplicados como selectores)
- **Tipo:** *selector (slicer)*
- **Qué muestra:** Alternativas de filtro por entidad y por ejercicio, presentes en distintos lugares de la página para conveniencia.
- **Funcionalidad:** Permiten cambiar contexto de análisis desde diferentes áreas del informe sin tener que desplazarse a un único slicer.

---

### Visual: Subcuenta (vista de desglose)
- **Tipo:** *tabla o visual de desglose*
- **Qué muestra:** Desglose de saldos y movimientos por subcuenta contable.
- **Funcionalidad:** Navegar entre cuentas contables para localizar origen de saldos y analizar impacto en el balance/resultados.

---

### Visual: Apuntes por característica (concepto / contrapartida)
- **Tipo:** *tabla o matriz*
- **Qué muestra:** Movimientos agrupados o listados por concepto y contrapartida, con importes en debe/haber.
- **Funcionalidad:** Permite analizar transacciones por su descripción contable y localizar contrapartidas frecuentes.

---

### Visual: Indic