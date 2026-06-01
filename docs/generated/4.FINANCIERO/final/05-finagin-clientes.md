## Página: FIN.AGIN CLIENTES

Esta página presenta un conjunto de indicadores y tablas orientadas al análisis financiero y de cartera de clientes. Las visualizaciones combinan magnitudes de balance y cuenta de resultados con información detallada de la cartera (importe pendiente, vencimientos y clasificación de créditos) y selectores temporales y organizativos para segmentar el análisis.

---

## Visual: Resultado antes de impuestos
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor del resultado antes de impuestos para el periodo seleccionado.
- **Funcionalidad:** Permite evaluar la rentabilidad previa a impuestos en el periodo filtrado; sirve como referencia para comparar con el resultado neto o con periodos anteriores.

---

## Visual: Activo no corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total del activo no corriente (activos a largo plazo) para el periodo o balance seleccionado.
- **Funcionalidad:** Indicador del peso de los activos a largo plazo en el balance; útil para análisis de estructura patrimonial y comparativas temporales.

---

## Visual: Pendiente no vencido (componente financiero)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe agregado de la cartera pendiente que aún no ha vencido.
- **Funcionalidad:** Permite cuantificar la exposición de la cartera de clientes con vencimientos futuros y determinar el flujo esperado a corto plazo.

---

## Visual: Ingresos de explotación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de ingresos operativos en el periodo seleccionado.
- **Funcionalidad:** Medida de la actividad principal de la empresa; base para analizar margen operativo junto con gastos de explotación.

---

## Visual: Impuestos y beneficios
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe asociado a impuestos y beneficios (gasto de impuestos / beneficios) en el periodo.
- **Funcionalidad:** Permite visualizar el impacto fiscal sobre los resultados y calcular resultados netos tras impuestos.

---

## Visual: Otros resultados
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de resultados no recurrentes o clasificados como “otros”.
- **Funcionalidad:** Aísla efectos extraordinarios o no operativos que afectan al resultado global.

---

## Visual: Deudas a largo plazo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma de las deudas o pasivos a largo plazo.
- **Funcionalidad:** Indicador del apalancamiento a largo plazo y del riesgo financiero estructural.

---

## Visual: Selector mes (Nombre del mes)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Meses del calendario para filtrar el resto de visualizaciones.
- **Funcionalidad:** Permite acotar el análisis a un mes específico o seleccionar varios meses para comparativas temporales.

---

## Visual: Variación de provisiones
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Cambio en el importe de provisiones en el periodo seleccionado.
- **Funcionalidad:** Mide aumentos o disminuciones en provisiones para riesgos y pérdidas, relevante para evaluar conservadurismo contable.

---

## Visual: Otros gastos de explotación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de gastos operativos clasificados como “otros gastos de explotación”.
- **Funcionalidad:** Complementa el análisis de coste operativo y ayuda a identificar partidas no habituales.

---

## Visual: Clientes (conteo/selector)
- **Tipo:** Selector (slicer) / lista
- **Qué muestra:** Listado de clientes disponibles para filtrar el informe.
- **Funcionalidad:** Permite segmentar la información por cliente individual o grupos de clientes para análisis detallado.

---

## Visual: Total activo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total del activo reflejado en el balance para el periodo seleccionado.
- **Funcionalidad:** Referencia de magnitud patrimonial usada en ratios y comparativas con pasivos y patrimonio neto.

---

## Visual: Ingresos financieros
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de ingresos financieros (rendimientos financieros) en el periodo.
- **Funcionalidad:** Permite separar resultados operativos de los financieros para analizar fuentes de ingresos.

---

## Visual: Selector trimestre
- **Tipo:** Selector (slicer)
- **Qué muestra:** Trimestres del año para filtrar datos.
- **Funcionalidad:** Facilita análisis por trimestre y comparativas estacionales.

---

## Visual: Cartera por estado de vencimiento (detalle de efecto y cliente)
- **Tipo:** Tabla/tabla detallada
- **Qué muestra:** Detalle de la cartera incluyendo estado de vencimiento, clasificación de vencimiento, cliente, fechas de vencimiento y factura, tipo y estado del efecto, identificador de factura, número de factura, y sumatorios de importes (importe total, importe a cuenta, importe pendiente).
- **Funcionalidad:** Herramienta principal para análisis de riesgo crediticio y gestión de cobros; permite inspeccionar elementwise la facturación pendiente y su antigüedad por cliente y factura; sirve para acciones de recuperación específicas.
### Cálculo o lógica de la medida
- **Qué expresa:** Los importes mostrados son agregados por línea de efecto/factura, mostrando cómo se compone el importe pendiente (importe total menos cobros a cuenta).
- **Lógica:**
  1. Filtrado por cliente, estado y fechas seleccionadas en la página.
  2. Agrupación por factura/effecto para mostrar detalles por documento.
  3. Suma de importe total, suma de cobros a cuenta y cálculo del importe pendiente por resta.

