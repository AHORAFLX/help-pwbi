---

## Visual: Resultado antes de impuestos
- **Tipo:** KPI
- **Qué muestra:** Importe del resultado antes de impuestos de la empresa para el contexto temporal y filtros seleccionados.
- **Funcionalidad:** Permite visualizar rápidamente la rentabilidad antes de impuestos y comparar su evolución con otros periodos o segmentos mediante filtros del informe.

---

## Visual: Activo no corriente
- **Tipo:** KPI
- **Qué muestra:** Valor agregado del activo no corriente (inmovilizado) en el balance para el periodo seleccionado.
- **Funcionalidad:** Mide los activos a largo plazo; se usa para análisis patrimonial y comparaciones con pasivos o patrimonio.

---

## Visual: Porcentaje no vencido del total de cartera
- **Tipo:** KPI / medida porcentual
- **Qué muestra:** Porcentaje de la cartera de clientes que está no vencida respecto al total de la cartera.
- **Funcionalidad:** Indica calidad de la cartera y nivel de riesgo por vencimiento; útil para alertas de liquidez y seguimiento de cobros.

---

## Visual: Ingresos de explotación
- **Tipo:** KPI
- **Qué muestra:** Importe de los ingresos procedentes de la actividad principal (ventas netas) para el periodo seleccionado.
- **Funcionalidad:** Mide la generación de ingresos operativos y sirve como referencia para margen operativo y análisis de rentabilidad.

---

## Visual: Impuestos y beneficios
- **Tipo:** KPI
- **Qué muestra:** Importe neto de impuestos y beneficios asociados al ejercicio (gasto/ingreso por impuestos).
- **Funcionalidad:** Ayuda a entender la carga fiscal del ejercicio y su impacto en el resultado neto.

---

## Visual: Otros resultados
- **Tipo:** KPI
- **Qué muestra:** Importe de resultados no recurrentes o extraordinarios que afectan al resultado del ejercicio.
- **Funcionalidad:** Permite separar efectos no operativos para análisis de resultados recurrentes.

---

## Visual: Deudas a largo plazo
- **Tipo:** KPI
- **Qué muestra:** Importe total de deudas y pasivos financieros con vencimiento a largo plazo.
- **Funcionalidad:** Indicador de apalancamiento y estructura de financiación a largo plazo.

---

## Visual: Selector de mes (Nombre del mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de meses para filtrar el resto de visualizaciones por mes.
- **Funcionalidad:** Permite al usuario seleccionar un mes concreto para actualizar todas las visualizaciones dependientes del calendario.

---

## Visual: Variación de provisiones
- **Tipo:** KPI
- **Qué muestra:** Cambio en las provisiones durante el periodo seleccionado (aumento o disminución).
- **Funcionalidad:** Sirve para monitorizar ajustes por riesgos, deterioros o estimaciones contables que afectan al resultado.

---

## Visual: Otros gastos de explotación
- **Tipo:** KPI
- **Qué muestra:** Importe de gastos operativos no incluidos en categorías principales (gastos varios de explotación).
- **Funcionalidad:** Desglosa costes operativos para análisis de eficiencia y control de gastos.

---

## Visual: Clientes (contador)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número de clientes activos o registrados según el filtro aplicado.
- **Funcionalidad:** Métrica de volumen comercial utilizada para segmentación y análisis por cliente.

---

## Visual: Total activo
- **Tipo:** KPI
- **Qué muestra:** Suma total del activo del balance en el periodo y contexto seleccionados.
- **Funcionalidad:** Base para análisis patrimonial y ratios financieros (liquidez, solvencia).

---

## Visual: Ingresos financieros
- **Tipo:** KPI
- **Qué muestra:** Importe de ingresos financieros (por inversiones, intereses percibidos) en el periodo.
- **Funcionalidad:** Complementa el análisis de resultados financieros frente a operativos.

---

## Visual: Selector de trimestre
- **Tipo:** selector (slicer)
- **Qué muestra:** Trimestres disponibles para filtrar las visualizaciones (Q1, Q2, etc.).
- **Funcionalidad:** Facilita el corte temporal por trimestre para análisis estacional o comparativo.

