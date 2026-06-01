## Página: FIN.BALANCE

A continuación se documentan las visualizaciones disponibles en la página FIN.BALANCE. Cada visualización está descrita de forma funcional: tipo, qué muestra y su utilidad práctica. Para indicadores financieros clave se incluye la lógica conceptual del cálculo cuando procede.

---

## Visual: Resultado antes de impuestos
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe del resultado antes de impuestos del periodo seleccionado.
- **Funcionalidad:** Proporciona una vista rápida del beneficio o pérdida antes de aplicar impuestos. Sirve como indicador principal para análisis de rentabilidad previa a cargas fiscales.

---

## Visual: Balance de situación (selección de epígrafe)
- **Tipo:** selector / tabla jerárquica
- **Qué muestra:** Epígrafes o partidas del balance de situación para filtrar o navegar por el detalle del balance.
- **Funcionalidad:** Permite seleccionar el epígrafe del balance a analizar y condiciona otras visualizaciones que muestran valores por partida.

---

## Visual: Subcuentas del balance
- **Tipo:** tabla / lista
- **Qué muestra:** Detalle por subcuenta contable dentro del balance (subdesglose de masas patrimoniales).
- **Funcionalidad:** Facilita el desglose fino de partidas para identificar movimientos en subcuentas específicas y navegar hacia valores acumulados o por periodo.

---

## Visual: Patrimonio neto (valor puntual)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor del patrimonio neto en el periodo seleccionado.
- **Funcionalidad:** Indicador directo del patrimonio de la entidad; utilizado para revisar solvencia y evolución patrimonial.

---

## Visual: Compras
- **Tipo:** KPI / tarjeta o gráfico de importe
- **Qué muestra:** Total de compras registradas en el periodo seleccionado.
- **Funcionalidad:** Permite monitorizar el gasto en compras y compararlo con periodos anteriores o con otros costes operativos.

---

## Visual: Recursos a corto plazo (pasivo corriente)
- **Tipo:** KPI / tarjeta o métrica
- **Qué muestra:** Importe de recursos o exigible a corto plazo del balance.
- **Funcionalidad:** Mide las obligaciones financieras y de pasivo con vencimiento a corto plazo; se usa en análisis de liquidez y gestión del circulante.

---

## Visual: Activo corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total del activo corriente en el periodo seleccionado.
- **Funcionalidad:** Permite evaluar la disponibilidad y recursos líquidos o realizables a corto plazo del grupo analizado.

---

## Visual: Gastos financieros
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe de gastos financieros en el periodo seleccionado.
- **Funcionalidad:** Indicador de coste financiero, útil para valorar el impacto de la financiación sobre el resultado.

---

## Visual: Patrimonio neto (desglose/composición)
- **Tipo:** tabla / tarjeta desglosada
- **Qué muestra:** Componentes que conforman el patrimonio neto.
- **Funcionalidad:** Permite ver la composición del patrimonio (reservas, resultados, aportaciones) para evaluar su estructura.

---

## Visual: Evolución del pasivo total por año y mes
- **Tipo:** gráfico de series temporales (eje año/mes)
- **Qué muestra:** Pasivo total y su acumulado a lo largo de meses y años.
- **Funcionalidad:** Analiza la tendencia del pasivo total en el tiempo y distingue entre valor puntual y acumulado para ver estacionalidad o crecimiento.

### Cálculo o lógica de la medida
- **Qué expresa:** Comparación entre pasivo en un periodo puntual y pasivo acumulado hasta ese periodo.
- **Lógica:** 
  1. Valor puntual: suma del pasivo total en el periodo.
  2. Acumulado: suma progresiva de pasivos desde inicio de ejercicio hasta el periodo seleccionado.

---

## Visual: Clientes (saldo o exposición)
- **Tipo:** tabla / KPI
- **Qué muestra:** Importe relacionado con clientes (vencimientos, saldo o provisiones por clientes).
- **Funcionalidad:** Permite identificar la exposición a clientes y analizar riesgo de crédito o rotación de cobros.

---

## Visual: Pasivo total acumulado por mes y año
- **Tipo:** gráfico de series temporales
- **Qué muestra:** Pasivo total acumulado por mes dentro del año.
- **Funcionalidad:** Visualiza la evolución acumulada del pasivo en el periodo para detectar tendencias de endeudamiento.

---

## Visual: Resultados del ejercicio
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado neto del ejercicio (beneficio o pérdida) en el periodo seleccionado.
- **Funcionalidad:** Indicador clave de rentabilidad neta que se utiliza para decisiones de reparto de resultados o reservas.

