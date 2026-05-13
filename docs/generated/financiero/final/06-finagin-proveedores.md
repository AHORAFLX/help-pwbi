## Visual: Deudas a largo plazo
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Importe total de las deudas clasificadas como a largo plazo.
- **Funcionalidad:** Permite monitorizar la carga financiera a más de un año y compararla con otros agregados del balance.

---

## Visual: Existencias
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Valor de las existencias del inventario en el periodo seleccionado.
- **Funcionalidad:** Indicador de stock que ayuda a evaluar necesidades de aprovisionamiento y su impacto en el activo circulante.

---

## Visual: Balance — Identificador de balance
- **Tipo:** Selector / filtro
- **Qué muestra:** Permite seleccionar la configuración o versión del balance a analizar.
- **Funcionalidad:** Cambia el contexto de las métricas del resto de la página según la versión de balance escogida.

---

## Visual: Disponible (Tesorería disponible)
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Liquidez inmediata o efectivo disponible.
- **Funcionalidad:** Indicador de la capacidad de la empresa para hacer frente a pagos inmediatos.

---

## Visual: Subcuenta financiera combinada
- **Tipo:** Selector / tabla resumida
- **Qué muestra:** Desglose por subcuenta de la información financiera combinada.
- **Funcionalidad:** Permite filtrar y segmentar otros visuales por subcuenta para análisis contable detallado.

---

## Visual: Ingresos financieros
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Rendimientos procedentes de inversiones financieras o ingresos no operativos.
- **Funcionalidad:** Control del impacto de los ingresos financieros en el resultado neto.

---

## Visual: Resultado antes de impuestos
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Beneficio o pérdida antes de aplicar impuestos.
- **Funcionalidad:** Indicador clave de rentabilidad previo a efectos fiscales.

---

## Visual: Total activo
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Suma del activo total del balance.
- **Funcionalidad:** Permite evaluar la dimensión del balance y sirve de base para ratios de solvencia.

---

## Visual: Variación de provisiones
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Incremento o disminución de las provisiones durante el periodo.
- **Funcionalidad:** Permite detectar cambios en expectativas de pérdidas o contingencias.

---

## Visual: Incobrables proveedores
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Importe provisionado como incobrable en cartera de proveedores (si aplica).
- **Funcionalidad:** Ayuda a medir riesgo crediticio y necesidad de provisiones adicionales.

---

## Visual: Resultado de operaciones continuadas
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Resultado atribuible a las actividades continuadas de la empresa.
- **Funcionalidad:** Se utiliza para aislar la rentabilidad recurrente de operaciones no interrumpidas.

---

## Visual: Pendiente vencido respecto del total (financiero)
- **Tipo:** Gráfico / indicador porcentual
- **Qué muestra:** Proporción del importe pendiente que está vencido frente al total pendiente.
- **Funcionalidad:** Permite controlar la morosidad relativa y priorizar acciones de cobro/pago.

### Cálculo o lógica de la medida
- **Qué expresa:** Porcentaje de importe vencido sobre el importe pendiente total.
- **Lógica:** 
  1. Sumar importe pendiente vencido.
  2. Sumar importe pendiente total.
  3. Ratio = (vencido / total) * 100.

---

## Visual: Otros gastos de explotación
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Importe de gastos de explotación clasificados como "otros".
- **Funcionalidad:** Evaluación del peso de gastos no recurrentes o no operativos dentro de la explotación.

---

## Visual: Cartera por estado de vencimiento y clasificación
- **Tipo:** Tabla / matriz con jerarquía temporal y columnas métricas
- **Qué muestra:** Desglose por proveedor, estado de vencimiento, clasificación de vencimiento, tipo de efecto, estado de la factura, número e identificador de factura y fechas (jerarquía año/trimestre/mes/día). Incluye columnas con importes: total, a cuenta y pendiente.
- **Funcionalidad:** Herramienta principal de análisis de cartera de proveedores que permite:
  - Segmentar por periodo y comprobar evolución temporal.
  - Filtrar por estado y clasificación de vencimiento.
  - Identificar facturas con importes pendientes y su detalle por proveedor.

### Cálculo o lógica de la medida
- **Qué expresa:** Agregados de la cartera que describen posición y vencimiento de las obligaciones con proveedores.
- **Lógica:** 
  1. Agrupación por proveedor y atributos de factura.
  2. Cálculo de sumatorios: Importe total de la factura, importe pagado a cuenta, importe pendiente.
  3. Aplicación de filtros temporales mediante jerarquía año/trimestre/mes/día.