---

## Visual: Pendiente vencido (componente financiero)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe agregado de la cartera que está vencida (vencida a la fecha actual o dentro del periodo filtrado).
- **Funcionalidad:** Indica la porción de la cartera que requiere gestión inmediata de cobros; sirve para priorizar acciones comerciales y provisiones.

---

## Visual: Patrimonio neto
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total del patrimonio neto en el balance.
- **Funcionalidad:** Indicador de solvencia neta y base para cálculo de ratios de capital.

---

## Visual: Empleado (selector)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Listado de empleados para filtrar (posiblemente responsable de cliente o gestor).
- **Funcionalidad:** Filtra el informe por responsable para análisis de cartera por gestor o delegación.

---

## Visual: Pasivo no corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de pasivos a largo plazo.
- **Funcionalidad:** Complementa el análisis de estructura financiera y apalancamiento.

---

## Visual: Cliente (selector principal)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Selector de clientes redundante para filtrado directo de elementos del informe.
- **Funcionalidad:** Filtrar por cliente de forma global o en combinación con otros selectores temporales y organizativos.

---

## Visual: Resultado financiero
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado neto financiero (diferencia entre ingresos y gastos financieros) en el periodo.
- **Funcionalidad:** Evalúa el impacto de la financiación y las inversiones financieras sobre el resultado global.

---

## Visual: Subcuenta (selector)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Subcuentas contables disponibles para filtrar el balance o la cuenta de resultados.
- **Funcionalidad:** Permite aislar partidas contables específicas para análisis detallado.

---

## Visual: Identificador de balance (selector)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Identificadores de distintos balances o plantillas de balance.
- **Funcionalidad:** Cambia la perspectiva del balance mostrado (por ejemplo, diferentes informes/plantillas contables).

---

## Visual: Importe pendiente total (suma)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma total del importe pendiente de la cartera de clientes.
- **Funcionalidad:** Indicador agregado de la exposición total de la empresa respecto a cobros pendientes.

### Cálculo o lógica de la medida
- **Qué expresa:** Total acumulado de importe pendiente para las facturas/efectos en el contexto de filtros.
- **Lógica:**
  1. Agregación de los importes pendientes por documento considerando filtros de periodo, cliente y estado.
  2. Presentación como valor único en formato monetario.

---

## Visual: Empresa (selector)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Listado de empresas o sociedades dentro del alcance del informe.
- **Funcionalidad:** Filtra datos para visualizar resultados y cartera por entidad legal o unidad de negocio.

---

## Visual: Pendiente respecto al total (porcentaje)
- **Tipo:** KPI / tarjeta (porcentaje)
- **Qué muestra:** Porcentaje que representa el importe pendiente respecto al total (probablemente de ventas o del total de la cartera).
- **Funcionalidad:** Permite dimensionar la importancia relativa del importe pendiente frente a la magnitud total relevante (por ejemplo, facturación total o cartera total).
### Cálculo o lógica de la medida
- **Qué expresa:** Proporción del importe pendiente frente a la magnitud de referencia.
- **Lógica:**
  1. Numerador = Importe pendiente (filtrado).
  2. Denominador = Total relevante (por ejemplo, ventas o total de cartera).
  3. Porcentaje = Numerador / Denominador * 100.

---

## Visual: Gastos financieros
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de gastos financieros en el periodo seleccionado.
- **Funcionalidad:** Permite analizar coste de financiación y su impacto en el resultado financiero.

---

## Visual: Resultados del ejercicio
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado neto del ejercicio tras impuestos.
- **Funcionalidad:** Indicador principal de rentabilidad neta para el periodo seleccionado.

---

## Visual: Selector ejercicio (año fiscal)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Ejercicios o años fiscales disponibles.
- **Funcionalidad:** Cambia el contexto temporal del informe para análisis anual o comparativo interanual.

---

## Visual: Activo corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total del activo corriente (activos a corto plazo).
- **Funcionalidad:** Indica liquidez operativa y recursos disponibles a corto plazo.

---

## Visual: Ventas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe de ventas para el periodo seleccionado.
- **Funcionalidad:** Referencia para análisis de facturación y base para calcular ratios de morosidad sobre ventas.

---

## Visual: Total patrimonio neto y pasivo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Suma del patrimonio neto más pasivos (total de financiación de la empresa).
- **Funcionalidad:** Verificación del equilibrio contable y referencia para análisis estructural.

---

## Visual: Pasivo corriente
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de pasivos a corto plazo.
- **Funcionalidad:** Indicador de obligaciones a corto plazo que deben cubrirse con activo corriente o tesorería.

---