---

## Visual: Gastos de personal
- **Tipo:** KPI / tarjeta o gráfico de importe
- **Qué muestra:** Total de gastos de personal en el periodo.
- **Funcionalidad:** Permite controlar coste laboral y su impacto en la cuenta de resultados.

---

## Visual: Proveedores (evolución por año/mes)
- **Tipo:** gráfico temporal
- **Qué muestra:** Indicador de proveedores o saldo de proveedores a lo largo de meses y años.
- **Funcionalidad:** Facilita la gestión del pasivo comercial y análisis de plazos de pago.

---

## Visual: Selector mensual (Nombre del mes)
- **Tipo:** selector (slicer) o eje de gráfico
- **Qué muestra:** Meses del año para filtrar las visualizaciones temporales.
- **Funcionalidad:** Permite limitar el análisis a un mes concreto o comparar meses.

---

## Visual: Variación por año y epígrafe (comparativo)
- **Tipo:** gráfico comparativo / variación interanual
- **Qué muestra:** Variación anual por epígrafe del balance, combinando subcuentas y fechas.
- **Funcionalidad:** Identifica cambios significativos entre ejercicios por partidas del balance, útil para auditoría y análisis de tendencias.

---

## Visual: Pasivo corriente (valor puntual)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe del pasivo corriente (exigible a corto plazo).
- **Funcionalidad:** Indicador para evaluar las obligaciones inmediatas y su compatibilidad con el activo corriente.

---

## Visual: Patrimonio neto acumulado por mes y año
- **Tipo:** gráfico de series temporales
- **Qué muestra:** Evolución acumulada del patrimonio neto a lo largo de meses del año.
- **Funcionalidad:** Observa la evolución patrimonial acumulada para detectar generación o erosión de capital.

---

## Visual: IdBalance (cuenta/selección en cuenta de resultados)
- **Tipo:** selector / lista
- **Qué muestra:** Identificador o selección de cuentas dentro de la cuenta de resultados para filtrar.
- **Funcionalidad:** Permite cambiar el foco de análisis entre distintas cuentas de resultados.

---

## Visual: Recursos a largo plazo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Pasivo y recursos con vencimiento a largo plazo.
- **Funcionalidad:** Evalúa la estructura del pasivo a largo plazo y su efecto en la solvencia financiera.

---

## Visual: Otros resultados
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe de otros resultados (partidas no recurrentes o no operativas).
- **Funcionalidad:** Aísla impactos extraordinarios o no operativos sobre el resultado.

---

## Visual: Pasivo corriente (desglose por epígrafe)
- **Tipo:** tabla / listado
- **Qué muestra:** Desglose de partidas que componen el pasivo corriente.
- **Funcionalidad:** Permite analizar la estructura interna del pasivo a corto plazo.

---

## Visual: Existencias
- **Tipo:** KPI / tarjeta o gráfico
- **Qué muestra:** Valor de existencias en el periodo seleccionado.
- **Funcionalidad:** Monitoriza inventarios y su impacto en el activo corriente y en necesidades de capital circulante.

---

## Visual: Selector de ejercicio fiscal
- **Tipo:** selector (slicer)
- **Qué muestra:** Ejercicios disponibles para filtrar el resto de visualizaciones.
- **Funcionalidad:** Cambia el contexto temporal a un ejercicio concreto para análisis comparativos.

---

## Visual: Clientes y clientes acumulado por año/mes
- **Tipo:** gráfico de series temporales
- **Qué muestra:** Valores de clientes en el periodo y su acumulado mes a mes.
- **Funcionalidad:** Permite analizar evolución de la cartera de clientes y su impacto acumulado en el balance.

---

## Visual: Ventas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de ventas en el periodo seleccionado.
- **Funcionalidad:** Indicador de ingresos de explotación, útil para relación con margen y control de ingresos.

---

## Visual: Resultado de operaciones continuadas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado proveniente de las operaciones continuadas, excluyendo discontinuadas o extraordinarias.
- **Funcionalidad:** Mide la rentabilidad recurrente del negocio sin distorsiones por elementos no recurrentes.

---

## Visual: Ingresos de explotación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Ingresos derivados de la actividad principal de la empresa.
- **Funcionalidad:** Base para el análisis operativo y cálculo de márgenes operativos.

---

## Visual: Clientes acumulado por mes
- **Tipo:** gráfico temporal
- **Qué muestra:** Evolución acumulada de clientes por mes.
- **Funcionalidad:** Visualiza la acumulación de saldos de clientes para evaluar tendencia de cobros/ventas a crédito.

