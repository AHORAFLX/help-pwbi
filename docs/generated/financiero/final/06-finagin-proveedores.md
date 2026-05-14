---

## Visual: Deudas a largo plazo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe agregado de las deudas clasificadas como largo plazo según el balance.
- **Funcionalidad:** Permite evaluar el nivel de endeudamiento a largo plazo de la compañía y compararlo con otros conceptos del pasivo.

---

## Visual: Existencias
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor total de las existencias en inventario.
- **Funcionalidad:** Indicador rápido del stock valorado que participa en la evaluación del activo corriente.

---

## Visual: Balance de situación (selección de cuenta)
- **Tipo:** Selector / lista (posible slicer o control de navegación)
- **Qué muestra:** Identificador o categoría del balance de situación para filtrar otros visuales del panel.
- **Funcionalidad:** Permite cambiar la dimensión de balance mostrada en las tarjetas y gráficos relacionados (activo, pasivo, patrimonio).

---

## Visual: Disponible (tesorería inmediata)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Liquidez disponible inmediata (efectivo y equivalentes).
- **Funcionalidad:** Medir la posición de caja y su capacidad para hacer frente a obligaciones a corto plazo.

---

## Visual: Subcuenta financiera combinada
- **Tipo:** Selector / filtro
- **Qué muestra:** Subcuenta financiera para segmentar los datos contables visibles en la página.
- **Funcionalidad:** Filtra el conjunto de cuentas o valores mostrados en las tarjetas y en la tabla de cartera de proveedores.

---

## Visual: Ingresos financieros
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de ingresos financieros registrados en el periodo seleccionado.
- **Funcionalidad:** Ayuda a separar la rentabilidad financiera de la operativa para análisis de resultados.

---

## Visual: Resultado antes de impuestos
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Beneficio o pérdida antes de aplicar impuestos en el periodo.
- **Funcionalidad:** Indicador clave de resultado operativo y financiero previo a cargas fiscales.

---

## Visual: Total activo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma del activo (total) de la compañía según balance.
- **Funcionalidad:** Valor de referencia para análisis de estructura patrimonial y ratios de solvencia.

---

## Visual: Variación de provisiones
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Incremento o disminución de provisiones respecto al periodo anterior.
- **Funcionalidad:** Señala cambios en estimaciones de obligaciones futuras o pérdidas esperadas.

---

## Visual: Incobrable por proveedores
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe considerado incobrable relacionado con proveedores (saldos o ajustes).
- **Funcionalidad:** Permite vigilar el riesgo de crédito y ajustes contables asociados a proveedores.

---

## Visual: Resultado de operaciones continuadas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado atribuible a operaciones ordinarias continuadas.
- **Funcionalidad:** Distingue el beneficio recurrente frente a resultados extraordinarios o discontinuados.

---

## Visual: Proporción pendiente vencido del total (financiero combinado)
- **Tipo:** Gráfico / KPI (porcentaje)
- **Qué muestra:** Proporción del importe pendiente que está vencido respecto al total pendiente.
- **Funcionalidad:** Indicador de riesgo de impago y deterioro de la cartera de proveedores; útil para priorizar gestión de cobros/pagos.

---

## Visual: Otros gastos de explotación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe de otros gastos operativos no incluidos en partidas principales.
- **Funcionalidad:** Permite analizar la estructura de gastos y su impacto en el resultado de explotación.

---

## Visual: Estado de vencimiento y clasificación por vencimiento (tabla detallada)
- **Tipo:** Tabla / matriz detallada
- **Qué muestra:** Listado de efectos/facturas de proveedores con:
  - Estado de vencimiento (vencido/no vencido),
  - Clasificación por rango de vencimiento,
  - Proveedor,
  - Fechas de vencimiento y factura (con jerarquía año/trimestre/mes/día),
  - Tipo de efecto y estado,
  - Número de factura,
  - Importe total, importe a cuenta y importe pendiente (suma).
- **Funcionalidad:** Herramienta principal para análisis granular de la cartera de proveedores: consultar vencimientos, calcular importes pendientes por factura y filtrar por proveedor o periodo.
### Cálculo o lógica de la medida
- **Qué expresa:** Totales por factura y estado de vencimiento, así como importes pendientes agregados.
- **Lógica:** 
  1. Mostrar cada registro de la cartera con sus fechas y clasificación de vencimiento.
  2. Agrupar/filtrar por proveedor, periodo o estado.
  3. Calcular sumatorios de Importe total, Importe a cuenta y Importe pendiente por las agrupaciones seleccionadas.

