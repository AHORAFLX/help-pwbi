---

## Visual: Total Pasivo y Patrimonio Neto
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe agregado del *pasivo más el patrimonio neto* del balance en el periodo seleccionado.
- **Funcionalidad:** Permite verificar la igualdad contable y el tamaño total de la financiación y obligaciones de la empresa; sirve como referencia para comparar con el total de activo.

---

## Visual: Patrimonio neto
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor total del *patrimonio neto* en el periodo seleccionado.
- **Funcionalidad:** Mide los fondos propios de la compañía y se usa para análisis de solvencia y evolución del capital contable.

---

## Visual: Amortizaciones
- **Tipo:** KPI / tarjeta o gráfico de evolución
- **Qué muestra:** Importes de *amortizaciones* registrados en el periodo (gasto no monetario por deterioro de activos).
- **Funcionalidad:** Identifica el impacto de la amortización en el resultado; útil para análisis de resultado operativo y para ajustar flujos de caja.

---

## Visual: Selector temporal (Año / Mes)
- **Tipo:** Selector (slicer) o eje temporal
- **Qué muestra:** Permite seleccionar *año* y *mes* para filtrar el resto de visualizaciones.
- **Funcionalidad:** Controla el periodo analizado; cuando se utiliza con medidas acumuladas muestra tendencias mensuales y acumulados por ejercicio.

---

## Visual: Resultado financiero
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado neto de las *operaciones financieras* (ingresos menos gastos financieros).
- **Funcionalidad:** Evalúa el impacto de la financiación y operaciones financieras en el resultado global; útil para análisis de coste de financiación y rentabilidad financiera.

---

## Visual: Impuestos / Beneficios
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe neto de *impuestos sobre beneficios* aplicado al resultado antes de impuestos.
- **Funcionalidad:** Permite medir la carga fiscal del periodo y ajustar el resultado después de impuestos para análisis de rentabilidad neta.

---

## Visual: Subcuentas financieras (detalle)
- **Tipo:** Tabla o lista
- **Qué muestra:** Desglose por *subcuentas* del plan contable que alimentan los resultados financieros.
- **Funcionalidad:** Facilita la trazabilidad desde totales hasta subcuentas específicas para auditoría y análisis detallado de partidas.

---

## Visual: Selector de año
- **Tipo:** Selector (slicer)
- **Qué muestra:** Permite elegir el *ejercicio* a analizar.
- **Funcionalidad:** Filtra todas las visualizaciones por ejercicio seleccionado, posibilitando comparaciones interanuales.

---

## Visual: Otros resultados
- **Tipo:** KPI / tarjeta o tabla
- **Qué muestra:** Importes de *otros resultados* no incluidos en las partidas principales (actividades no recurrentes).
- **Funcionalidad:** Identifica efectos atípicos en el resultado que conviene aislar para analizar la evolución operativa recurrente.

---

## Visual: Variación de provisiones
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Cambios en las *provisiones* del periodo (incrementos o reversiones).
- **Funcionalidad:** Ayuda a entender ajustes por riesgos y contingencias; impacto directo en el resultado del periodo.

---

## Visual: Selector de cuenta de resultados (IdBalance)
- **Tipo:** Selector / tabla
- **Qué muestra:** Permite elegir *partidas del estado de resultados* para ver sus importes y detalle.
- **Funcionalidad:** Facilita la navegación entre diferentes epígrafes del resultado para análisis desagregado.

---

## Visual: Evolución por epígrafe y subcuenta (gráfico combinado)
- **Tipo:** Gráfico (serie temporal con jerarquía)
- **Qué muestra:** Evolución temporal por *epígrafe del balance* y por *subcuentas*, con capacidad de mostrar meses y fechas específicas.
- **Funcionalidad:** Permite analizar la evolución mensual y compararla por epígrafe; el filtro de una subcuenta centraliza el detalle cuando se requiere investigar variaciones.

---

## Visual: Total activo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total del *activo* del balance en el periodo seleccionado.
- **Funcionalidad:** Referencia principal de tamaño de balance para comparaciones con pasivo+patrimonio y análisis de estructura financiera.

---

## Visual: Ventas y acumulado (mes/año)
- **Tipo:** Gráfico de barras/lineas
- **Qué muestra:** Ventas por *mes* con líneas de acumulado por *año* para comparar ejecución mensual y acumulada.
- **Funcionalidad:** Seguimiento de la generación de ingresos en el periodo y evaluación del ritmo de ventas frente al objetivo anual.

