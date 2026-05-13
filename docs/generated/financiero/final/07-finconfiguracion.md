Documento que describe las visualizaciones de la página FIN.CONFIGURACIÓN. Cada visual corresponde a un indicador o selector usado para configurar y filtrar la información financiera del resto del informe. Las descripciones explican qué muestran las visualizaciones y cómo se utilizan en el análisis.

---

## Visual: Resultado antes de impuestos
- **Tipo:** KPI (valor único)
- **Qué muestra:** Importe total del resultado antes de impuestos para el periodo y contexto seleccionados.
- **Funcionalidad:** Permite evaluar la rentabilidad previa a impuestos del periodo seleccionado y sirve como referencia para análisis de variaciones y control presupuestario.

### Cálculo o lógica de la medida
- **Qué expresa:** Valor acumulado del resultado antes de impuestos para el filtro temporal y entidades aplicadas.
- **Lógica:** 
  1. Agregar los saldos de las cuentas asociadas al concepto “resultado antes de impuestos”.
  2. Aplicar filtros de ejercicio/periodo y entidad/centro de coste según la selección.
  3. Presentar el importe neto, respetando el signo contable.

---

## Visual: Resultado explotación
- **Tipo:** KPI (valor único)
- **Qué muestra:** Resultado operativo (antes de resultados financieros e impuestos) del periodo seleccionado.
- **Funcionalidad:** Evalúa la capacidad de la actividad principal del negocio para generar beneficio, útil para comparaciones operativas y márgenes.

### Cálculo o lógica de la medida
- **Qué expresa:** Resultado operativo agregado para el contexto seleccionado.
- **Lógica:** 
  1. Sumar ingresos de explotación y restar gastos de explotación relevantes.
  2. Filtrar por ejercicio/período y otras dimensiones de informe.
  3. Mostrar importe agregado.

---

## Visual: Resultado financiero
- **Tipo:** KPI (valor único)
- **Qué muestra:** Resultado neto derivado de los ingresos y gastos financieros del periodo.
- **Funcionalidad:** Permite aislar el impacto financiero (intereses, ingresos financieros) sobre el resultado global.

### Cálculo o lógica de la medida
- **Qué expresa:** Diferencia entre ingresos financieros y gastos financieros.
- **Lógica:** 
  1. Sumar ingresos financieros del periodo.
  2. Sumar gastos financieros del periodo.
  3. Restar ambos importes y aplicar filtros de periodo/entidad.

---

## Visual: Gastos financieros
- **Tipo:** KPI (valor único)
- **Qué muestra:** Importe total de costes financieros (intereses, comisiones) en el periodo.
- **Funcionalidad:** Control del coste de la financiación y análisis de su evolución.

---

## Visual: Ingresos financieros
- **Tipo:** KPI (valor único)
- **Qué muestra:** Importe total de ingresos financieros en el periodo (rendimientos de inversiones, etc.).
- **Funcionalidad:** Identificar contribución de rendimientos financieros al resultado global.

---

## Visual: Ventas
- **Tipo:** KPI (valor único)
- **Qué muestra:** Facturación total registrada en el periodo seleccionado.
- **Funcionalidad:** Indicador principal de actividad comercial y base para cálculo de márgenes.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe bruto de ventas para el filtro temporal y comercial seleccionado.
- **Lógica:** 
  1. Agregar todas las operaciones clasificadas como ventas en el periodo.
  2. Aplicar filtros por ejercicio, entidad o segmento.
  3. Presentar importe agregado.

---

## Visual: Compras
- **Tipo:** KPI (valor único)
- **Qué muestra:** Total de compras o aprovisionamientos registradas en el periodo.
- **Funcionalidad:** Evaluar consumo de bienes/servicios y su impacto en costes y almacén.

---

## Visual: Gastos de personal
- **Tipo:** KPI (valor único)
- **Qué muestra:** Importe total de costes de personal (salarios, cargas sociales) en el periodo.
- **Funcionalidad:** Control de costes laborales y su peso sobre la estructura de costes.

---

## Visual: Otros gastos de explotación
- **Tipo:** KPI (valor único)
- **Qué muestra:** Suma de gastos operativos no clasificados en otras partidas (mantenimiento, servicios, etc.).
- **Funcionalidad:** Permite aislar gastos no recurrentes o auxiliares para análisis de eficiencia operativa.