---

## Visual: Activo no corriente
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Valor agregado del activo no corriente.
- **Funcionalidad:** Indicador del inmovilizado y bienes con vida útil prolongada en el balance.

---

## Visual: Resultado de explotación
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Resultado operativo antes de resultados financieros e impuestos.
- **Funcionalidad:** Medida de la rentabilidad del negocio principal.

---

## Visual: Deudas a corto plazo
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Importe de las deudas que vencen en el corto plazo.
- **Funcionalidad:** Control del pasivo corriente para gestión de liquidez.

---

## Visual: Ventas
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Importe total de ventas en el periodo seleccionado.
- **Funcionalidad:** Indicador base de ingresos operativos para análisis de evolución y márgenes.

---

## Visual: Ingresos de explotación
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Ingresos procedentes directamente de la actividad principal.
- **Funcionalidad:** Contextualiza la contribución operativa al resultado antes de gastos financieros e impuestos.

---

## Visual: Centro de coste (descripción)
- **Tipo:** Selector / slicer
- **Qué muestra:** Lista de centros de coste disponibles para filtrar el informe.
- **Funcionalidad:** Filtra métricas y visuales por centro de coste para análisis por área o departamento.

---

## Visual: Tesorería
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Posición de tesorería consolidada.
- **Funcionalidad:** Seguimiento de disponibilidad líquida y planificación de pagos.

---

## Visual: Pendiente vencido por proveedor
- **Tipo:** KPI / métrica por proveedor (gráfico o tabla)
- **Qué muestra:** Importe pendiente vencido para cada proveedor.
- **Funcionalidad:** Prioriza proveedores con mayor morosidad o riesgo de incumplimiento.

---

## Visual: Activo corriente
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Valor agregado del activo corriente.
- **Funcionalidad:** Indicador de recursos líquidos y realizables a corto plazo.

---

## Visual: Empleado (selector)
- **Tipo:** Selector / slicer
- **Qué muestra:** Lista de empleados para filtrar datos por responsable.
- **Funcionalidad:** Permite segmentar la información por gestor o responsable de cuenta.

---

## Visual: Amortizaciones
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Importe de las amortizaciones registradas en el periodo.
- **Funcionalidad:** Mide la pérdida de valor contable de los activos y su impacto en el resultado.

---

## Visual: Proveedores (saldo)
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Total agregado de obligaciones con proveedores.
- **Funcionalidad:** Indicador de pasivo comercial y base para análisis de vencimientos.

---

## Visual: Resultado financiero
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Resultado neto de ingresos y gastos financieros.
- **Funcionalidad:** Indica el impacto de la gestión financiera y endeudamiento sobre el resultado.

---

## Visual: Pendiente respecto al total (ratio)
- **Tipo:** Gráfico / indicador porcentual
- **Qué muestra:** Proporción del importe pendiente de una categoría respecto al total pendiente.
- **Funcionalidad:** Permite comparar la importancia relativa de diferentes componentes de la cartera.

### Cálculo o lógica de la medida
- **Qué expresa:** Ratio de una parte del pendiente sobre el total.
- **Lógica:** 
  1. Calcular importe de la categoría relevante.
  2. Calcular importe pendiente total.
  3. Ratio = (categoría / total) * 100.

---

## Visual: Proveedor — Pendiente por proveedor (tabla/gráfico)
- **Tipo:** Tabla o gráfico de barras por proveedor
- **Qué muestra:** Importe pendiente total, pendiente no vencido y pendiente vencido por proveedor.
- **Funcionalidad:** Identificación y priorización de proveedores por volumen de saldo pendiente.

### Cálculo o lógica de la medida
- **Qué expresa:** Distribución del importe pendiente por proveedor y por estado de vencimiento.
- **Lógica:** 
  1. Sumar importes pendientes por proveedor.
  2. Separar por categoría: No vencido / Vencido.
  3. Presentar columnas comparativas para cada proveedor.

---

## Visual: Cuenta de resultados — IdBalance (selector)
- **Tipo:** Selector / filtro
- **Qué muestra:** Permite seleccionar la versión o estructura de cuenta de resultados a mostrar.
- **Funcionalidad:** Cambia el contexto de las métricas de resultados en el informe.

---