---

## Visual: Activo no corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor agregado del activo no corriente (inmovilizado, inversiones a largo plazo).
- **Funcionalidad:** Indica la inversión en activos no líquidos y su peso en el balance.

---

## Visual: Resultado de explotación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado operativo antes de resultados financieros e impuestos.
- **Funcionalidad:** Medir la rentabilidad del negocio principal sin efectos financieros.

---

## Visual: Deudas a corto plazo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe agregado de deudas clasificadas como corto plazo.
- **Funcionalidad:** Evaluar obligaciones que vencen en el corto plazo y su repercusión en la tesorería.

---

## Visual: Ventas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de ventas registradas en el periodo.
- **Funcionalidad:** Indicador de actividad comercial que se cruza con cuentas de proveedores y compras.

---

## Visual: Ingresos de explotación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de ingresos derivados de la actividad operativa principal.
- **Funcionalidad:** Permite contrastar ingresos operativos con gastos y obtener márgenes operativos.

---

## Visual: Centros de coste (descripción)
- **Tipo:** Selector / filtro
- **Qué muestra:** Descripción del centro de coste para segmentar análisis por responsabilidad o unidad.
- **Funcionalidad:** Filtra los importes y KPIs por centro de coste, útil para análisis de control interno y imputación de gastos.

---

## Visual: Tesorería
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Posición de tesorería total (efectivo y equivalentes líquidos).
- **Funcionalidad:** Indicador de capacidad de pago inmediato y base para decisiones de corto plazo.

---

## Visual: Pendiente vencido por proveedor (agregado)
- **Tipo:** Gráfico / KPI
- **Qué muestra:** Suma del importe pendiente vencido por proveedor agregado.
- **Funcionalidad:** Identificar la exposición por proveedor y priorizar acciones de seguimiento o negociación.

---

## Visual: Activo corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor total del activo corriente (efectivo, clientes, existencias).
- **Funcionalidad:** Indica recursos disponibles en corto plazo para cubrir pasivos corrientes.

---

## Visual: Empleado (selector)
- **Tipo:** Selector / filtro
- **Qué muestra:** Selección de empleado para filtrar datos (puede servir para auditoría o responsable de cuenta).
- **Funcionalidad:** Limitar la vista de datos a la unidad o persona responsable (por ejemplo, gestor de cuentas a pagar).

---

## Visual: Amortizaciones
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de amortizaciones contabilizadas en el periodo.
- **Funcionalidad:** Evaluar carga de amortización que afecta al resultado y al valor neto de activos.

---

## Visual: Proveedores (total)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total asociado a proveedores (saldo agregado).
- **Funcionalidad:** Mide la magnitud de la deuda con proveedores como referencia para negociar condiciones.

---

## Visual: Resultado financiero
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Neto entre ingresos y gastos financieros.
- **Funcionalidad:** Permite aislar el impacto financiero sobre el resultado global.

---

## Visual: Proporción pendiente respecto al total (financiero combinado)
- **Tipo:** Gráfico / KPI (porcentaje)
- **Qué muestra:** Parte del importe pendiente en relación con el total de partidas consideradas.
- **Funcionalidad:** Medir cuánta parte de la cartera está pendiente y evaluar esfuerzo de gestión necesario.

---

## Visual: Proveedor vs pendiente por proveedor (gráfico)
- **Tipo:** Gráfico de barras o columna
- **Qué muestra:** Comparativa por proveedor del importe pendiente total, pendiente no vencido y pendiente vencido.
- **Funcionalidad:** Identificar cuáles son los proveedores con mayor exposición y si esa exposición está vencida o no.
- **Nota:** Este visual tiene un filtro activo que limita la visualización a un subconjunto de proveedores o criterios.

---

## Visual: Cuenta de resultados (selección de subcuenta)
- **Tipo:** Selector / lista (navegación por cuenta de resultados)
- **Qué muestra:** Identificador de elementos del estado de resultados para filtrar otros visuales.
- **Funcionalidad:** Permite alternar entre distintas partidas del resultado para ver su impacto en la página.

---

## Visual: Empresa (selector)
- **Tipo:** Selector / filtro
- **Qué muestra:** Empresa o sociedad consolidada sobre la que se visualizan los datos.
- **Funcionalidad:** Cambia el alcance del informe para análisis por entidad legal o consolidada.

