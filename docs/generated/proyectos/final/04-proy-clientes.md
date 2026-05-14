---

## Visual: Lista de clientes y proyectos (detalle por cliente)
- **Tipo:** visual (tabla/matriz de detalle)
- **Qué muestra:** Relación entre clientes, plantas y proyectos con indicadores operativos asociados: responsable del proyecto, ingresos por proyecto, gastos por proyecto y horas trabajadas.
- **Funcionalidad:** Permite explorar, a nivel de cliente y proyecto, quién es el empleado responsable, los importes de ingresos y gastos por proyecto y el total de horas trabajadas. Sirve para identificar proyectos por cliente con su carga de trabajo y rendimiento económico.

### Cálculo o lógica de la medida
- **Qué expresa:** *Ingresos por proyecto*, *Gastos por proyecto* y *Horas trabajadas totales* por combinación cliente–proyecto.
- **Lógica:**
  1. Agregación por proyecto de los importes de ingresos y gastos registrados en los datos del proyecto.
  2. Suma acumulada de horas trabajadas asociadas a cada proyecto.
  3. La tabla muestra las filas por cliente y proyecto, presentando las columnas con los totales agregados mencionados.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes disponibles en el modelo.
- **Funcionalidad:** Filtra el resto de visualizaciones del informe al seleccionar uno o varios clientes, permitiendo análisis focalizados por cliente.

---

## Visual: Distribución por tipo de proyecto
- **Tipo:** gráfico (distribución / segmentación por categoría)
- **Qué muestra:** Reparto de proyectos según su tipo (por ejemplo: implantación, mantenimiento, consultoría).
- **Funcionalidad:** Facilita la comparación de volumen de proyectos por categoría y la identificación de los tipos de proyecto más frecuentes o con mayor impacto. Puede actuar como filtro interactivo sobre otras visualizaciones.

---

## Visual: Selector de proyecto (descripción)
- **Tipo:** selector / lista
- **Qué muestra:** Descripciones de los proyectos disponibles.
- **Funcionalidad:** Permite filtrar datos por proyecto específico para ver sus métricas asociadas (ingresos, gastos, horas, responsables).

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario del modelo.
- **Funcionalidad:** Filtra las visualizaciones por año fiscal o analítico seleccionado, facilitando comparativas temporales y análisis anuales.

---

## Visual: Facturación e ingresos por cliente
- **Tipo:** visual (tabla o matriz con columnas monetarias)
- **Qué muestra:** Desglose de facturación e ingresos por cliente, agrupado por tipo de facturación o línea de negocio: facturación por material, mano de obra, despacho, textil, y totales de facturación e ingresos.
- **Funcionalidad:** Permite comparar los diferentes componentes de la facturación por cliente y analizar la composición de los ingresos para cada cliente.

### Cálculo o lógica de la medida
- **Qué expresa:** Componentes de facturación (material, mano de obra, despacho, textil) y total de ingresos por cliente.
- **Lógica:**
  1. Sumar los importes facturados por categoría (material, mano de obra, despacho, textil) por cliente.
  2. Sumar las facturas de cliente registradas para obtener el total de facturación por cliente.
  3. Calcular el total de ingresos como la agregación de las diferentes partidas de ingreso por proyecto/cliente.

---

## Visual: Selector de empleado
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de empleados implicados en proyectos.
- **Funcionalidad:** Filtra el informe para analizar proyectos, horas, ingresos y gastos relacionados con uno o varios empleados específicos.

---

## Visual: Gastos y facturas de proveedores por cliente
- **Tipo:** visual (tabla o matriz)
- **Qué muestra:** Desglose de costes y facturas de proveedor asociados a cada cliente: facturación de proveedores y gastos por partida (material, mano de obra subcontratada, despacho, textil) y totales de gastos.
- **Funcionalidad:** Permite analizar la estructura de costes externos vinculados a los proyectos de cada cliente y contrastar facturación a cliente frente a costes de proveedor para estudiar márgenes por cliente.

### Cálculo o lógica de la medida
- **Qué expresa:** Costes desglosados por tipo y total de gastos asociados a cada cliente.
- **Lógica:**
  1. Agregación de importes de facturas de proveedor por cliente.
  2. Suma de los gastos por categoría (material, mano de obra subcontratada, despacho, textil) ligados a los proyectos del cliente.
  3. Cálculo del total de gastos como suma de las categorías anteriores para facilitar comparativas con ingresos.

---

## Visual: Selector de mes (nombre)
- **Tipo:** selector / gráfico temporal (slicer por mes)
- **Qué muestra:** Nombres de los meses del calendario fiscal/analítico.
- **Funcionalidad:** Permite filtrar por mes o establecer la dimensión temporal en otras visualizaciones (tendencias mensuales, comparativas mes a mes).

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas o entidades legales disponibles en el modelo.
- **Funcionalidad:** Filtra las visualizaciones por empresa para análisis por entidad (útil en grupos con múltiples empresas dentro del mismo modelo).

---