---

## Visual: Detalle de cartera por vencimiento (listado de efectos)
- **Tipo:** tabla / matriz
- **Qué muestra:** Listado detallado de efectos de la cartera con columnas de estado de vencimiento, clasificación de vencido, cliente, fecha de vencimiento, tipo de efecto, estado, id de factura, fecha de factura, número de factura y totales monetarios (importe total, importe a cuenta, importe pendiente).
- **Funcionalidad:** Permite analizar detalle por efecto/invoice, localizar facturas vencidas, rastrear pagos y gestionar cobros por cliente o por efecto.
### Cálculo o lógica de la medida
- **Qué expresa:** Los totales que aparecen son agregados de importe total de factura, importe aplicado como pago y saldo pendiente por efecto.
- **Lógica:**
  1. Se agrupan los registros de efectos por las columnas seleccionadas (cliente, id factura, fechas, etc.).
  2. Se suman los importes de factura para obtener el importe total por efecto.
  3. Se suman los importes aplicados como pagos para calcular lo abonado.
  4. El importe pendiente se obtiene como diferencia entre importe total y aplicado (saldo por cobrar).

---

## Visual: Pendiente vencido (totales)
- **Tipo:** KPI
- **Qué muestra:** Suma total de la deuda pendiente que ya ha vencido.
- **Funcionalidad:** Indicador clave de riesgo de crédito y necesidad de actuación comercial o de cobro.

---

## Visual: Patrimonio neto
- **Tipo:** KPI
- **Qué muestra:** Importe del patrimonio neto o fondos propios de la entidad según el balance.
- **Funcionalidad:** Mide la solvencia y la base de capital de la empresa; se emplea en ratios financieros y seguimiento patrimonial.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados para filtrar datos por responsable o interlocutor interno.
- **Funcionalidad:** Permite segmentar informes por empleado (por ejemplo, comercial responsable de cobros).

---

## Visual: Pasivo no corriente
- **Tipo:** KPI
- **Qué muestra:** Total de pasivos no corrientes (deudas y obligaciones a largo plazo).
- **Funcionalidad:** Complementa el análisis del apalancamiento y estructura de financiación a largo plazo.

---

## Visual: Selector de cliente (listado)
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Relación de clientes disponibles para filtrar datos por cliente.
- **Funcionalidad:** Permite enfocar el informe en uno o varios clientes para análisis de cartera y facturación.

---

## Visual: Resultado financiero
- **Tipo:** KPI
- **Qué muestra:** Resultado neto financiero (diferencia entre ingresos y gastos financieros) en el periodo.
- **Funcionalidad:** Mide el rendimiento financiero no operativo y su impacto sobre el resultado neto.

---

## Visual: Subcuenta (detalle contable)
- **Tipo:** selector / lista
- **Qué muestra:** Listado de subcuentas contables para filtrar información financiera por cuenta contable.
- **Funcionalidad:** Utilizado para profundizar en partidas contables concretas del balance o cuenta de resultados.

---

## Visual: Selector de identificador de balance
- **Tipo:** selector (slicer)
- **Qué muestra:** Identificadores de balance disponibles para seleccionar distintas estructuras de balance o versiones.
- **Funcionalidad:** Permite comparar distintas presentaciones o cortes del balance.

---

## Visual: Total pendiente de cartera
- **Tipo:** KPI
- **Qué muestra:** Suma global del importe pendiente de cobro en cartera.
- **Funcionalidad:** Medida de exposición crediticia total y base para cálculos de liquidez y provisiones.
### Cálculo o lógica de la medida
- **Qué expresa:** Total de saldos pendientes por cobrar.
- **Lógica:**
  1. Se agregan todos los saldos pendientes por efecto/cliente.
  2. Se presenta como valor único en función de los filtros aplicados.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empresas o sociedades del grupo para filtrar el informe por entidad.
- **Funcionalidad:** Permite ver datos consolidados o por entidad según el alcance deseado.

---

## Visual: Pendiente respecto al total (porcentaje)
- **Tipo:** KPI / porcentaje
- **Qué muestra:** Ratio del importe pendiente respecto al total (por ejemplo, pendiente/importe total facturado).
- **Funcionalidad:** Valora el nivel de impagados relativo al volumen total de negocio o facturación.