---

## Visual: Amortizaciones
- **Tipo:** KPI (valor único)
- **Qué muestra:** Importe de amortizaciones contabilizadas en el periodo.
- **Funcionalidad:** Evaluación del coste de uso y desgaste de activos a efectos de resultado contable.

---

## Visual: Impuestos / beneficios
- **Tipo:** KPI (valor único)
- **Qué muestra:** Importe estimado o contabilizado de impuestos sobre beneficios del periodo seleccionado.
- **Funcionalidad:** Determinar la carga fiscal aplicada al resultado contable y su efecto en el resultado neto.

---

## Visual: Resultado del ejercicio
- **Tipo:** KPI (valor único)
- **Qué muestra:** Resultado final del periodo después de impuestos (beneficio o pérdida).
- **Funcionalidad:** Indicador de rentabilidad neta para el periodo; base para distribución de resultados y análisis patrimonial.

---

## Visual: Resultado operaciones continuadas
- **Tipo:** KPI (valor único)
- **Qué muestra:** Resultado de la actividad recurrente (sin extraordinarios ni discontinuadas) del periodo.
- **Funcionalidad:** Medir la sostenibilidad operativa del negocio excluyendo efectos no recurrentes.

---

## Visual: Otros resultados
- **Tipo:** KPI (valor único)
- **Qué muestra:** Resultado de partidas no recurrentes o extraordinarias que afectan al resultado.
- **Funcionalidad:** Identificar y aislar impacto de elementos atípicos en el resultado del periodo.

---

## Visual: Patrimonio neto
- **Tipo:** KPI (valor único)
- **Qué muestra:** Valor total del patrimonio neto a la fecha o periodo seleccionado.
- **Funcionalidad:** Medir la solvencia contable y base para ratios financieros (autonomía financiera, solvencia).

### Cálculo o lógica de la medida
- **Qué expresa:** Suma de los componentes del patrimonio neto (capital, reservas, resultados).
- **Lógica:** 
  1. Agregar saldos de cuentas clasificadas como patrimonio neto.
  2. Aplicar filtros de fecha/ejercicio.
  3. Presentar total neto.

---

## Visual: Total Activo
- **Tipo:** KPI (valor único)
- **Qué muestra:** Suma del activo (corriente y no corriente) del balance para la fecha seleccionada.
- **Funcionalidad:** Indicador de tamaño del balance y base para cálculo de ratios patrimoniales.

### Cálculo o lógica de la medida
- **Qué expresa:** Total del activo del balance.
- **Lógica:** 
  1. Sumar activos corrientes y no corrientes.
  2. Filtrar por balance/ejercicio.
  3. Mostrar importe agregado.

---

## Visual: Total PN y Pasivo
- **Tipo:** KPI (valor único)
- **Qué muestra:** Suma del pasivo y patrimonio neto; debe coincidir con Total Activo.
- **Funcionalidad:** Comprobación de equilibrio del balance y análisis de estructura financiera.

---

## Visual: Activo corriente
- **Tipo:** KPI (valor único)
- **Qué muestra:** Total de activos de naturaleza corriente (efectivo, clientes, existencias).
- **Funcionalidad:** Evaluación de liquidez a corto plazo y gestión de circulante.

---

## Visual: Activo no corriente
- **Tipo:** KPI (valor único)
- **Qué muestra:** Total de activos a largo plazo (inmovilizado material, intangible, inversiones a largo plazo).
- **Funcionalidad:** Análisis de la estructura de inversión y capacidad productiva.

---

## Visual: Pasivo corriente
- **Tipo:** KPI (valor único)
- **Qué muestra:** Total de obligaciones a corto plazo (proveedores, deudas a corto).
- **Funcionalidad:** Evaluación de vencimientos a corto plazo y necesidades de financiación.

---

## Visual: Pasivo no corriente
- **Tipo:** KPI (valor único)
- **Qué muestra:** Total de obligaciones a largo plazo (deudas a largo plazo, provisiones).
- **Funcionalidad:** Determinar apalancamiento y estructura de financiación a largo plazo.

---

## Visual: Deudas C/P (Deudas corto plazo)
- **Tipo:** KPI (valor único)
- **Qué muestra:** Total de deudas y compromisos financieros con vencimiento a corto plazo.
- **Funcionalidad:** Control de liquidez y planificación de pago de pasivos inmediatos.