---

## Visual: Cliente (selector)
- **Tipo:** Selector / filtro
- **Qué muestra:** Cliente para filtrar información relacionada (puede utilizarse para cruces con proveedores o comprobaciones).
- **Funcionalidad:** Filtrar la información en contexto, por ejemplo, cuando se analizan relaciones comerciales y compensaciones.

---

## Visual: Pasivo no corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe agregado del pasivo no corriente.
- **Funcionalidad:** Indicador de obligaciones a largo plazo y su peso en la estructura financiera.

---

## Visual: Gastos financieros
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de gastos financieros registrados en el periodo.
- **Funcionalidad:** Control del coste financiero que reduce el resultado financiero.

---

## Visual: Importe pendiente total (sumatorio)
- **Tipo:** KPI / tarjeta / totalizador
- **Qué muestra:** Suma de todos los importes pendientes en cartera de proveedores.
- **Funcionalidad:** Valor global de la deuda pendiente con proveedores; referencia para la gestión global de pasivos.

---

## Visual: Total de pasivo y patrimonio neto
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma del patrimonio neto más el pasivo (total PN y pasivo).
- **Funcionalidad:** Comprobación básica de equilibrio contable frente al total activo.

---

## Visual: Gastos de personal
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de gastos de personal en el periodo.
- **Funcionalidad:** Permite evaluar el peso de la masa salarial sobre los costes totales.

---

## Visual: Proporción no vencida del total (financiero combinado)
- **Tipo:** Gráfico / KPI (porcentaje)
- **Qué muestra:** Porcentaje del importe pendiente que aún no está vencido respecto al total pendiente.
- **Funcionalidad:** Complementa la visión de vencimiento para priorizar acciones en la cartera.

---

## Visual: Pasivo corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe agregado del pasivo corriente.
- **Funcionalidad:** Indica obligaciones a corto plazo y su presión sobre la liquidez.

---

## Visual: Impuestos y beneficios
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Carga fiscal (impuestos/beneficios) neta del periodo.
- **Funcionalidad:** Refleja el impacto fiscal en el resultado final.

---

## Visual: Ejercicio (selector)
- **Tipo:** Selector / filtro
- **Qué muestra:** Ejercicio fiscal o año contable para filtrar todos los datos de la página.
- **Funcionalidad:** Cambio principal de periodo para análisis temporal y comparativo.

---

## Visual: Clientes (total)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total agregado asociado a clientes (por ejemplo saldo o facturación).
- **Funcionalidad:** Punto de referencia para comparar cartera de clientes frente a proveedores.

---

## Visual: Compras
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total de compras registradas en el periodo.
- **Funcionalidad:** Usado para analizar consumo y relación con proveedores principales.

---

## Visual: Otros resultados
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe de resultados no recurrentes u otras partidas extraordinarias.
- **Funcionalidad:** Aislar impactos no operativos en la cuenta de resultados.

---

## Visual: Patrimonio neto
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor del patrimonio neto de la entidad.
- **Funcionalidad:** Base para análisis de solvencia y apalancamiento.

---

## Visual: Resultado del ejercicio
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado neto del ejercicio tras impuestos.
- **Funcionalidad:** Medir la rentabilidad final una vez contabilizados todos los efectos.

---

## Visual: Pendiente no vencido (por proveedor)
- **Tipo:** KPI / tarjeta o gráfico resumido
- **Qué muestra:** Importe pendiente que todavía no ha vencido, desagregado por proveedor en otros visuales.
- **Funcionalidad:** Identificar margen de tiempo disponible para gestionar pagos sin entrar en mora.

---

## Nota sobre medidas y cálculos
- No se disponen de medidas DAX explícitas en el contexto proporcionado.
- Las visualizaciones que muestran importes agregados utilizan sumatorios sobre campos de importe (por ejemplo: importe total, importe a cuenta e importe pendiente) y clasificaciones contables para construir los KPIs y la tabla detallada.
- Para cualquier medida nueva o modificación es recomendable:
  1. Definir claramente la métrica (por ejemplo, Importe pendiente = Importe total - Importe a cuenta).
  2. Aplicar filtros de periodo, empresa y proveedor mediante los selectores disponibles.
  3. Verificar jerarquías de fecha en tablas para habilitar variaciones por año/trimestre/mes/día.