## Visual: Empresa (selector)
- **Tipo:** Selector / slicer
- **Qué muestra:** Lista de empresas o sociedades disponibles en el modelo.
- **Funcionalidad:** Filtra todos los visuales para ver datos por entidad legal.

---

## Visual: Cliente (selector)
- **Tipo:** Selector / slicer
- **Qué muestra:** Lista de clientes para segmentación.
- **Funcionalidad:** Filtra ventas y otras métricas relacionadas por cliente.

---

## Visual: Pasivo no corriente
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Suma del pasivo a largo plazo.
- **Funcionalidad:** Medida de obligaciones financieras con vencimiento superior al año.

---

## Visual: Gastos financieros
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Importe de gastos por intereses y costes financieros.
- **Funcionalidad:** Evaluación del coste financiero que reduce la rentabilidad.

---

## Visual: Importe pendiente total (indicador)
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Suma total del importe pendiente de pago a proveedores.
- **Funcionalidad:** Indicador global de la exposición de tesorería por pagar.

### Cálculo o lógica de la medida
- **Qué expresa:** Total adeudado pendiente de pago.
- **Lógica:** Suma de los importes pendientes en la cartera de proveedores.

---

## Visual: Total patrimonio neto y pasivo
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Suma del pasivo y del patrimonio neto, equivalente al total del pasivo+PN.
- **Funcionalidad:** Verificación de equilibrio del balance y base para ratios de estructura financiera.

---

## Visual: Gastos de personal
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Importe total de gastos de personal en el periodo.
- **Funcionalidad:** Monitorización del coste laboral como componente significativo de gastos operativos.

---

## Visual: Porcentaje no vencido del total (financiero)
- **Tipo:** Gráfico / indicador porcentual
- **Qué muestra:** Proporción del importe pendiente que todavía no ha vencido respecto al total pendiente.
- **Funcionalidad:** Complementa el indicador de vencidos para entender distribución temporal del riesgo de pago.

### Cálculo o lógica de la medida
- **Qué expresa:** Porcentaje de importe no vencido sobre el importe pendiente total.
- **Lógica:** 
  1. Sumar importe pendiente no vencido.
  2. Sumar importe pendiente total.
  3. Ratio = (no vencido / total) * 100.

---

## Visual: Pasivo corriente
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Suma del pasivo con vencimiento en el corto plazo.
- **Funcionalidad:** Indicador clave para la gestión de tesorería y pagos a corto plazo.

---

## Visual: Impuestos y beneficios
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Importe de impuestos y beneficios fiscales recogidos en la cuenta de resultados.
- **Funcionalidad:** Permite aislar el impacto fiscal sobre el resultado neto.

---

## Visual: Ejercicio (selector)
- **Tipo:** Selector / slicer temporal
- **Qué muestra:** Selector del ejercicio fiscal (año) a analizar.
- **Funcionalidad:** Fija el periodo fiscal que afecta a todos los visuales del informe.

---

## Visual: Clientes (indicador)
- **Tipo:** KPI / tarjeta numérica o selector
- **Qué muestra:** Volumen o lista de clientes en el contexto analítico.
- **Funcionalidad:** Permite segmentar o visualizar métricas relacionadas con la cartera de clientes.

---

## Visual: Compras
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Total de compras registradas en el periodo.
- **Funcionalidad:** Complementa la visión de proveedores y gasto operativo.

---

## Visual: Otros resultados
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Importe de resultados clasificados fuera de explotación e intereses.
- **Funcionalidad:** Permite identificar impacto de partidas extraordinarias o no recurrentes.

---

## Visual: Patrimonio neto
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Total del patrimonio neto de la entidad.
- **Funcionalidad:** Indicador de solvencia y capacidad de absorción de pérdidas.

---

## Visual: Resultado del ejercicio
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Resultado neto del periodo tras impuestos.
- **Funcionalidad:** Medida final de la rentabilidad del periodo fiscal seleccionado.

---

## Visual: Pendiente no vencido (cartera proveedores)
- **Tipo:** KPI / tarjeta numérica
- **Qué muestra:** Importe pendiente que aún no ha alcanzado su fecha de vencimiento.
- **Funcionalidad:** Permite segmentar la cartera entre riesgo inmediato (vencido) y compromisos futuros.

---

## Visual: Pendiente total por proveedor (suma)
- **Tipo:** KPI / tarjeta numérica / totalizador
- **Qué muestra:** Suma total del importe pendiente de toda la cartera de proveedores (valor agregado).
- **Funcionalidad:**