### Cálculo o lógica de la medida
- **Qué expresa:** Muestra el volumen de ventas del periodo y su suma acumulada desde inicio de ejercicio.
- **Lógica:** 1) Sumar las ventas del mes; 2) calcular suma acumulada ordenando por fecha dentro del ejercicio seleccionado.

---

## Visual: Variación EBITDA
- **Tipo:** KPI / gráfico
- **Qué muestra:** Cambio absoluto o relativo del *EBITDA* respecto a periodo anterior o presupuestado.
- **Funcionalidad:** Indica la evolución de la capacidad operativa de generación de caja antes de amortizaciones, impuestos y resultados financieros.

---

## Visual: Selector de mes (nombre de mes)
- **Tipo:** Selector (slicer) o eje de gráfico
- **Qué muestra:** Permite seleccionar o visualizar por *meses* del ejercicio.
- **Funcionalidad:** Refinamiento temporal para análisis estacional o comparativo mensual.

---

## Visual: Activo corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe total del *activo corriente* (efectivo, existencias, deudores a corto plazo).
- **Funcionalidad:** Valora la liquidez operativa y necesidades de circulante de la empresa.

---

## Visual: Otros gastos de explotación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Gastos no personales ni financieros relacionados con la *explotación* (gastos generales).
- **Funcionalidad:** Permite controlar estructura de costes operativos y su impacto en el resultado operativo.

---

## Visual: Cash Flow (flujo de caja)
- **Tipo:** Gráfico de series / KPI
- **Qué muestra:** Flujo de caja operativo o total generado en el periodo.
- **Funcionalidad:** Evalúa la capacidad de la actividad para generar efectivo; base para análisis de liquidez y planificación financiera.

### Cálculo o lógica de la medida
- **Qué expresa:** Flujo de caja neto del periodo (entradas menos salidas de efectivo).
- **Lógica:** 1) Partir del resultado neto; 2) ajustar por partidas no monetarias (amortizaciones, provisiones); 3) incorporar variaciones del capital circulante y otros cobros/pagos operativos.

---

## Visual: Compras
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe de *compras* de bienes y servicios registradas en el periodo.
- **Funcionalidad:** Control del coste de adquisición y referencia para cálculo de margen bruto y análisis de proveedores.

---

## Visual: Ventas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de *ventas* contabilizadas en el periodo.
- **Funcionalidad:** Indicador principal de ingresos; base para todos los ratios de rendimiento comercial y cálculo de márgenes.

---

## Visual: Clientes (lista)
- **Tipo:** Tabla / slicer
- **Qué muestra:** Relación de *clientes* implicados en las ventas o cuentas a cobrar.
- **Funcionalidad:** Permite segmentar análisis por cliente y detectar concentraciones de riesgo o clientes clave.

---

## Visual: Activo no corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor total del *activo no corriente* (inmovilizado material, intangible, inversiones a largo plazo).
- **Funcionalidad:** Mide la inversión permanente en activos y su peso en la estructura patrimonial.

---

## Visual: Tesorería
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Saldos líquidos disponibles (*efectivo y equivalentes*).
- **Funcionalidad:** Indicador de liquidez inmediata; esencial para análisis de solvencia a corto plazo y decisiones de pago/inversión.

---

## Visual: Margen neto
- **Tipo:** KPI / gráfico
- **Qué muestra:** Margen neto como porcentaje o importe (beneficio neto sobre ventas).
- **Funcionalidad:** Mide la rentabilidad final de la actividad tras impuestos y gastos financieros.

### Cálculo o lógica de la medida
- **Qué expresa:** Rentabilidad neta respecto a las ventas.
- **Lógica:** 1) Dividir beneficio neto entre ventas del periodo; 2) expresar como porcentaje para comparabilidad.

---

## Visual: Resultado del ejercicio
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado neto atribuible al ejercicio (beneficio o pérdida).
- **Funcionalidad:** Mide el rendimiento final del periodo y sirve para la comparación interanual y la distribución de beneficios.

---

## Visual: Existencias
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor de *existencias* en almacén al cierre del periodo.
- **Funcionalidad:** Importante para control de stock, valoración de inmovilizado circulante y análisis de rotación.

---

## Visual: Ventas acumuladas (mes/año)
- **Tipo:** Gráfico combinado (mes vs acumulado)
- **Qué muestra:** Ventas por mes y su acumulado dentro del año.
- **Funcionalidad:** Permite comparar ritmo mensual con el acumulado y detectar desviaciones en la ejecución de ventas.

