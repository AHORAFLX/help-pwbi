## Página: FIN.CTA RESULTADOS

A continuación se documenta cada visual de la página *FIN.CTA RESULTADOS*, indicando su propósito, la información que muestra y cómo se utiliza en el análisis financiero.

---

## Visual: Total patrimonio neto y pasivo
- **Tipo:** KPI / tarjeta resumen  
- **Qué muestra:** Importe agregado del *patrimonio neto* más el *pasivo* para el contexto temporal y de entidad seleccionado.  
- **Funcionalidad:** Permite verificar la igualdad del pasivo y patrimonio neto con el total activo y validar la estructura financiera en el periodo seleccionado.

---

## Visual: Patrimonio neto
- **Tipo:** KPI / tarjeta resumen  
- **Qué muestra:** Valor total del *patrimonio neto* en el periodo filtrado.  
- **Funcionalidad:** Seguimiento directo del patrimonio disponible para los accionistas; sirve como indicador de solvencia y evolución patrimonial.

---

## Visual: Amortizaciones
- **Tipo:** KPI / tarjeta o gráfico de barras (por periodo)  
- **Qué muestra:** Importe de las *amortizaciones* registradas en el periodo seleccionado.  
- **Funcionalidad:** Evaluación del gasto de amortización y su impacto en resultados operativos y base imponible.

---

## Visual: Selector año y mes (calendario)
- **Tipo:** selector (slicer) / eje temporal  
- **Qué muestra:** Permite seleccionar *año* y *mes* para filtrar todas las visualizaciones de la página. Incluye series de *Cash Flow* y sus acumulados.  
- **Funcionalidad:** Controla el contexto temporal de análisis; al modificar año/mes se recalculan las métricas de flujo de caja y acumulados.

---

## Visual: Resultado financiero
- **Tipo:** KPI / tarjeta  
- **Qué muestra:** Resultado neto procedente de *operaciones financieras* (ingresos menos gastos financieros) en el periodo seleccionado.  
- **Funcionalidad:** Valora el impacto de la gestión financiera y del coste de financiación en el resultado final.

---

## Visual: Impuestos y beneficios
- **Tipo:** KPI / tarjeta  
- **Qué muestra:** Importe neto de *impuestos* (gasto/beneficio fiscal) para el periodo.  
- **Funcionalidad:** Permite analizar la carga fiscal del periodo y su efecto sobre el resultado del ejercicio.

---

## Visual: Subcuentas financieras (desglose)
- **Tipo:** tabla / lista  
- **Qué muestra:** Desglose por *subcuenta* de la contabilidad financiera para el periodo filtrado.  
- **Funcionalidad:** Navegar detalladamente por cuentas contables, identificar partidas individuales y facilitar conciliaciones.

---

## Visual: Selector de años
- **Tipo:** selector (slicer)  
- **Qué muestra:** Selección de *año* para limitar el análisis a ejercicios concretos.  
- **Funcionalidad:** Filtrado rápido por ejercicio contable que afecta a todas las métricas temporales.

---

## Visual: Otros resultados
- **Tipo:** KPI / tarjeta  
- **Qué muestra:** Importe de *otros resultados* no incluidos en las categorías principales del resultado del ejercicio.  
- **Funcionalidad:** Identificar componentes no recurrentes o accesorios que afectan al resultado.

---

## Visual: Variación de provisiones
- **Tipo:** KPI / tarjeta o gráfico de barras (periodo)  
- **Qué muestra:** Incremento o disminución de las *provisiones* respecto al periodo anterior o inicio de ejercicio.  
- **Funcionalidad:** Monitorizar la dotación y reversión de provisiones, relevante para evaluación de riesgos y previsiones.

### Cálculo o lógica de la medida
- **Qué expresa:** Variación absoluta (o porcentual) de provisiones dentro del contexto temporal seleccionado.  
- **Lógica:**  
  1. Suma de provisiones en periodo actual.  
  2. Resta de la suma de provisiones en periodo de comparación (periodo anterior o ejercicio previo).  
  3. Presentación como valor o porcentaje según configuración.

---

## Visual: Identificador de cuenta de resultados (IdBalance)
- **Tipo:** selector / filtro jerárquico  
- **Qué muestra:** Permite seleccionar el *epígrafe* o la línea del *estado de resultados* a analizar.  
- **Funcionalidad:** Filtrar la página por partidas específicas del estado de resultados para análisis por componente.

