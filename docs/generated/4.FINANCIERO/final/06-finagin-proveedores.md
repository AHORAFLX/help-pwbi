## Página: FIN.AGIN PROVEEDORES

## Visual: Deuda a largo plazo
- **Tipo:** KPI
- **Qué muestra:** Importe total de las obligaciones financieras y comerciales clasificadas como deuda a largo plazo.
- **Funcionalidad:** Permite evaluar la carga financiera con vencimiento más allá del ejercicio corriente y comparar su impacto sobre la estructura de pasivos.

---

## Visual: Existencias
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor contable de las existencias (stock) en el balance.
- **Funcionalidad:** Sirve para monitorizar el nivel de inventario y su peso en el activo corriente; útil para controlar rotación y necesidades de financiación.

---

## Visual: Balance de situación (IdBalance)
- **Tipo:** gráfico / tabla resumida
- **Qué muestra:** Consolidado del balance de situación por partidas principales (activo, pasivo, patrimonio) según la configuración del balance.
- **Funcionalidad:** Proporciona una visión estructurada del balance para análisis de solvencia y composición patrimonial.

---

## Visual: Disponible (Tesorería inmediata)
- **Tipo:** KPI
- **Qué muestra:** Liquidez disponible a corto plazo (efectivo y equivalentes).
- **Funcionalidad:** Indica la capacidad de la empresa para afrontar pagos inmediatos y gestionar tesorería operativa.

---

## Visual: Subcuentas financieras
- **Tipo:** gráfico / tabla
- **Qué muestra:** Desglose por subcuentas del ámbito financiero/combinado.
- **Funcionalidad:** Permite profundizar en partidas financieras específicas para identificar origen de variaciones (por ejemplo, cuentas bancarias, préstamos, provisiones).

---

## Visual: Ingresos financieros
- **Tipo:** KPI
- **Qué muestra:** Total de ingresos financieros obtenidos (rendimientos financieros, intereses recibidos, etc.).
- **Funcionalidad:** Valor para evaluar la contribución de actividades financieras al resultado neto.

---

## Visual: Resultado antes de impuestos
- **Tipo:** KPI
- **Qué muestra:** Resultado operativo y financiero agregado antes de aplicar impuestos.
- **Funcionalidad:** Indicador clave de rentabilidad previa a la tributación; útil para análisis de comparabilidad temporal y evaluación fiscal.

---

## Visual: Total activo
- **Tipo:** KPI
- **Qué muestra:** Suma del activo total del balance.
- **Funcionalidad:** Permite monitorizar el tamaño del balance y su evolución, base para ratios de solvencia y endeudamiento.

---

## Visual: Variación de provisiones
- **Tipo:** KPI
- **Qué muestra:** Incremento o disminución neta en las provisiones del periodo.
- **Funcionalidad:** Señala cambios en expectativas de pérdidas y en cobertura de riesgos; relevante para ajustes de resultado.

---

## Visual: Incobrables de proveedores
- **Tipo:** KPI / indicador
- **Qué muestra:** Importe reconocido como incobrable relacionado con cuentas de proveedores (ajustes o previsiones).
- **Funcionalidad:** Permite identificar deterioros y su impacto sobre la cuenta de resultados y provisiones.

---

## Visual: Resultado de operaciones continuadas
- **Tipo:** KPI
- **Qué muestra:** Resultado generado por las operaciones habituales y continuadas de la empresa.
- **Funcionalidad:** Diferencia el resultado recurrente del extraordinario; útil para análisis de negocio base.

---

## Visual: Pendiente vencido sobre total (combinado)
- **Tipo:** KPI / porcentaje
- **Qué muestra:** Porcentaje del importe pendiente que está vencido respecto del total pendiente.
- **Funcionalidad:** Indicador de calidad de la cartera de pagos; ayuda a priorizar acciones de cobro y gestión de proveedores.

### Cálculo o lógica de la medida
- **Qué expresa:** Porcentaje de importe vencido sobre el total de importe pendiente.
- **Lógica:**
  1. Sumar importe pendiente para partidas con estado "vencido".
  2. Dividir por la suma del importe pendiente total.
  3. Multiplicar por 100 para obtener porcentaje.

---

## Visual: Otros gastos de explotación
- **Tipo:** KPI
- **Qué muestra:** Total de otros gastos operativos no incluidos en categorías principales.
- **Funcionalidad:** Permite monitorizar costes que afectan al resultado operativo y detectar desviaciones.

---

## Visual: Estado de vencimiento y clasificación por vencimiento (tabla detallada)
- **Tipo:** tabla / matriz con jerarquía temporal y desglose por proveedor
- **Qué muestra:** Lista detallada de efectos (facturas/partidas) por proveedor con:
  - Estado de vencimiento (vencido, no vencido),
  - Clasificación de vencido (intervalos de antigüedad),
  - Datos de proveedor, fechas de vencimiento y factura (jerarquía año/trimestre/mes/día),
  - Tipo de efecto y estado interno,
  - Identificador de factura y número de factura,
  - Importes: importe total, importe a cuenta y pendiente.