---

## Visual: Gastos financieros
- **Tipo:** KPI
- **Qué muestra:** Importe de gastos financieros (intereses soportados, comisiones) en el periodo.
- **Funcionalidad:** Permite analizar coste financiero y su efecto en resultados.

---

## Visual: Resultado del ejercicio
- **Tipo:** KPI
- **Qué muestra:** Resultado neto del ejercicio después de impuestos y partidas extraordinarias.
- **Funcionalidad:** Indicador final de rentabilidad que resume el desempeño financiero del periodo.

---

## Visual: Selector de ejercicio
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de ejercicios contables (años fiscales) disponibles.
- **Funcionalidad:** Permite cambiar el contexto temporal del informe a ejercicios completos para comparativas anuales.

---

## Visual: Activo corriente
- **Tipo:** KPI
- **Qué muestra:** Total del activo corriente (efectivo, existencias, cuentas a cobrar) para el periodo seleccionado.
- **Funcionalidad:** Base para ratios de liquidez y gestión del capital circulante.

---

## Visual: Ventas
- **Tipo:** KPI
- **Qué muestra:** Importe total de ventas o facturación en el periodo y contexto seleccionado.
- **Funcionalidad:** Métrica clave de ingresos utilizada para análisis de crecimiento y comparativas.

---

## Visual: Total patrimonio neto y pasivo
- **Tipo:** KPI
- **Qué muestra:** Suma de patrimonio neto más pasivos; debería coincidir con el total del activo.
- **Funcionalidad:** Verificación del equilibrio patrimonial y control del balance.

---

## Visual: Pasivo corriente
- **Tipo:** KPI
- **Qué muestra:** Total de pasivos a corto plazo (proveedores, deudas a corto plazo).
- **Funcionalidad:** Evaluación de obligaciones a corto plazo y planificación de tesorería.

---

## Visual: Resultado de operaciones continuadas
- **Tipo:** KPI
- **Qué muestra:** Resultado derivado de las operaciones habituales y continuadas de la empresa, excluyendo operaciones interrumpidas.
- **Funcionalidad:** Permite analizar la rentabilidad recurrente del negocio.

---

## Visual: Disponible (tesorería inmediata)
- **Tipo:** KPI
- **Qué muestra:** Disponible en liquidez inmediata (efectivo y equivalentes).
- **Funcionalidad:** Indicador de caja disponible para afrontar pagos inmediatos y planes de tesorería.

---

## Visual: Pendiente vencido del total (porcentaje)
- **Tipo:** KPI / porcentaje
- **Qué muestra:** Porcentaje de la cartera vencida sobre el total de la cartera.
- **Funcionalidad:** Mide la severidad del vencimiento como proporción del riesgo total.

---

## Visual: Tesorería
- **Tipo:** KPI
- **Qué muestra:** Importe total de tesorería (efectivo y saldos bancarios) para el periodo y filtros actuales.
- **Funcionalidad:** Base para gestión de liquidez y decisiones de corto plazo.

---

## Visual: Resultado de explotación
- **Tipo:** KPI
- **Qué muestra:** Resultado operativo (explotación) antes de resultados financieros e impuestos.
- **Funcionalidad:** Indicador de eficiencia operativa y rentabilidad del negocio principal.

---

## Visual: Deudas a corto plazo
- **Tipo:** KPI
- **Qué muestra:** Importe de deudas y obligaciones con vencimiento en el corto plazo.
- **Funcionalidad:** Sirve para gestión de pasivos y planificación de vencimientos.

---

## Visual: Amortizaciones
- **Tipo:** KPI
- **Qué muestra:** Importe de amortizaciones aplicadas en el periodo.
- **Funcionalidad:** Refleja la carga por desgaste de activos y su impacto en resultados y balance.

---

## Visual: Compras
- **Tipo:** KPI
- **Qué muestra:** Importe de compras realizadas (consumo de mercancías o aprovisionamientos) en el periodo.
- **Funcionalidad:** Ayuda a analizar costes de compra y rotación de existencias.

