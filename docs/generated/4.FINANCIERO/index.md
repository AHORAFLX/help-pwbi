# Resumen Ejecutivo - Financiero

Resumen ejecutivo del informe financiero que agrupa cuenta de resultados, balance, mayor diario y gestión de tesorería y cartera.

---

## 1) Resumen ejecutivo

- **Objetivo:** Proveer una visión consolidada de la salud financiera y operacional para apoyar decisiones de dirección y gestión de tesorería.

- **Principales KPIs/ámbitos:** Ventas (actual y acumulado), EBITDA y variación, Resultado antes de impuestos, Tesorería y Cash Flow, Patrimonio Neto, Activo y Pasivo (corriente y no corriente), Deudas c/p y l/p, Pendiente clientes (vencido/no vencido), Pendiente proveedores.

- **Audiencia:** Dirección financiera, control de gestión, tesorería y equipos de gestión de cartera (clientes/proveedores).

---

## 2) Alcance y fuentes de datos

- **Alcance funcional:** Balance de situación, cuenta de resultados, mayor diario (apuntes), indicadores de tesorería, gestión de cartera de clientes y proveedores, y configuración contable.

- **Fuentes de datos:** Sistema contable (apuntes y subcuentas), maestro de clientes, maestro de proveedores, cartera clientes/proveedores (facturas, vencimientos), calendario/ejercicios, centros de coste y datos de empleados/empresas para segmentación.

- **Periodicidad/calidad:** Actualización mensual y diaria para apuntes; controles de calidad mediante conciliaciones contables y validaciones de integridad sobre importes y vencimientos.

---

## 3) Estructura por páginas

- FINANCIERO: **Objetivo:** Resumen financiero global. **Qué muestra:** KPIs principales (ventas, EBITDA, margen, tesorería, patrimonio neto, activos y pasivos) y series temporales por año/mes/trimestre. **Funcionalidad:** Filtrado por ejercicio, mes, cliente/proveedor y subcuenta. **Audiencia:** Dirección y analistas.

- FIN.BALANCE: **Objetivo:** Detalle del balance de situación. **Qué muestra:** Activo corriente/no corriente, pasivo corriente/no corriente, patrimonio neto, ratios (liquidez, solvencia, endeudamiento) y evolución acumulada. **Funcionalidad:** Desglose por epígrafe y subcuenta. **Audiencia:** Control de gestión y contabilidad.

- FIN.CTA RESULTADOS: **Objetivo:** Análisis de la cuenta de resultados y flujos. **Qué muestra:** Ingresos de explotación, gastos, resultados financieros, amortizaciones, impuestos y cash flow (mensual y acumulado). **Funcionalidad:** Comparación mes a mes y acumulados por ejercicio. **Audiencia:** Dirección financiera y control de explotación.

- FIN.DIARIO: **Objetivo:** Consulta del mayor y detalle de asientos. **Qué muestra:** Apuntes con fecha, asiento, documento, cuenta/subcuenta, debe, haber y saldo. **Funcionalidad:** Filtro por ejercicio, subcuenta, centro de coste y exportación de detalle. **Audiencia:** Contabilidad y auditoría.

- FIN.AGIN CLIENTES: **Objetivo:** Gestión de la cartera de clientes. **Qué muestra:** Importe pendiente, vencido/no vencido, antigüedad, detalle por factura y cliente, % pendiente respecto total. **Funcionalidad:** Filtros por estado de vencimiento, cliente y rango de fechas; permite priorizar acciones de cobro. **Audiencia:** Tesorería y gestión de cobros.

- FIN.AGIN PROVEEDORES: **Objetivo:** Gestión de obligaciones a proveedores. **Qué muestra:** Importes pendientes por proveedor, vencimientos, incobrables y clasificación por periodo. **Funcionalidad:** Filtros por proveedor, estado de vencimiento y rango temporal; soporte para planificación de pagos. **Audiencia:** Tesorería y compras.

- FIN.CONFIGURACIÓN: **Objetivo:** Parámetros y mappings contables. **Qué muestra:** Epígrafes, balances configurados, cuentas de configuración y parámetros usados en los demás visuales. **Funcionalidad:** Referencia para auditoría y ajustes de reporte. **Audiencia:** Equipo de control y administradores del modelo.

---

## 4) Cómo usar el informe

### Filtros principales y su uso

- **Ejercicio/Año:** Seleccionar el ejercicio para comparar periodos y ver acumulados.

- **Mes/Trimestre/Fecha:** Filtrar series temporales y activar jerarquías en gráficos para drill down.

- **Empresa/Empresa seleccionada:** Filtrar datos por entidad cuando hay múltiples empresas consolidadas.

- **Cliente / Proveedor:** Seleccionar entidad para ver detalle de cartera y facturas asociadas.

- **Subcuenta / IdBalance / Epígrafe:** Limitar el análisis a cuentas específicas del balance o de la cuenta de resultados.

- **Centro de coste:** Segmentar costes y resultados por área operativa.

- **Estado de vencimiento / Clasificación:** Aplicar sobre páginas de cartera para priorizar cobros/pagos.

### Navegación e interacciones

- **Selección en gráficos filtra tablas:** Hacer clic en una barra/serie aplica el filtro a tablas y KPIs en la página.

- **Drill en jerarquía de fechas:** Utilizar jerarquía Año → Trimestre → Mes → Día para explorar detalle temporal.

- **Detalles desde tablas:** Exportar filas de tablas con detalle (apuntes, facturas) para conciliaciones o análisis externo.

- **Slicers persistentes:** Ajustar slicers globales (ejercicio, empresa) para mantener contexto al navegar entre páginas.

### Lectura de KPIs y recomendaciones

- **Tesorería baja:** Revisar cobros pendientes vencidos y planificar pagos; priorizar reducción de saldos proveedores si hay disponibilidad.

- **Pendiente vencido alto:** Priorizar acciones de gestión de cobro por clientes con mayor importe pendiente y revisar posibles incobrables.

- **Margen o EBITDA decreciente:** Analizar desglose de gastos de explotación y compras para identificar incrementos de coste.

- **Ratio de endeudamiento alto:** Evaluar estructura de pasivos (c/p vs l/p) y alternativas de refinanciación o reducción de deuda.

- **Variaciones significativas mes a mes:** Revisar apuntes en la página DIARIO y detectar ajustes contables o errores de imputación.

---

## 5) Glosario breve

- **Ventas:** Ingresos por actividad comercial antes de descuentos y devoluciones.

- **EBITDA:** Resultado operativo antes de amortizaciones, intereses e impuestos; indicador de rentabilidad operativa.

- **Resultado antes de impuestos (BAI):** Resultado antes de aplicar la carga fiscal.

- **Tesorería / Cash Flow:** Saldo disponible en caja y bancos y flujo de efectivo generado/consumido.

- **Patrimonio Neto:** Diferencia entre activos y pasivos; refleja recursos propios.

- **Activo corriente / Pasivo corriente:** Partes del balance con expectativa de liquidación en el corto plazo (12 meses).

- **Pendiente vencido / No vencido:** Importe de facturas pendientes clasificadas por su estado de vencimiento.

- **Incobrable:** Importe evaluado como sin probabilidad razonable de cobro.

- **Subcuenta / Apunte:** Unidad contable que agrupa movimientos detallados en el mayor.

- **Epígrafe:** Agrupación configurada para presentar partidas del balance o cuenta de resultados.