### Cálculo o lógica de la medida
- **Qué expresa:** Ventas mensuales y suma acumulada desde inicio de ejercicio.
- **Lógica:** 1) Sumar ventas por mes; 2) calcular running total ordenado por fecha dentro del ejercicio.

---

## Visual: Empleados (lista)
- **Tipo:** Tabla / slicer
- **Qué muestra:** Relación de *empleados* asociados a costes de personal u otras dimensiones.
- **Funcionalidad:** Permite segmentar gastos de personal y asignar costes por empleado o unidad organizativa.

---

## Visual: Deudas a corto plazo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de *deudas a corto plazo* (pasivo corriente).
- **Funcionalidad:** Evalúa las obligaciones de pago en el corto plazo y su relación con la liquidez disponible.

---

## Visual: Compras NPG (no presupuestado/grupo específico)
- **Tipo:** KPI / tarjeta o gráfico
- **Qué muestra:** Compras registradas en una categoría específica marcada como *NPG* (p. ej. no presupuestadas o subgrupo).
- **Funcionalidad:** Ayuda a monitorizar compras fuera de la planificación estándar y detectar desviaciones en aprovisionamiento.

---

## Visual: Proveedores
- **Tipo:** Tabla / lista
- **Qué muestra:** Detalle de *proveedores* y su peso en las compras o cuentas a pagar.
- **Funcionalidad:** Permite analizar concentración de proveedores y gestionar plazos de pago y negociación.

---

## Visual: Empresas (selector)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Permite seleccionar la *empresa* o unidad legal para filtrar los datos.
- **Funcionalidad:** Filtrado por ámbito legal o entidad para análisis consolidado o por compañía.

---

## Visual: Resultado de explotación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado operativo antes de resultados financieros e impuestos (*resultado de explotación*).
- **Funcionalidad:** Mide la rentabilidad de la actividad principal, excluyendo efectos financieros y fiscales.

---

## Visual: Pasivo no corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe de *pasivos a largo plazo* (deudas y obligaciones con vencimiento superior a 12 meses).
- **Funcionalidad:** Permite analizar la estructura de deuda a largo plazo y ratio de apalancamiento.

---

## Visual: Gastos financieros
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Coste financiero total del periodo (intereses y gastos asociados).
- **Funcionalidad:** Evalúa el impacto del endeudamiento en la cuenta de resultados y sirve para análisis de cobertura financiera.

---

## Visual: Disponible (liquidez inmediata)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Recursos *disponibles* en caja y bancos.
- **Funcionalidad:** Indicador operativo de liquidez para pagos inmediatos y planificación de tesorería.

---

## Visual: Margen Neto por mes y acumulado
- **Tipo:** Gráfico de líneas/barras
- **Qué muestra:** Evolución mensual del *margen neto* y su acumulado por año.
- **Funcionalidad:** Permite analizar la tendencia de rentabilidad neta a lo largo del ejercicio y detectar estacionalidad.

---

## Visual: Ingresos de explotación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Ingresos derivados de la *actividad principal* (ventas netas operativas).
- **Funcionalidad:** Base para cálculo de márgenes operativos y seguimiento del desempeño de la actividad core.

---

## Visual: Ejercicio (selector)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Permite elegir el *ejercicio contable* completo (año fiscal).
- **Funcionalidad:** Cambia el contexto temporal del informe para comparativas por anualidad.

---

## Visual: Margen bruto por mes y acumulado
- **Tipo:** Gráfico combinado
- **Qué muestra:** Margen bruto mensual y su acumulado dentro del ejercicio.
- **Funcionalidad:** Monitoriza rentabilidad por ventas antes de gastos de explotación y facilita análisis de coste de ventas.

### Cálculo o lógica de la medida
- **Qué expresa:** Margen bruto como importe o porcentaje sobre ventas.
- **Lógica:** 1) Restar coste de ventas a las ventas; 2) calcular margen porcentual dividiendo por ventas; 3) para acumulados, sumar progresivamente por periodo.

---

## Visual: Centros de coste (descripción)
- **Tipo:** Tabla / slicer
- **Qué muestra:** Lista de *centros de coste* para asignación de gastos e ingresos.
- **Funcionalidad:** Permite segmentar el análisis por unidades internas y analizar rentabilidad y control presupuestario por centro.

---