- **Funcionalidad:** Herramienta principal para gestión de cartera de proveedores y seguimiento de posiciones vencidas; permite filtrar por periodos y proveedores, analizar antigüedad y priorizar acciones de pago o reclamación.

### Cálculo o lógica de la medida
- **Qué expresa:** Detalle de saldos pendientes y su posición temporal por proveedor y factura.
- **Lógica:**
  1. Agrupar por proveedor, id de factura y fecha de vencimiento.
  2. Calcular sumas por partida:
     - Importe total de la factura.
     - Importe ya abonado a cuenta.
     - Importe pendiente = Importe total - Importe a cuenta.
  3. Determinar estado de vencimiento según comparación de fecha de vencimiento con la fecha de análisis.
  4. Clasificar antigüedad en tramos (no vencido, 0-30d, 31-60d, 61-90d, >90d) para la clasificación vencido.

---

## Visual: Activo no corriente
- **Tipo:** KPI
- **Qué muestra:** Valor del activo no corriente (inmovilizado material e intangibles).
- **Funcionalidad:** Indica inversión a largo plazo y base amortizable; importante para análisis de capacidad productiva.

---

## Visual: Resultado de explotación
- **Tipo:** KPI
- **Qué muestra:** Resultado operativo antes de resultados financieros e impuestos.
- **Funcionalidad:** Medida central de la rentabilidad del negocio operativo.

---

## Visual: Deudas a corto plazo (Deudas C/P)
- **Tipo:** KPI
- **Qué muestra:** Importe de obligaciones con vencimiento dentro del periodo corriente (corto plazo).
- **Funcionalidad:** Ayuda a dimensionar necesidades de liquidez y vencimientos próximos.

---

## Visual: Ventas
- **Tipo:** KPI
- **Qué muestra:** Total de ingresos por ventas en el periodo seleccionado.
- **Funcionalidad:** Indicador principal de actividad comercial y referencia para márgenes y ratios.

---

## Visual: Ingresos de explotación
- **Tipo:** KPI
- **Qué muestra:** Ingresos derivados de la actividad operativa principal.
- **Funcionalidad:** Permite aislar el rendimiento operativo frente a ingresos financieros o extraordinarios.

---

## Visual: Centros de coste (descripción)
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Listado de centros de coste para filtrar el resto del informe.
- **Funcionalidad:** Permite segmentar la información por centro de responsabilidad para análisis por área o coste.

---

## Visual: Tesorería (flujo disponible)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Saldo de tesorería disponible considerando posiciones líquidas y cuentas operativas.
- **Funcionalidad:** Base para decisiones de pago y gestión diaria de caja.

---

## Visual: Pendiente vencido por proveedor (resumen)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma del importe pendiente vencido por proveedor o agregado de proveedores.
- **Funcionalidad:** Indicador para detectar proveedores con saldos vencidos y priorizar conciliaciones o pagos.

---

## Visual: Activo corriente
- **Tipo:** KPI
- **Qué muestra:** Total del activo corriente (tesorería, existencias, cuentas por cobrar).
- **Funcionalidad:** Relevante para evaluación de liquidez y capital circulante.

---

## Visual: Empleado (selector)
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Listado de empleados para filtrar datos relacionados (responsables de cuenta o centros de coste).
- **Funcionalidad:** Permite analizar partidas o procesos asociadas a responsables concretos.

---

## Visual: Amortizaciones
- **Tipo:** KPI
- **Qué muestra:** Importe acumulado de amortizaciones del periodo.
- **Funcionalidad:** Impacto periódico en resultados por consumo de activos fijos; importante para cálculo de resultado operativo.

---

## Visual: Proveedores (totales)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número o importe agregado asociado a proveedores (por ejemplo, saldo total de proveedores).
- **Funcionalidad:** Visión rápida del volumen de la cuenta proveedores en el balance.

---

## Visual: Resultado financiero
- **Tipo:** KPI
- **Qué muestra:** Resultado neto derivado de ingresos y gastos financieros (diferencia entre ingresos financieros y gastos financieros).
- **Funcionalidad:** Permite evaluar coste neto financiero y su impacto en la rentabilidad.

---

## Visual: Pendiente respecto al total (porcentual)
- **Tipo:** KPI / porcentaje
- **Qué muestra:** Porcentaje del importe pendiente de una categoría respecto al total de la cartera.
- **Funcionalidad:** Útil para medir la concentración de saldos en subgrupos (por ejemplo, por proveedor o tipo de efecto).

---

## Visual: Proveedor vs pendiente (ranking por proveedor)
- **Tipo:** gráfico / tabla (ranking)
- **Qué muestra:** Desglose por proveedor con importes pendientes, importe no vencido e importe vencido.
- **Funcionalidad:** Identifica proveedores con mayor exposición pendiente y muestra composición entre vencido y no vencido para priorizar gestión.

