---

## Visual: Deudas a largo plazo
- **Tipo:** KPI
- **Qué muestra:** Importe total de las deudas con vencimiento a largo plazo.
- **Funcionalidad:** Permite evaluar la exposición financiera a largo plazo y comparar con otros pasivos para analizar la estructura de financiación.

---

## Visual: Existencias (stock)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor contable de las existencias o inventario.
- **Funcionalidad:** Indicador del capital inmovilizado en inventario; se usa para analizar rotación y necesidades de aprovisionamiento.

---

## Visual: Identificador del balance (balance de situación)
- **Tipo:** selector / KPI contextual
- **Qué muestra:** Selección o visualización por identificador del balance de situación.
- **Funcionalidad:** Permite filtrar o mostrar elementos del balance concreto (por ejemplo distintas versiones o niveles de consolidación).

---

## Visual: Disponible (liquidez inmediata)
- **Tipo:** KPI
- **Qué muestra:** Liquidez disponible (fondos líquidos o equivalentes).
- **Funcionalidad:** Mide la posición de tesorería inmediata para cubrir pagos a corto plazo.

---

## Visual: Subcuenta financiera (detalle contable)
- **Tipo:** selector / tabla resumida
- **Qué muestra:** Desglose por subcuentas financieras para analizar saldos por cuenta.
- **Funcionalidad:** Permite filtrar y profundizar en las cuentas contables que afectan a la posición financiera.

---

## Visual: Ingresos financieros
- **Tipo:** KPI
- **Qué muestra:** Total de ingresos financieros (por intereses, inversiones financieras, etc.).
- **Funcionalidad:** Evalúa la contribución de las actividades financieras al resultado.

---

## Visual: Resultado antes de impuestos
- **Tipo:** KPI
- **Qué muestra:** Resultado empresarial antes de aplicar impuestos.
- **Funcionalidad:** Indicador clave de rentabilidad operativo-financiera antes de la carga fiscal.

---

## Visual: Total activo
- **Tipo:** KPI
- **Qué muestra:** Suma del activo total del balance.
- **Funcionalidad:** Indicador de tamaño del balance y base para ratios de estructura financiera.

---

## Visual: Variación de provisiones
- **Tipo:** KPI
- **Qué muestra:** Cambio en las provisiones durante el periodo.
- **Funcionalidad:** Ayuda a detectar incrementos o liberaciones de provisiones que impactan el resultado.

---

## Visual: Incobrables proveedores
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe considerado incobrable relacionado con proveedores (posibles deudas incurridas o saldos ajustados).
- **Funcionalidad:** Señala riesgos de crédito y necesidades de provisiones por incobrables.

---

## Visual: Resultado de operaciones continuadas
- **Tipo:** KPI
- **Qué muestra:** Resultado atribuible a las operaciones que se consideran continuadas.
- **Funcionalidad:** Permite separar el resultado recurrente del resultado por operaciones discontinuadas o extraordinarias.

---

## Visual: Pendiente vencido respecto del total (financiero combinado)
- **Tipo:** KPI / porcentaje
- **Qué muestra:** Porcentaje del importe pendiente que está vencido respecto al total pendiente.
- **Funcionalidad:** Indicador de morosidad relativa; útil para priorizar gestión de cobros/pagos.

---

## Visual: Otros gastos de explotación
- **Tipo:** KPI
- **Qué muestra:** Total de otros gastos operativos no clasificados en partidas principales.
- **Funcionalidad:** Control de costes operativos no recurrentes o auxiliares que afectan a la rentabilidad.

---

## Visual: Cartera de proveedores — detalle por estado y vencimiento
- **Tipo:** tabla / matriz (detalle con jerarquía temporal)
- **Qué muestra:** Listado de efectos y facturas de proveedores con estado de vencimiento, clasificación de vencidos, proveedor, fechas (jerarquía: año/trimestre/mes/día), tipo de efecto, estado de documento, número de factura y totales por importe (importe total, importe a cuenta, importe pendiente).
- **Funcionalidad:** Herramienta principal para el análisis de la cartera de proveedores y gestión de pagos: permite filtrar por periodo, identificar vencimientos, importe pendiente por factura y segmentar por proveedor y estado.
  
### Cálculo o lógica de la medida
- **Qué expresa:** Sumas de importes en la cartera de proveedores y desglose por estado/vencimiento.
- **Lógica:**
  1. Suma del importe total por factura para mostrar el volumen bruto.
  2. Suma del importe a cuenta para reflejar pagos parciales aplicados.
  3. Suma del importe pendiente para indicar saldo abierto por factura.
  4. Filtrado por jerarquía de fecha para análisis temporal (año/trimestre/mes/día).
  5. Agrupación por proveedor, estado y clasificación de vencimiento para priorizar acciones.