---

## Visual: Variación por epígrafe y mes (jerarquía de fechas)
- **Tipo:** matriz / gráfico combinado (jerarquía)  
- **Qué muestra:** Variación de epígrafes de balance/resultado por *año*, *mes* y *fecha*, con detalle por epígrafe y subcuenta.  
- **Funcionalidad:** Análisis detallado de la evolución temporal de cada epígrafe, detección de tendencias mensuales y variaciones interanuales.

---

## Visual: Total activo
- **Tipo:** KPI / tarjeta resumen  
- **Qué muestra:** Importe total del *activo* en el periodo filtrado.  
- **Funcionalidad:** Valida la suma del activo frente al pasivo y patrimonio; indicador clave de tamaño de balance.

---

## Visual: Evolución mensual del resultado acumulado
- **Tipo:** gráfico de líneas/columnas  
- **Qué muestra:** Evolución mensual del *resultado acumulado del ejercicio* (serie por mes y año).  
- **Funcionalidad:** Visualizar tendencia acumulada del resultado durante el ejercicio para evaluar ritmo de generación de resultados.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado del resultado del ejercicio a lo largo del año hasta cada mes.  
- **Lógica:**  
  1. Orden temporal por fecha.  
  2. Suma acumulada de resultados desde inicio de ejercicio hasta la fecha seleccionada.  
  3. Reinicio del acumulado al cambiar de ejercicio.

---

## Visual: Variación EBITDA
- **Tipo:** KPI / tarjeta o gráfico de variación  
- **Qué muestra:** Diferencia del *EBITDA* respecto al periodo de comparación (valor absoluto o porcentaje).  
- **Funcionalidad:** Medir la evolución de la rentabilidad operativa antes de amortizaciones, impuestos y gastos financieros.

### Cálculo o lógica de la medida
- **Qué expresa:** Cambio periodal en EBITDA.  
- **Lógica:** EBITDA periodo actual menos EBITDA periodo anterior; opcionalmente mostrado en % sobre periodo anterior.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de *meses* para filtrar la página por periodo dentro del año seleccionado.  
- **Funcionalidad:** Permite comparar meses concretos y ajustar series temporales.

---

## Visual: Activo corriente
- **Tipo:** KPI / tarjeta resumen  
- **Qué muestra:** Total del *activo corriente* disponible en el periodo.  
- **Funcionalidad:** Evaluación de liquidez a corto plazo y análisis de necesidades circulantes.

---

## Visual: Otros gastos de explotación
- **Tipo:** KPI / tarjeta o desglose por partida  
- **Qué muestra:** Total de *otros gastos de explotación* en el periodo seleccionado.  
- **Funcionalidad:** Identificar gastos operativos no clasificados en categorías principales; útil para control de costes.

---

## Visual: Cash Flow (flujo de caja)
- **Tipo:** gráfico de barras o líneas (flujo)  
- **Qué muestra:** Flujo de caja neto por periodo (entradas menos salidas).  
- **Funcionalidad:** Medir generación de liquidez periódica y comparar con resultados contables.

### Cálculo o lógica de la medida
- **Qué expresa:** Flujo neto efectivo generado por la actividad en cada periodo.  
- **Lógica:** Suma de cobros menos pagos (operativos, inversión y financiación) según configuración contable; puede desglosarse por origen.

---

## Visual: Compras
- **Tipo:** KPI / tarjeta o gráfico por periodo  
- **Qué muestra:** Importes registrados en *compras* durante el periodo.  
- **Funcionalidad:** Control de compras, análisis de coste de ventas y comparación con ventas para calcular márgenes.

---

## Visual: Ventas
- **Tipo:** KPI / tarjeta o gráfico por periodo  
- **Qué muestra:** Importe total de *ventas* registradas en el periodo seleccionado.  
- **Funcionalidad:** Indicador principal de ingresos; base para hallar márgenes y rentabilidad.

---

## Visual: Selector de clientes
- **Tipo:** selector (slicer) / lista de clientes  
- **Qué muestra:** Permite seleccionar uno o varios *clientes* para filtrar las métricas de ventas y cobros.  
- **Funcionalidad:** Análisis por cliente, identificación de concentraciones de ventas o deuda.

---