---

## Visual: Centros de coste (descripción)
- **Tipo:** selector / lista
- **Qué muestra:** Centro(s) de coste disponibles para filtrar el informe.
- **Funcionalidad:** Permite segmentar análisis por centro de coste para control presupuestario y asignación de gastos.

---

## Visual: Empresa (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o sociedades disponibles en el modelo.
- **Funcionalidad:** Filtra todas las visualizaciones por entidad jurídica para análisis consolidados o por empresa.

---

## Visual: Amortizaciones
- **Tipo:** KPI / tarjeta o gráfico
- **Qué muestra:** Total de amortizaciones registradas en el periodo.
- **Funcionalidad:** Controla la carga de amortización sobre resultados y su implicación en activos no corrientes.

---

## Visual: Solvencia
- **Tipo:** KPI / ratio
- **Qué muestra:** Indicador de solvencia financiera de la entidad.
- **Funcionalidad:** Mide la capacidad para atender obligaciones a largo plazo y evaluar estructura de capital frente a deudas.

### Cálculo o lógica de la medida
- **Qué expresa:** Capacidad de la empresa para cumplir obligaciones a largo plazo.
- **Lógica:** 
  1. Relación entre activos totales o patrimonio y pasivos totales.
  2. Fórmula conceptual: patrimonio neto / pasivo total (u otra variante de solvencia según definición interna).

---

## Visual: Evolución del patrimonio (variación anual por epígrafe)
- **Tipo:** gráfico comparativo temporal
- **Qué muestra:** Variación anual del patrimonio por epígrafe del balance.
- **Funcionalidad:** Detecta cambios relevantes en partidas patrimoniales entre ejercicios.

---

## Visual: Activo total acumulado por mes y año
- **Tipo:** gráfico de series
- **Qué muestra:** Activo total acumulado mes a mes dentro del ejercicio.
- **Funcionalidad:** Visualiza la evolución del activo agregado y su acumulación para detectar tendencias de inversión o desinversión.

---

## Visual: Deudas a largo plazo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe de deudas y obligaciones con vencimiento a largo plazo.
- **Funcionalidad:** Permite analizar estructura del endeudamiento a largo plazo y su efecto en ratios financieros.

---

## Visual: Ratio de endeudamiento
- **Tipo:** KPI / ratio
- **Qué muestra:** Grado de endeudamiento relativo de la entidad.
- **Funcionalidad:** Indicador clave para evaluar riesgo financiero y estructura de capital.

### Cálculo o lógica de la medida
- **Qué expresa:** Proporción de deuda respecto a recursos propios o activos.
- **Lógica:** 
  1. Ratio estándar: pasivo total / patrimonio neto o pasivo total / activo total.
  2. Interpretación: valores mayores indican mayor dependencia de financiación ajena.

---

## Visual: Selector de empleados
- **Tipo:** selector (slicer)
- **Qué muestra:** Empleados disponibles para filtrar datos relacionados (si procede).
- **Funcionalidad:** Filtra visualizaciones relacionadas con costes de personal u otros indicadores por empleado.

---

## Visual: Total activo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe del activo total en el periodo seleccionado.
- **Funcionalidad:** Indicador global del volumen económico del balance y base para ratios como endeudamiento o rentabilidad sobre activos.

---

## Visual: Liquidez
- **Tipo:** KPI / ratio
- **Qué muestra:** Medida de liquidez, reflejando capacidad para atender pasivos a corto plazo.
- **Funcionalidad:** Usada para evaluar si el activo corriente cubre suficientemente el pasivo corriente.

### Cálculo o lógica de la medida
- **Qué expresa:** Capacidad de la empresa para pagar sus obligaciones inmediatas.
- **Lógica:** 
  1. Relación entre activo corriente y pasivo corriente.
  2. Fórmula conceptual frecuente: activo corriente / pasivo corriente.

---

## Visual: Otros gastos de explotación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de otros gastos de explotación en el periodo.
- **Funcionalidad:** Permite controlar costes operativos no clasificados en otras categorías y su impacto en el resultado operativo.

---

## Visual: Activo total (otra variante: ActivoTotal2 con acumulado)
- **Tipo:** gráfico de series temporales
- **Qué muestra:** Activo total y su acumulado a lo largo del ejercicio.
- **Funcionalidad:** Seguimiento de la evolución del activo y comparación entre acumulados y puntuales.

---