---

## Visual: Activo no corriente
- **Tipo:** KPI
- **Qué muestra:** Valor agregado del activo no corriente (inmovilizado).
- **Funcionalidad:** Mide la inversión a largo plazo en activos fijos.

---

## Visual: Resultado de explotación
- **Tipo:** KPI
- **Qué muestra:** Resultado operativo antes de resultados financieros e impuestos.
- **Funcionalidad:** Indicador de la rentabilidad operativa del negocio.

---

## Visual: Deudas a corto plazo
- **Tipo:** KPI
- **Qué muestra:** Importe total de las deudas con vencimiento a corto plazo (pasivo corriente).
- **Funcionalidad:** Útil para valorar necesidades de liquidez y obligaciones inmediatas.

---

## Visual: Ventas
- **Tipo:** KPI
- **Qué muestra:** Importe total de ventas en el periodo.
- **Funcionalidad:** Métrica base para análisis de ingresos y para cruzar con gastos y márgenes.

---

## Visual: Ingresos de explotación
- **Tipo:** KPI
- **Qué muestra:** Total de ingresos procedentes de la actividad principal de la empresa.
- **Funcionalidad:** Permite comparar la actividad comercial con costes operativos.

---

## Visual: Centro de coste (descripción)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de centros de coste para filtrar el informe.
- **Funcionalidad:** Permite segmentar indicadores por centro de coste para análisis de rentabilidad y control presupuestario.

---

## Visual: Tesorería
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Posición de tesorería global (flujo de caja disponible).
- **Funcionalidad:** Indicador principal de liquidez que ayuda a planificar pagos a proveedores y otras obligaciones.

---

## Visual: Pendiente vencido por proveedor (suma)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total agregado de importe pendiente vencido por proveedores.
- **Funcionalidad:** Útil para cuantificar la exposición por impagos y priorizar acreedores con más antigüedad.

---

## Visual: Activo corriente
- **Tipo:** KPI
- **Qué muestra:** Suma del activo corriente (circulante).
- **Funcionalidad:** Base para calcular ratios de liquidez y ciclo operativo.

---

## Visual: Empleado (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empleados para filtrar datos del informe.
- **Funcionalidad:** Permite segmentar información financiera o de cartera asociada a responsables o gestores.

---

## Visual: Amortizaciones
- **Tipo:** KPI
- **Qué muestra:** Carga por amortizaciones del periodo.
- **Funcionalidad:** Refleja la porción de coste distribuida por activos amortizables que impacta el resultado.

---

## Visual: Proveedores (resumen)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total o conteo de proveedores o saldo agregado asociado a proveedores.
- **Funcionalidad:** Vista rápida del peso de los proveedores en el balance y en la cartera.

---

## Visual: Resultado financiero
- **Tipo:** KPI
- **Qué muestra:** Resultado neto de operaciones financieras (ingresos menos gastos financieros).
- **Funcionalidad:** Permite valorar el efecto de la financiación y mercados financieros sobre el resultado.

---

## Visual: Pendiente respecto al total (porcentaje)
- **Tipo:** KPI / porcentaje
- **Qué muestra:** Porción del pendiente de la cartera respecto al total de la cartera.
- **Funcionalidad:** Indicador de concentración del riesgo en la cartera de proveedores.

---

## Visual: Proveedor vs pendiente (por proveedor)
- **Tipo:** gráfico (barra / columnas)
- **Qué muestra:** Importes pendientes por proveedor, con desgloses por pendiente total, pendiente no vencido y pendiente vencido.
- **Funcionalidad:** Permite comparar proveedores por saldo abierto y priorizar negociación o pagos según antigüedad y volumen.
  
### Cálculo o lógica de la medida
- **Qué expresa:** Distribución del saldo pendiente por proveedor y su estado de vencimiento.
- **Lógica:**
  1. Agrupación por proveedor.
  2. Cálculo de sumas para: importe pendiente total, importe pendiente no vencido y importe pendiente vencido.
  3. Visualización en eje de proveedores para facilitar comparación.

---

## Visual: Cuenta de resultados (selección por id de balance)
- **Tipo:** selector / tabla resumida
- **Qué muestra:** Permite seleccionar o visualizar una cuenta de resultados específica del balance.
- **Funcionalidad:** Facilita navegación entre distintos informes de cuenta de resultados o niveles de detalle.

