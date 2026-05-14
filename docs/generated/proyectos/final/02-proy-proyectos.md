## Visual: Selector de empresa
- **Tipo:** *Selector (slicer)*
- **Qué muestra:** Lista de las empresas disponibles en el sistema para filtrar el informe.
- **Funcionalidad:** Permite filtrar todas las visualizaciones de la página por la compañía seleccionada. Es útil para aislar proyectos, ingresos y gastos por entidad legal o unidad de negocio.

---

## Visual: Selector de tipo de proyecto
- **Tipo:** *Selector (slicer)*
- **Qué muestra:** Tipos o categorías de proyecto (por ejemplo, desarrollo, consultoría, mantenimiento).
- **Funcionalidad:** Filtra la vista por la naturaleza del proyecto para comparar métricas financieras y operativas por tipo. Facilita análisis por cartera de proyectos homogéneos.

---

## Visual: Selector de cliente
- **Tipo:** *Selector (slicer)*
- **Qué muestra:** Clientes asociados a los proyectos.
- **Funcionalidad:** Filtra proyectos y cifras financieras por cliente, permitiendo revisar facturación, ofertas y gastos relacionados con un cliente concreto.

---

## Visual: Tabla de proyectos — resúmenes de oferta, ingresos y facturación cliente
- **Tipo:** *Tabla / matriz con KPIs financieros*
- **Qué muestra:** Para cada proyecto (identificador y descripción) presenta:
  - *Total ofertado* (presupuesto o valor de la oferta).
  - *Ingresos previstos*.
  - *Total facturado a cliente*.
  - *Desglose de facturación por categoría* (por ejemplo: material, mano de obra, desplazamientos, textil).
- **Funcionalidad:** Permite comparar, por proyecto, la evolución desde la oferta hasta la facturación real y el desglose por partidas. Se utiliza para:
  - Validar que la facturación acumulada concuerda con las ofertas e ingresos previstos.
  - Detectar desviaciones en la composición de la facturación (p. ej. exceso de material frente a mano de obra).
  - Ordenar y filtrar proyectos por magnitud de facturación o por categorías específicas.

### Cálculo o lógica de la medida
- **Qué expresa:** Agregados monetarios por proyecto que resumen oferta, ingresos y facturación, y la distribución de la facturación por categorías operativas.
- **Lógica:**
  1. Agrupar por proyecto (ID y descripción).
  2. Sumar el *importe ofertado* por proyecto para obtener el total ofertado.
  3. Sumar los *ingresos previstos* asociados al proyecto.
  4. Sumar las *facturas emitidas al cliente* para obtener la facturación total.
  5. Desglosar la facturación total por categorías (material, mano de obra, desplazamientos, textil) mediante la suma de los importes asignados a cada categoría.
  6. Mostrar columnas con los totales y permitir ordenación y filtrado dinámico.

---

## Visual: Selector de empleado
- **Tipo:** *Selector (slicer)*
- **Qué muestra:** Empleados vinculados a proyectos (p. ej. responsables, gestores).
- **Funcionalidad:** Filtra la información por empleado para analizar la cartera, facturación y gastos asociados a responsables o equipos concretos.

---

## Visual: Selector de mes (nombre del mes)
- **Tipo:** *Selector (slicer) o eje temporal*
- **Qué muestra:** Meses del año en formato nombre (enero, febrero...).
- **Funcionalidad:** Filtra las visualizaciones por mes o permite presentar series temporales con granularidad mensual. Es útil para análisis estacional o para ver la evolución mensual de facturación y gastos.

---

## Visual: Tabla de proyectos — facturas de proveedor y gastos
- **Tipo:** *Tabla / matriz con KPIs de costes*
- **Qué muestra:** Para cada proyecto (identificador y descripción) presenta:
  - *Total facturado por proveedores* (facturas recibidas).
  - *Gastos totales del proyecto*.
  - *Desglose de gastos por categoría* (gasto en material, mano de obra, desplazamientos, textil).
- **Funcionalidad:** Permite analizar el coste real por proyecto y comparar con la facturación al cliente para evaluar márgenes y rentabilidad. Facilita identificar partidas de coste que elevan el gasto (por ejemplo, material o subcontratación).

### Cálculo o lógica de la medida
- **Qué expresa:** Agregados de costes por proyecto que muestran la presión de gasto y su composición.
- **Lógica:**
  1. Agrupar por proyecto (ID y descripción).
  2. Sumar el importe de *facturas de proveedor* asociadas al proyecto.
  3. Sumar los *gastos contabilizados* en el proyecto para obtener el gasto total.
  4. Desglosar el gasto total por categorías (material, mano de obra, desplazamientos, textil) mediante la suma de importes por partida.
  5. Presentar columnas con totales y permitir ordenación y filtrado para priorizar proyectos con mayor coste o desviaciones.

---

## Visual: Título o tarjeta del proyecto seleccionado
- **Tipo:** *Visual de texto / tarjeta informativa*
- **Qué muestra:** Descripción del proyecto seleccionado (nombre o resumen).
- **Funcionalidad:** Actúa como referencia contextual para el resto de visualizaciones: al seleccionar un proyecto, esta tarjeta muestra su descripción completa para confirmar el alcance del análisis.

---

## Visual: Selector de año
- **Tipo:** *Selector (slicer)*
- **Qué muestra:** Años disponibles en el calendario de la compañía.
- **Funcionalidad:** Filtra todos los elementos de la página por año fiscal o natural, permitiendo comparar periodos anuales y limitar el análisis a ejercicios concretos.