## Visual: Activo no corriente
- **Tipo:** KPI / tarjeta resumen  
- **Qué muestra:** Total del *activo no corriente* (inmovilizado) en el periodo.  
- **Funcionalidad:** Valorar inversión a largo plazo y estructura de activos fijos.

---

## Visual: Tesorería
- **Tipo:** KPI / tarjeta de liquidez  
- **Qué muestra:** Saldo de *tesorería* disponible (efectivo y equivalentes) en el periodo seleccionado.  
- **Funcionalidad:** Medir solvencia inmediata y soportar análisis de cash management.

---

## Visual: Margen neto
- **Tipo:** KPI / tarjeta o gráfico de margen  
- **Qué muestra:** *Margen neto* calculado como porcentaje del resultado neto sobre ventas.  
- **Funcionalidad:** Evaluar rentabilidad final tras todos los gastos e impuestos.

---

## Visual: Resultado del ejercicio
- **Tipo:** KPI / tarjeta  
- **Qué muestra:** Resultado neto final del *ejercicio* tras impuestos y componentes extraordinarios.  
- **Funcionalidad:** Indicador clave de beneficios o pérdidas del periodo.

---

## Visual: Existencias
- **Tipo:** KPI / tarjeta o gráfico de inventario  
- **Qué muestra:** Valor total de *existencias* (stock) en el periodo.  
- **Funcionalidad:** Gestión de inventarios, análisis de rotación y atascos de stock.

---

## Visual: Evolución de ventas acumuladas por mes y año
- **Tipo:** gráfico de líneas con acumulado  
- **Qué muestra:** Ventas acumuladas por mes dentro del año seleccionado.  
- **Funcionalidad:** Visualizar ritmo de generación de ventas durante el ejercicio y comparar años.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado de ventas desde inicio de ejercicio hasta el mes en curso.  
- **Lógica:** Suma acumulada ordenada por fecha; reinicio al cambiar de ejercicio.

---

## Visual: Selector de empleados
- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de *empleados* para filtrar costes de personal y asignaciones.  
- **Funcionalidad:** Analizar gastos de personal por trabajador o equivalentes.

---

## Visual: Deudas a corto plazo
- **Tipo:** KPI / tarjeta resumen  
- **Qué muestra:** Total de *deudas a corto plazo* (C/P) registradas en el periodo.  
- **Funcionalidad:** Evaluación del endeudamiento inmediato y presión sobre liquidez.

---

## Visual: Compras NPG
- **Tipo:** KPI / tarjeta o lista  
- **Qué muestra:** Importe de *compras* según la métrica alternativa NPG (desagregación específica).  
- **Funcionalidad:** Control de compras bajo la perspectiva NPG para conciliaciones o informes alternativos.

---

## Visual: Proveedores
- **Tipo:** tabla / lista o selector  
- **Qué muestra:** Desglose por *proveedor* de importes pendientes o compras realizadas.  
- **Funcionalidad:** Gestión de cuentas a pagar y análisis de concentración de proveedores.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)  
- **Qué muestra:** Permite elegir la *empresa* (entidad) cuyo balance y resultados se analizan.  
- **Funcionalidad:** Cambiar contexto de datos entre empresas del grupo o entidades consolidadas.

---

## Visual: Resultado de explotación
- **Tipo:** KPI / tarjeta  
- **Qué muestra:** Resultado operativo (*resultado de explotación*) antes de resultados financieros e impuestos.  
- **Funcionalidad:** Medir rentabilidad operativa y comparar eficiencia del negocio principal.

---

## Visual: Pasivo no corriente
- **Tipo:** KPI / tarjeta resumen  
- **Qué muestra:** Importes de *pasivo no corriente* (deudas y obligaciones a largo plazo).  
- **Funcionalidad:** Evaluación del endeudamiento estructural y horizonte financiero.

---

## Visual: Gastos financieros
- **Tipo:** KPI / tarjeta  
- **Qué muestra:** Total de *gastos financieros* registrados en el periodo (intereses, comisiones).  
- **Funcionalidad:** Analizar coste de la financiación y su impacto sobre resultados antes de impuestos.

---

## Visual: Disponible (liquidez inmediata)
- **Tipo:** KPI / tarjeta  
- **Qué muestra:** Suma de *disponibilidades* (efectivo y equivalentes) disponibles.  
- **Funcionalidad:** Medición rápida de fondos líquidos disponibles.