---

## Visual: Empresa (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas disponibles en el modelo para filtrar el informe.
- **Funcionalidad:** Permite analizar datos por entidad legal o unidad consolidada.

---

## Visual: Cliente (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar el informe.
- **Funcionalidad:** Útil para segmentar análisis financiero por contrapartida comercial.

---

## Visual: Pasivo no corriente
- **Tipo:** KPI
- **Qué muestra:** Total de pasivo no corriente (deudas y obligaciones a largo plazo).
- **Funcionalidad:** Evalúa la carga financiera estructural a largo plazo.

---

## Visual: Gastos financieros
- **Tipo:** KPI
- **Qué muestra:** Total de gastos financieros del periodo.
- **Funcionalidad:** Permite valorar coste de financiación y su impacto en la rentabilidad.

---

## Visual: Importe pendiente total (suma)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma global del importe pendiente en cartera de proveedores.
- **Funcionalidad:** Indicador cuantitativo del saldo vivo a pagar a proveedores.

---

## Visual: Total patrimonio neto y pasivo
- **Tipo:** KPI
- **Qué muestra:** Suma del patrimonio neto más pasivo (total pasivo y PN).
- **Funcionalidad:** Comprobación del equilibrio del balance (activo = pasivo + PN) y evaluación de estructura financiera.

---

## Visual: Gastos de personal
- **Tipo:** KPI
- **Qué muestra:** Total de gastos de personal en el periodo.
- **Funcionalidad:** Control de coste laboral y su impacto en la cuenta de resultados.

---

## Visual: No vencido del total (financiero combinado)
- **Tipo:** KPI / porcentaje
- **Qué muestra:** Proporción del importe pendiente que todavía no ha vencido respecto al total.
- **Funcionalidad:** Complementa la visión de morosidad al mostrar la parte aún dentro de plazo.

---

## Visual: Pasivo corriente
- **Tipo:** KPI
- **Qué muestra:** Total de obligaciones con vencimiento a corto plazo.
- **Funcionalidad:** Mide pasivos inmediatos que deben ser cubiertos con activo corriente o tesorería.

---

## Visual: Impuestos y beneficios
- **Tipo:** KPI
- **Qué muestra:** Importe neto de impuestos o beneficios fiscales del periodo.
- **Funcionalidad:** Refleja la carga fiscal que afecta al resultado neto.

---

## Visual: Ejercicio (año fiscal) — selector
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de ejercicios fiscales disponibles para filtrar (años).
- **Funcionalidad:** Permite comparar periodos y analizar tendencia anual.

---

## Visual: Clientes (resumen)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total o conteo asociado a clientes en el contexto financiero.
- **Funcionalidad:** Vista rápida de impacto comercial sobre la posición financiera.

---

## Visual: Compras
- **Tipo:** KPI
- **Qué muestra:** Total de compras contabilizadas en el periodo.
- **Funcionalidad:** Métrica para analizar volumen de aprovisionamientos y su efecto en coste de ventas y circulante.

---

## Visual: Otros resultados
- **Tipo:** KPI
- **Qué muestra:** Total de resultados no clasificados en las partidas principales (otros ingresos/gastos).
- **Funcionalidad:** Permite aislar impacto de elementos extraordinarios o no recurrentes.

---

## Visual: Patrimonio neto
- **Tipo:** KPI
- **Qué muestra:** Valor del patrimonio neto al cierre del periodo.
- **Funcionalidad:** Indicador de solvencia y valor neto de la empresa.

---

## Visual: Resultado del ejercicio
- **Tipo:** KPI
- **Qué muestra:** Resultado neto final del periodo (beneficio o pérdida).
- **Funcionalidad:** Medida clave de desempeño del ejercicio contable.

---

## Visual: Pendiente no vencido (por proveedor)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total pendiente que aún no ha vencido por proveedores.
- **Funcionalidad:** Indica la parte de la cartera que no requiere acción inmediata pero que formará parte de la gestión futura.

---

### Notas técnicas
- No hay medidas DAX disponibles en el contexto proporcionado. Las visualizaciones que muestran totales o porcentajes utilizan agregaciones de importes (suma de importes totales, importes a cuenta e importes pendientes) y jerarquías de fecha para permitir desglose temporal.
- Los selectores (empresas, ejercicios, centros de coste, empleados, clientes) actúan como filtros globales sobre las visualizaciones de la página para segmentar los KPIs y tablas descritas.