### Cálculo o lógica de la medida
- **Qué expresa:** Distribución del importe pendiente por proveedor y su estado de vencimiento.
- **Lógica:**
  1. Agrupar por proveedor.
  2. Calcular sumas de pendiente total, pendiente no vencido y pendiente vencido.
  3. Ordenar por importe pendiente para generar ranking.

---

## Visual: Cuenta de resultados (IdBalance)
- **Tipo:** gráfico / tabla resumida
- **Qué muestra:** Estructura de la cuenta de resultados segmentada por identificadores de balance configurados.
- **Funcionalidad:** Permite analizar partidas de ingresos y gastos que conforman el resultado del ejercicio.

---

## Visual: Empresa (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empresas o sociedades multientidad para filtrar los datos del informe.
- **Funcionalidad:** Permite cambiar el contexto del análisis entre entidades del grupo.

---

## Visual: Cliente (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de clientes para posibles filtros cruzados con la gestión de proveedores u otras métricas.
- **Funcionalidad:** Facilita el filtrado por contrapartida comercial cuando sea necesario comparar posiciones.

---

## Visual: Pasivo no corriente
- **Tipo:** KPI
- **Qué muestra:** Total de pasivos con vencimiento a largo plazo.
- **Funcionalidad:** Elemento clave para el análisis estructural del pasivo y cálculo de ratios de endeudamiento a largo plazo.

---

## Visual: Gastos financieros
- **Tipo:** KPI
- **Qué muestra:** Total de costes financieros incurridos (intereses, comisiones).
- **Funcionalidad:** Útil para evaluar coste de la financiación y su efecto sobre resultados.

---

## Visual: Importe pendiente agregado
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma total del importe pendiente de la cartera de proveedores.
- **Funcionalidad:** Indicador principal de la cuantía de obligaciones pendientes de pago.

---

## Visual: Total patrimonio neto y pasivo
- **Tipo:** KPI
- **Qué muestra:** Suma del patrimonio neto más el pasivo (equivalente al total pasivo y patrimonio en el balance).
- **Funcionalidad:** Verificación de equilibrio del balance y seguimiento del tamaño total del pasivo y recursos propios.

---

## Visual: Gastos de personal
- **Tipo:** KPI
- **Qué muestra:** Importe total de gastos de personal del periodo.
- **Funcionalidad:** Control del coste laboral como componente significativo de la estructura de costes.

---

## Visual: No vencido del total (combinado)
- **Tipo:** KPI / porcentaje
- **Qué muestra:** Porcentaje o importe de la cartera que no está vencida respecto al total.
- **Funcionalidad:** Complementa el indicador de vencido para evaluar el riesgo de pago a corto plazo.

---

## Visual: Pasivo corriente
- **Tipo:** KPI
- **Qué muestra:** Total de obligaciones con vencimiento en el corto plazo.
- **Funcionalidad:** Permite dimensionar necesidades de pago en el periodo y analizar perfil de vencimientos.

---

## Visual: Impuestos / beneficios
- **Tipo:** KPI
- **Qué muestra:** Importe neto de impuestos y beneficios fiscales del periodo.
- **Funcionalidad:** Permite evaluar la carga fiscal y su repercusión sobre el resultado neto.

---

## Visual: Ejercicio (selector)
- **Tipo:** selector (slicer) / lista temporal
- **Qué muestra:** Periodos contables (ejercicios) para filtrar el resto del informe.
- **Funcionalidad:** Cambia el contexto temporal del análisis (ejercicio fiscal) para comparar años y realizar análisis históricos.

---

## Visual: Clientes (totales)
- **Tipo:** KPI
- **Qué muestra:** Indicador agregado relacionado con clientes (por ejemplo, saldo o número de cuentas).
- **Funcionalidad:** Uso complementario para análisis de contrapartes y comparación con proveedores.

---

## Visual: Compras
- **Tipo:** KPI
- **Qué muestra:** Total de compras realizadas en el periodo.
- **Funcionalidad:** Referencia para comparar con cuentas de proveedores y analizar compras frente a pagos pendientes.

---

## Visual: Otros resultados
- **Tipo:** KPI
- **Qué muestra:** Resultado de partidas no recurrentes o extraordinarias.
- **Funcionalidad:** Aislar efectos no operativos para una lectura más limpia de la rentabilidad habitual.

---

## Visual: Patrimonio neto
- **Tipo:** KPI
- **Qué muestra:** Valor del patrimonio neto de la entidad.
- **Funcionalidad:** Indicador clave de solvencia y recursos propios disponibles.

---

## Visual: Resultado del ejercicio
- **Tipo:** KPI
- **Qué muestra:** Resultado final del periodo después de impuestos.
- **Funcionalidad:** Medida de rentabilidad neta que sirve para la toma de decisiones estratégicas y reparto de resultados.

---

## Visual: Pendiente no vencido por proveedor (resumen)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe pendiente que aún no ha vencido, por proveedor o agregado.
- **Funcionalidad:** Ayuda a planificar pagos futuros y gestionar flujo de tesorería antes de que se produzcan vencimientos.

---