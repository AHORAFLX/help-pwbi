## Página: FIN.CONFIGURACIÓN

Esta página es la central de **configuración** para todo el ámbito y módulo Financiero. Todos los elementos de la página están orientados a *controlar qué información se muestra u oculta*, ajustar parámetros de visualización y establecer valores de filtro o conmutadores que afectan a los paneles principales del informe financiero.

---

## Visual: Resultado antes de impuestos
- **Tipo:** KPI (tarjeta de valor de partida)
- **Qué muestra:** Importe neto del resultado antes de impuestos configurado para el contexto seleccionado.
- **Funcionalidad:** Elemento de *configuración* que actúa como indicador de referencia; permite activar o desactivar la visualización de la partida "Resultado antes de impuestos" en los paneles principales y sirve como valor comprobable en simulaciones.

---

## Visual: Gastos financieros
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Total de gastos financieros para el periodo o ejercicio configurado.
- **Funcionalidad:** Control de visualización de la partida de gastos financieros en los análisis; usado para incluir/excluir o resaltar estos gastos en vistas consolidadas.

---

## Visual: Patrimonio neto
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Valor del patrimonio neto a fecha configurada.
- **Funcionalidad:** Elemento de *configuración* para mostrar u ocultar el patrimonio neto en informes de balance y para servir de referencia en cálculos de ratios financieros.

---

## Visual: Compras
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Importe total de compras registradas en el periodo.
- **Funcionalidad:** Control para activar la visualización de compras en informes de explotación y para ajustar parámetros de agregación en comparativas.

---

## Visual: Gastos de personal
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Total de gastos de personal del periodo seleccionado.
- **Funcionalidad:** Toggle de visualización y parámetro de configuración para decisiones de detalle en cuenta de resultados y análisis de coste laboral.

---

## Visual: Activo corriente
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Suma del activo corriente presente en el balance configurado.
- **Funcionalidad:** Elemento de configuración que controla la aparición del bloque "Activo corriente" en los paneles de balance y en cálculos de liquidez.

---

## Visual: Resultados del ejercicio
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Resultado neto del ejercicio según la configuración vigente.
- **Funcionalidad:** Indicador configurable para mostrar/ocultar el resultado del ejercicio y para alimentar comparativas y KPI consolidados.

---

## Visual: Total Pasivo y Patrimonio Neto
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Total conjunto de pasivo más patrimonio neto.
- **Funcionalidad:** Parámetro de control para la presentación del total de financiación en el balance; útil para comprobaciones de equilibrio contable en vistas configurables.

---

## Visual: Pasivo corriente
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Importe del pasivo a corto plazo.
- **Funcionalidad:** Control de visualización para partidas de pasivo corriente en paneles de balance y para activar su inclusión en ratios de liquidez.

---

## Visual: Amortizaciones
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Total de amortizaciones reconocidas en el periodo.
- **Funcionalidad:** Elemento de configuración para mostrar u ocultar amortizaciones en la cuenta de resultados y en modelos de simulación.

---

## Visual: Otros resultados
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Importe de resultados no recurrentes u otros resultados.
- **Funcionalidad:** Toggle de visualización para aislar o incluir otros resultados en los análisis financieros.

---

## Visual: Impuestos / Beneficios
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Total de impuestos o beneficios fiscales del periodo.
- **Funcionalidad:** Configura la presencia de la línea de impuestos en los paneles contables y en simulaciones de cierre.

---

## Visual: Resultado de explotación
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Resultado operativo antes de elementos financieros y extraordinarios.
- **Funcionalidad:** Control de visualización para enfatizar o ocultar el resultado de explotación en los cuadros de mando y análisis operativos.

---

## Visual: Deudas C/P (corto plazo)
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Importe de deudas a corto plazo.
- **Funcionalidad:** Elemento orientado a la configuración de la presentación del pasivo a corto plazo en balances y análisis de vencimientos.

---

## Visual: Pasivo no corriente
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Suma del pasivo a largo plazo.
- **Funcionalidad:** Toggle para incluir o excluir el pasivo no corriente en vistas de balance enfocado a largos plazos y en cálculos de apalancamiento.

---

## Visual: Proveedores
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Saldo total de proveedores.
- **Funcionalidad:** Control de visualización para la partida proveedores; utilizado en análisis de circulante y gestión de pagos.

---

## Visual: Resultado financiero
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Balance neto de ingresos y gastos financieros.
- **Funcionalidad:** Elemento de configuración para mostrar la contribución financiera al resultado global y para activar controles específicos en simulaciones.

---

## Visual: Selector de ejercicio
- **Tipo:** Selector (slicer) de ejercicio
- **Qué muestra:** Lista de ejercicios fiscales disponibles para filtrar todo el módulo financiero.
- **Funcionalidad:** Control global de *configuración* que determina el ejercicio aplicado a todos los visuales financieros de los paneles principales. Cambiar este selector actualiza todos los KPI y gráficos dependientes.
### Cálculo o lógica del selector
- **Qué expresa:** Ejercicio fiscal activo para el modelo financiero.
- **Lógica:** Al seleccionar un ejercicio, se aplican filtros temporales sobre las tablas financieras para recalcular y mostrar los valores correspondientes al ejercicio elegido.