---

## Visual: Existencias
- **Tipo:** KPI
- **Qué muestra:** Valor de las existencias o inventario en el periodo seleccionado.
- **Funcionalidad:** Indicador de stock y necesidad de financiación del capital circulante.

---

## Visual: Selector de cuenta de resultados (IdBalance)
- **Tipo:** selector (slicer)
- **Qué muestra:** Identificadores de estructuras de cuenta de resultados para filtrar la vista de P&L.
- **Funcionalidad:** Permite alternar entre distintas configuraciones de cuenta de resultados o niveles de detalle.

---

## Visual: Clientes con pendientes desglosados
- **Tipo:** tabla / gráfico (por cliente)
- **Qué muestra:** Relación de clientes con sus importes pendientes totales, pendientes no vencidos y pendientes vencidos.
- **Funcionalidad:** Facilita la priorización de cobros por cliente y la evaluación del riesgo crediticio.
### Cálculo o lógica de la medida
- **Qué expresa:** Los importes muestran saldo total pendiente y su composición por vencimiento.
- **Lógica:**
  1. Se suma el importe pendiente por cliente.
  2. Se separa la suma en importes no vencidos y vencidos según fecha de vencimiento.
  3. Se presentan las tres métricas en columnas para comparación.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles para filtrar todas las visualizaciones por año fiscal.
- **Funcionalidad:** Permite análisis anual y comparación entre ejercicios.

---

## Visual: Gastos de personal
- **Tipo:** KPI
- **Qué muestra:** Importe total de gastos de personal en el periodo seleccionado.
- **Funcionalidad:** Indicador de coste laboral para análisis de estructura de costes y margen operativo.

---

## Visual: Proveedores (contador)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Número de proveedores activos o registrados según filtros aplicados.
- **Funcionalidad:** Métrica de volumen de proveedores para gestión de cuentas a pagar.

---

## Visual: Pendiente no vencido (totales)
- **Tipo:** KPI
- **Qué muestra:** Suma total de la deuda pendiente que aún no ha vencido.
- **Funcionalidad:** Permite ver la parte de la cartera que todavía está dentro del plazo y planificar cobros futuros.

---

## Visual: Selector de centro de coste
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de centros de coste para filtrar información por unidad organizativa o departamento.
- **Funcionalidad:** Facilita análisis por responsabilidad presupuestaria o por línea de negocio.

---

## Visual: Incobrable
- **Tipo:** KPI
- **Qué muestra:** Importe considerado incobrable (provisión por insolvencias o bajas contables).
- **Funcionalidad:** Indicador de pérdidas esperadas por impagos y base para provisiones.

---

## Visual: Cliente (único) — lista simple
- **Tipo:** selector (slicer)
- **Qué muestra:** Otra instancia del selector de clientes para filtros cruzados en la página.
- **Funcionalidad:** Permite filtrar desde diferentes zonas de la página según el flujo de trabajo del usuario.

---

## Visual: Pendiente (suma global)
- **Tipo:** KPI
- **Qué muestra:** Otra representación de la suma de importes pendientes (complementaria a otros KPIs de pendiente).
- **Funcionalidad:** Refuerza la visibilidad del saldo pendiente global en distintas áreas del informe.

---

## Visual: Selector de empresa (segunda instancia)
- **Tipo:** selector (slicer)
- **Qué muestra:** Segunda lista de empresas para facilitar selección desde distintos paneles.
- **Funcionalidad:** Mejora la usabilidad permitiendo aplicar filtro de empresa desde varias secciones.

---

## Visual: Pendiente respecto al total (otra vista)
- **Tipo:** KPI / porcentaje
- **Qué muestra:** Valor porcentual alternativo del pendiente sobre el total (presentación complementaria).
- **Funcionalidad:** Proporciona una comparación rápida desde otro contexto visual del informe.

---

## Visual: Incobrable (porcentaje o importe alternativo)
- **Tipo:** KPI
- **Qué muestra:** Segunda representación del importe incobrable (puede ser porcentaje respecto a cartera).
- **Funcionalidad:** Ofrece otra perspectiva del riesgo de crédito desde distintos paneles.

---