## Visual: Tesorería (valor y acumulado)
- **Tipo:** gráfico de series temporales
- **Qué muestra:** Tesorería (disponible) y su acumulado mes a mes.
- **Funcionalidad:** Permite controlar flujos de caja y tendencia de liquidez operativa.

---

## Visual: Activo no corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe del activo no corriente (inmovilizado) en el periodo.
- **Funcionalidad:** Sirve para controlar inversiones a largo plazo y calcular amortizaciones.

---

## Visual: Activo corriente (métrica financiera)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total del activo corriente en el periodo (versión del modelo financiero).
- **Funcionalidad:** Utilizada en cálculo de ratios de liquidez y fondo de maniobra.

---

## Visual: Proveedores (evolución por mes y año) — segunda instancia
- **Tipo:** gráfico temporal
- **Qué muestra:** Evolución del saldo de proveedores por mes dentro del ejercicio.
- **Funcionalidad:** Analiza comportamiento de pagos a proveedores y plazos comerciales.

---

## Visual: Fondo de maniobra
- **Tipo:** KPI / ratio (métrica absoluta)
- **Qué muestra:** Diferencia entre activo corriente y pasivo corriente (fondo de maniobra).
- **Funcionalidad:** Mide la disponibilidad neta a corto plazo para financiar operaciones corrientes.

### Cálculo o lógica de la medida
- **Qué expresa:** Exceso de activos corrientes sobre pasivos corrientes.
- **Lógica:** 
  1. Fondo de maniobra = activo corriente − pasivo corriente.
  2. Interpretación: positivo indica capacidad para financiar operaciones; negativo indica tensión de liquidez.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario.
- **Funcionalidad:** Filtra todas las visualizaciones por año para análisis anual o comparativo.

---

## Visual: Proveedores (listado/desglose)
- **Tipo:** tabla / listado
- **Qué muestra:** Detalle por proveedor.
- **Funcionalidad:** Permite identificar saldos por proveedor y analizar concentración de pasivos comerciales.

---

## Visual: Activo no corriente (desglose por epígrafe)
- **Tipo:** tabla / tarjeta desglosada
- **Qué muestra:** Componentes del activo no corriente.
- **Funcionalidad:** Ayuda a revisar inversiones en inmovilizado y su evolución.

---

## Visual: Impuestos / beneficios
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe de impuestos o beneficios fiscales del periodo.
- **Funcionalidad:** Permite aislar la carga fiscal del resultado y comparar con provisiones fiscales.

---

## Visual: Disponible (tesorería inmediata)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Liquidez inmediata disponible (efectivo y equivalentes).
- **Funcionalidad:** Indicador de disponibilidad inmediata de caja.

---

## Visual: Pasivo no corriente (desglose)
- **Tipo:** KPI / tarjeta o tabla
- **Qué muestra:** Total del pasivo no corriente.
- **Funcionalidad:** Evaluación de obligaciones a largo plazo y su peso en la estructura de pasivos.

---

## Visual: Resultado de explotación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado operativo (explotación) antes de elementos financieros e impuestos.
- **Funcionalidad:** Indicador del rendimiento operativo principal del negocio.

---

## Visual: Patrimonio neto (otra variante: PatrimonioNeto2 con acumulado)
- **Tipo:** gráfico de series temporales
- **Qué muestra:** Patrimonio neto y su acumulado por mes y año.
- **Funcionalidad:** Visualiza generación de patrimonio a lo largo del ejercicio y su tendencia acumulada.

---

## Visual: Tesorería acumulada por mes y año
- **Tipo:** gráfico temporal
- **Qué muestra:** Tesorería acumulada mes a mes.
- **Funcionalidad:** Ayuda a gestionar la liquidez a lo largo del ejercicio y a planificar necesidades de caja.

---

## Visual: Total PN y Pasivo
- **Tipo:** KPI / tarjeta o gráfico combinado
- **Qué muestra:** Suma conjunta de patrimonio neto y pasivo (equivalente al pasivo y patrimonio).
- **Funcionalidad:** Comprobación de equilibrio patrimonial; útil para validación del balance.

---

## Visual: Ingresos financieros
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Ingresos de naturaleza financiera en el periodo.
- **Funcionalidad:** Evalúa rendimientos financieros y su contribución al resultado.

---

## Visual: Deudas a corto plazo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de deudas con vencimiento a corto plazo.
- **Funcionalidad:** Control de pasivos de corto plazo que afectan liquidez.

---

## Visual: Selector de trimestre
- **Tipo:** selector (slicer)
- **Qué muestra:** Trimestres del año para filtrar datos