## Visual: Selector Balance (IdBalance)
- **Tipo:** Selector / tabla
- **Qué muestra:** Permite cambiar entre distintas *configuraciones de balance* o vistas predefinidas.
- **Funcionalidad:** Facilita la visualización de distintos esquemas contables o presentaciones del balance según necesidad de análisis.

---

## Visual: Cash Flow acumulado (mes/año)
- **Tipo:** Gráfico de líneas (acumulado)
- **Qué muestra:** Flujo de caja *acumulado* desde inicio de ejercicio por mes.
- **Funcionalidad:** Permite valorar la evolución de liquidez a lo largo del ejercicio y comparar ritmos de generación de caja.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma acumulada del flujo de caja por fechas ordenadas.
- **Lógica:** 1) Calcular flujo por periodo; 2) aplicar running total ordenado por fecha dentro del ejercicio.

---

## Visual: Resultado antes de impuestos
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado obtenido *antes de la imputación del impuesto sobre sociedades*.
- **Funcionalidad:** Medida para analizar rentabilidad previa a la carga fiscal y base para cálculo de impuestos.

---

## Visual: Ventas NPG (categoría NPG)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Ventas pertenecientes a la categoría *NPG* (segmento o marca/actividad específica).
- **Funcionalidad:** Segmentar ingresos por tipo de negocio o canal para comparar rendimiento entre segmentos.

---

## Visual: Deudas a largo plazo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de *deuda a largo plazo* de la entidad.
- **Funcionalidad:** Evaluación del apalancamiento estructural y planificación de vencimientos.

---

## Visual: Ventas NPG2 y acumulado
- **Tipo:** Gráfico mensual y acumulado
- **Qué muestra:** Series de *ventas de la categoría NPG2* por mes y su acumulado.
- **Funcionalidad:** Seguimiento detallado de un segmento específico de ventas y su contribución al acumulado anual.

---

## Visual: Clientes (consolidado)
- **Tipo:** KPI / tarjeta o lista
- **Qué muestra:** Métrica agregada relacionada con *clientes* (puede ser número de clientes o importe total por clientes).
- **Funcionalidad:** Medir concentración de ingresos por clientes y detectar riesgos comerciales.

---

## Visual: Trimestre (selector)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Permite agrupar y filtrar datos por *trimestres*.
- **Funcionalidad:** Facilita comparativas por trimestre y análisis estacional más amplio que el mensual.

---

## Visual: Resultado operaciones continuadas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado atribuible a *operaciones continuadas*, excluyendo resultados discontinuados o extraordinarios.
- **Funcionalidad:** Permite una visión recurrente de la rentabilidad operativa sostenible.

---

## Visual: Gastos de personal
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de *gastos de personal* en el periodo (sueldos, cargas sociales).
- **Funcionalidad:** Control del componente salarial del coste y su evolución relativa a ventas y EBITDA.

---

## Visual: Resultado (Resultado ejercicio y acumulado)
- **Tipo:** Gráfico mensual y acumulado
- **Qué muestra:** Resultado neto por mes y su acumulado por año.
- **Funcionalidad:** Analizar cómo se va construyendo el resultado anual y detectar meses clave que impactan el resultado final.

---

## Visual: Pasivo corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total del *pasivo corriente* (obligaciones a pagar dentro de los 12 meses).
- **Funcionalidad:** Medida para evaluar necesidades de financiación a corto plazo y relación con activo corriente.

---

## Visual: Ingresos financieros
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Rendimientos financieros obtenidos (intereses cobrados, rendimientos de inversiones).
- **Funcionalidad:** Contrapeso a los gastos financieros para medir resultado neto financiero.

---

## Visual: Total Pasivos y Patrimonio (otro enfoque)
- **Tipo:** KPI / tarjeta o indicador de conciliación
- **Qué muestra:** Reitera el *total del pasivo y patrimonio* como control de equilibrio patrimonial.
- **Funcionalidad:** Comprobación de consistencia del balance y referencia para ratios de estructura.

---

## Visual: Resultado antes de impuestos (detalle por subcuenta)
- **Tipo:** Tabla / gráfico
- **Qué muestra:** Desglose del *resultado antes de impuestos* por subcuenta o epígrafe económico.
- **Funcionalidad:** Facilita la identificación de partidas que más aportan o restan al resultado fiscal.

---

## Visual: Compras NPG (detalle)
- **Tipo:** Tabla o KPI
- **Qué muestra:** Compras asociadas a la categoría *NPG* con posible desglose por proveedor o centro.
- **Funcionalidad:** Monitoreo de compras específicas fuera del