---

## Visual: Evolución de márgenes (margen neto acumulado)
- **Tipo:** gráfico combinado (líneas/columnas)  
- **Qué muestra:** Evolución mensual del *margen neto* y su valor acumulado por año y mes.  
- **Funcionalidad:** Analizar tendencia de rentabilidad neta y detectar variaciones estacionales.

### Cálculo o lógica de la medida
- **Qué expresa:** Margen neto por periodo y su acumulado anual.  
- **Lógica:**  
  1. Cálculo del margen neto = Resultado neto / Ventas.  
  2. Acumulado: suma progresiva del resultado neto y recálculo del ratio sobre ventas acumuladas.

---

## Visual: Ingresos de explotación
- **Tipo:** KPI / tarjeta  
- **Qué muestra:** Total de *ingresos vinculados a la explotación* del negocio en el periodo.  
- **Funcionalidad:** Evaluar la capacidad del negocio para generar ingresos en su actividad principal.

---

## Visual: Selector de ejercicio
- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de *ejercicios contables* disponibles para análisis.  
- **Funcionalidad:** Cambio completo del contexto temporal a nivel de ejercicio fiscal.

---

## Visual: Evolución de margen bruto y su acumulado
- **Tipo:** gráfico de líneas/columnas  
- **Qué muestra:** Margen bruto mensual y acumulado por año.  
- **Funcionalidad:** Evaluar rentabilidad bruta y su tendencia a lo largo del ejercicio.

### Cálculo o lógica de la medida
- **Qué expresa:** Margen bruto y acumulado del ejercicio.  
- **Lógica:** Margen bruto = (Ventas − Coste de ventas) / Ventas; acumulado calculado sumando periodos dentro del ejercicio.

---

## Visual: Selector de centros de coste
- **Tipo:** selector (slicer) / lista  
- **Qué muestra:** Lista de *centros de coste* para filtrar gastos e ingresos por responsabilidad.  
- **Funcionalidad:** Analizar rentabilidad y costes por centro funcional o departamental.

---

## Visual: Identificador de balance (IdBalance)
- **Tipo:** selector / filtro jerárquico  
- **Qué muestra:** Permite seleccionar líneas del *balance de situación* para analizar partidas concretas.  
- **Funcionalidad:** Focalizar el análisis en epígrafes de balance específicos.

---

## Visual: Evolución acumulada del cashflow
- **Tipo:** gráfico de líneas con acumulado  
- **Qué muestra:** Flujo de caja acumulado por meses dentro del ejercicio.  
- **Funcionalidad:** Analizar la trayectoria de la liquidez acumulada a lo largo del año.

### Cálculo o lógica de la medida
- **Qué expresa:** Acumulado del cash flow desde inicio de año hasta la fecha seleccionada.  
- **Lógica:** Suma progresiva de flujos por fecha; reinicio por ejercicio.

---

## Visual: Resultado antes de impuestos
- **Tipo:** KPI / tarjeta  
- **Qué muestra:** Importe del *resultado antes de impuestos* (EBT) del periodo.  
- **Funcionalidad:** Analizar el resultado operativo y financiero antes de la carga fiscal.

---

## Visual: Ventas NPG
- **Tipo:** KPI / tarjeta o lista  
- **Qué muestra:** Total de *ventas* según la métrica NPG (perspectiva alternativa de ventas).  
- **Funcionalidad:** Comparación de ventas bajo distintas metodologías o agrupaciones contables.

---

## Visual: Deudas largo plazo
- **Tipo:** KPI / tarjeta resumen  
- **Qué muestra:** Importe total de *deudas a largo plazo* registradas.  
- **Funcionalidad:** Evaluar la estructura de financiación a largo plazo y compromisos futuros.

---

## Visual: Series de ventas NPG y acumulado por mes/año
- **Tipo:** gráfico de líneas con acumulado  
- **Qué muestra:** Ventas NPG y su acumulado mensual por ejercicio.  
- **Funcionalidad:** Comparar evolución alternativa de ventas y su aportación acumulada al ejercicio.

### Cálculo o lógica de la medida
- **Qué expresa:** Ventas NPG por periodo y acumulado anual.  
- **Lógica:** Suma simple por periodo y acumulado por fecha dentro del ejercicio.

---

## Visual: Clientes (epígrafe de balance)
-