---

## Visual: Deudas largo plazo
- **Tipo:** KPI (valor único)
- **Qué muestra:** Total de deudas con vencimiento a largo plazo.
- **Funcionalidad:** Análisis de la estructura financiera y costes financieros futuros.

---

## Visual: Tesorería / Disponible
- **Tipo:** KPI (valor único)
- **Qué muestra:** Disponible en caja y bancos (liquidez inmediata).
- **Funcionalidad:** Medir capacidad de pago inmediato y cobertura de necesidades de corto plazo.

---

## Visual: Existencias
- **Tipo:** KPI (valor único)
- **Qué muestra:** Valor total de inventarios/mercaderías en el periodo.
- **Funcionalidad:** Gestión de stock, rotación de inventario y control de inversión en existencias.

---

## Visual: Clientes
- **Tipo:** KPI (valor único)
- **Qué muestra:** Saldo total a cobrar de clientes (cuentas comerciales).
- **Funcionalidad:** Evaluación del riesgo comercial y control de plazos de cobro.

---

## Visual: Proveedores
- **Tipo:** KPI (valor único)
- **Qué muestra:** Saldo total a pagar a proveedores.
- **Funcionalidad:** Gestión de pagos, negociación de condiciones comerciales y control de tesorería.

---

## Visual: Compras (repetido por contexto)
- **Tipo:** KPI (valor único)
- **Qué muestra:** Total de compras del periodo (refuerzo de la métrica para comparativa).
- **Funcionalidad:** Punto de referencia para márgenes y costes de producción.

---

## Visual: Variación Provisiones
- **Tipo:** KPI (valor único)
- **Qué muestra:** Variación neta en provisiones durante el periodo.
- **Funcionalidad:** Detectar incremento o liberación de provisiones y su impacto en resultados.

---

## Visual: Disponible
- **Tipo:** KPI (valor único)
- **Qué muestra:** Repetición de liquidez disponible para confirmar valores en distintos bloques.
- **Funcionalidad:** Verificar consistencia de la tesorería entre visualizaciones.

---

## Visual: Cuenta de resultados (selector de IdBalance)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Selector para filtrar la vista por diferentes configuraciones de cuenta de resultados o porId de balance.
- **Funcionalidad:** Permite alternar la información a mostrar en las visualizaciones de resultados (por ejemplo distintos layouts o agrupaciones contables).

---

## Visual: Balance de situación (selector de IdBalance)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Selector para elegir la variante del balance de situación a visualizar (diferentes estructuras o niveles de desglose).
- **Funcionalidad:** Cambiar el desglose y agrupación de partidas del balance que afectan a los KPIs de activos y pasivos.

---

## Visual: Ejercicio
- **Tipo:** Selector (slicer)
- **Qué muestra:** Selector de ejercicio o periodo fiscal.
- **Funcionalidad:** Filtrar todas las visualizaciones de la página y del informe por ejercicio seleccionado, base para comparativas año a año.

### Cálculo o lógica de la medida
- **Qué expresa:** Determina el periodo fiscal activo para el resto de medidas.
- **Lógica:** 
  1. Aplicar el valor seleccionado como filtro temporal sobre todas las métricas.
  2. Actualizar KPI y tablas dependientes del contexto de ejercicio.

---

## Visual: IdBalance (uso técnico)
- **Tipo:** Selector / control técnico
- **Qué muestra:** Permite seleccionar el identificador de configuración de balance que determina qué cuentas y agrupaciones se consideran en las métricas.
- **Funcionalidad:** Controla la lógica de agregación de activos, pasivos y resultados según la configuración contable aplicada.

### Cálculo o lógica de la medida
- **Qué expresa:** Selección de la estructura de agregación contable.
- **Lógica:** 
  1. Mapear IdBalance seleccionado a conjuntos de cuentas/agrupaciones.
  2. Aplicar ese mapeo al cálculo de KPIs de balance y cuenta de resultados.

---

Todas las visualizaciones actúan como indicadores y controles para configurar el contexto financiero del resto del informe: los KPI muestran los importes agregados por partida y los selectores (Ejercicio, IdBalance) definen el contexto temporal y de agrupación contable que afectan a dichos KPI.