## Visual: Resultado de operaciones continuadas
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado correspondiente a las operaciones continuadas de la compañía.
- **Funcionalidad:** Diferencia entre resultados recurrentes y no recurrentes; útil para análisis de sostenibilidad de resultados.

---

## Visual: Disponible (liquidez inmediata)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Disponible en tesorería u otros activos líquidos equivalentes.
- **Funcionalidad:** Indica la liquidez inmediata para hacer frente a pagos urgentes.

---

## Visual: Pendiente vencido del total (porcentaje)
- **Tipo:** KPI / tarjeta (porcentaje)
- **Qué muestra:** Porcentaje del importe vencido respecto al total del importe pendiente o del total de cartera.
- **Funcionalidad:** Mide la severidad del vencimiento en la cartera y ayuda a priorizar la gestión de cobros.
### Cálculo o lógica de la medida
- **Qué expresa:** Grado de mora de la cartera en términos relativos.
- **Lógica:**
  1. Numerador = Importe pendiente vencido.
  2. Denominador = Importe pendiente total (o referencia definida).
  3. Resultado = Numerador / Denominador * 100.

---

## Visual: Tesorería
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Saldo de tesorería o recursos líquidos disponibles.
- **Funcionalidad:** Indicador clave para la gestión de caja y planificación de pagos.

---

## Visual: Resultado de explotación
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Resultado operativo (EBIT / resultado de explotación) del periodo.
- **Funcionalidad:** Medida de la rentabilidad operativa antes de elementos financieros y fiscales.

---

## Visual: Deudas a corto plazo
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de deudas con vencimiento a corto plazo.
- **Funcionalidad:** Determina obligaciones inmediatas y necesidades de financiación a corto plazo.

---

## Visual: Amortizaciones
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de amortizaciones aplicadas en el periodo.
- **Funcionalidad:** Refleja coste contable por depreciación y su impacto en el resultado operativo.

---

## Visual: Compras
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe de compras en el periodo seleccionado.
- **Funcionalidad:** Utilizado para controlar gasto en aprovisionamientos y analizar margen bruto.

---

## Visual: Existencias
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor de existencias/stock reflejado en el balance.
- **Funcionalidad:** Indicador de inversión en inventario y posible área para optimización de capital circulante.

---

## Visual: Selector cuenta de resultados (IdBalance)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Identificadores de diferentes vistas o cuentas de resultados.
- **Funcionalidad:** Permite cambiar la vista de la cuenta de resultados para mostrar diferentes agrupaciones o niveles de detalle.

---

## Visual: Top clientes por pendiente (cliente vs pendiente)
- **Tipo:** Gráfico de barras / tabla agregada
- **Qué muestra:** Importe pendiente total desglosado por cliente, incluyendo segregación por pendiente no vencido y pendiente vencido.
- **Funcionalidad:** Identifica clientes con mayor exposición pendiente y compara su situación entre vencido y no vencido para priorización de acciones comerciales.
### Cálculo o lógica de la medida
- **Qué expresa:** Ranking de clientes por importe pendiente y desglose por estado de vencimiento.
- **Lógica:**
  1. Agrupación por cliente.
  2. Cálculo de importes pendientes totales, vencidos y no vencidos.
  3. Orden descendente por importe pendiente para identificar concentraciones.

---

## Visual: Selector año (Calendario.Año)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Años disponibles en el calendario del modelo.
- **Funcionalidad:** Filtra todo el informe por año fiscal o calendario seleccionado para comparativas anuales.

---

## Visual: Gastos de personal
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Total de gastos de personal en el periodo.
- **Funcionalidad:** Componente clave para analizar coste laboral y su proporción sobre ventas u otros agregados.

---

## Visual: Proveedores (conteo/selector)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Listado de proveedores para filtrar información financiera relacionada.
- **Funcionalidad:** Permite analizar pasivos y compras por proveedor o unidad de suministro.

---

## Visual: Pendiente no vencido (componente combinado)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Cantidad de importe pendiente que no ha vencido, como indicador separado del vencido.
- **Funcionalidad:** Complementa la vista del riesgo de cartera mostrando la parte todavía dentro del periodo contractual.

---

## Visual: Centros de coste (descripción)
- **Tipo:** Selector (slicer)
- **Qué muestra:** Descripciones de centros de coste para filtrar por unidad organizativa.
- **Funcionalidad:** Permite analizar resultados y cartera por centro de coste o unidad de negocio.

---

## Visual: Incobrables
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Importe clasificado como incobrable o provisionado como pérdida.
- **Funcionalidad:** Mide la pérdida efectiva por clientes no recuperables y ayuda a calcular la tasa de morosidad neta.

---

Nota: Todas las tarjetas y KPIs responden a los selectores temporales y organizativos presentes en la página (año, trimestre, mes, empresa, cliente, ejercicio, centro de coste, etc.), lo que permite segmentar el análisis de forma coherente.