---

## Visual: Existencias
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Valor total de existencias en el periodo configurado.
- **Funcionalidad:** Toggle de presentación para incluir existencias en el análisis de activos circulantes y en coste de ventas.

---

## Visual: Ingresos de explotación
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Total de ingresos operativos por la actividad principal.
- **Funcionalidad:** Control de visualización y parámetro para la cuenta de explotación; permite comparativas y ajustes en simulaciones operativas.

---

## Visual: Tesorería
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Liquidez disponible (cash) según la configuración actual.
- **Funcionalidad:** Elemento de configuración para visibilizar o ocultar la tesorería en paneles de caja y en cuadros de seguimiento de liquidez.

---

## Visual: Ventas
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Importe total de ventas en el periodo seleccionado.
- **Funcionalidad:** Control para mostrar ventas en informes y para ajustar parámetros de comparación con presupuestos y objetivos.

---

## Visual: Clientes
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Saldo total de clientes (cuentas por cobrar).
- **Funcionalidad:** Toggle de visualización para incluir o destacar clientes en análisis de circulante y riesgo de crédito.

---

## Visual: Deudas a largo plazo
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Suma de deudas a largo plazo.
- **Funcionalidad:** Elemento de configuración para la presentación del endeudamiento a largo plazo en paneles de pasivo y en análisis de solvencia.

---

## Visual: Otros gastos de explotación
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Total de otros gastos operativos.
- **Funcionalidad:** Toggle para incluir/excluir estos gastos en la cuenta de explotación y en escenarios de sensibilidad.

---

## Visual: Activo no corriente
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Suma del activo no corriente (inmovilizado).
- **Funcionalidad:** Control de visualización para la sección de activos a largo plazo en los balances y para análisis de inversión.

---

## Visual: Selector de cuenta de resultados
- **Tipo:** Selector (slicer) de cuenta de resultados / IdBalance
- **Qué muestra:** Opciones de agrupaciones o familias de la cuenta de resultados para filtrar la vista.
- **Funcionalidad:** Elemento de *configuración* que permite seleccionar qué subgrupo de la cuenta de resultados se mostrará en los paneles principales; afecta a todos los gráficos y KPI que desglosan la cuenta de explotación.
### Cálculo o lógica del selector
- **Qué expresa:** Filtro por agrupación de cuenta de resultados aplicada al modelo.
- **Lógica:** La selección actúa como filtro de contexto para las medidas financieras, limitando las agregaciones a la familia de cuentas elegida.

---

## Visual: Selector de balance de situación
- **Tipo:** Selector (slicer) de balance / IdBalance
- **Qué muestra:** Opciones para filtrar distintas estructuras o versiones del balance de situación.
- **Funcionalidad:** Control de *configuración* que determina qué versión o sección del balance se aplica en los paneles principales del informe (por ejemplo, distintos layouts o desgloses).
### Cálculo o lógica del selector
- **Qué expresa:** Versión o id de balance activo para las visualizaciones.
- **Lógica:** La elección configura las dimensiones del balance utilizadas por las visualizaciones y recalcula totales en función de la estructura seleccionada.

---

## Visual: Total activo
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Suma total del activo según la configuración actual del balance.
- **Funcionalidad:** Elemento de configuración para mostrar el total de activo en vistas de balance y para comprobar el cierre contable frente al total de pasivo y patrimonio.

---

## Visual: Disponible
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Saldo disponible inmediato (efectivo y equivalentes) configurado.
- **Funcionalidad:** Control de visualización para destacar el efectivo disponible en paneles de caja y para simulaciones de liquidez.

---

## Visual: Variación de provisiones
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Incremento o disminución neta de provisiones en el periodo.
- **Funcionalidad:** Elemento de configuración que determina si la variación de provisiones se muestra como línea independiente en análisis operativos y provisionales.

---

## Visual: Resultado de operaciones continuadas
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Resultado correspondiente a operaciones continuadas, excluyendo discontinuadas.
- **Funcionalidad:** Toggle de visualización para segregar el resultado de operaciones continuadas en el informe global.

---

## Visual: Ingresos financieros
- **Tipo:** KPI (tarjeta de valor)
- **Qué muestra:** Total de ingresos financieros registrados en el periodo.
- **Funcionalidad:** Control para mostrar o ocultar los ingresos financieros en el desglose del resultado y en el análisis financiero.

---

Nota: Todos los elementos descritos son controles de *configuración* y deben utilizarse para ajustar la visibilidad, el alcance de los datos y los parámetros de cálculo que afectan a los paneles principales del módulo financiero. Cada selector o KPI actúa como filtro o conmutador que repercute en las visualizaciones operativas del informe.