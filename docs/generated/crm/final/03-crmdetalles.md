Descripción general
- Esta página ofrece un análisis detallado de las oportunidades de CRM por periodo, cliente, empresa, tipo, estado y responsable. Permite filtrar el universo de oportunidades por año, mes y por el criterio *Year-To-Date* (YTD), y visualizar tanto el **importe probable** como el **conteo de oportunidades ganadas** y su evolución temporal.

---

## Visual: Selector de periodo "Año hasta la fecha" (YTD)
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite activar o desactivar el modo *Year-To-Date* para limitar el análisis al periodo transcurrido del año en curso.
- **Funcionalidad:** Al activar este selector, todas las visualizaciones de la página se actualizan para mostrar sólo los datos acumulados desde el inicio del año hasta la fecha actual. Sirve para comparar rendimiento acumulado frente a periodos completos.

---

## Visual: Selector de tipo de oportunidad
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de tipos de oportunidad disponibles en el CRM (por ejemplo: nueva venta, renovación, upsell).
- **Funcionalidad:** Filtra las visualizaciones para centrarse en uno o varios tipos de oportunidad. Útil para segmentar el análisis por modelo comercial o canal de venta.

---

## Visual: Selector de periodo "Año hasta la fecha" (YTD) — auxiliar
- **Tipo:** selector (slicer)
- **Qué muestra:** Segunda instancia del control YTD, sincronizada con el resto de la página.
- **Funcionalidad:** Ofrece un punto de control adicional para activar/desactivar YTD sin cambiar el primer selector; útil en diseños donde se desea accesibilidad en distintos paneles de la página.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de clientes registrados en el CRM.
- **Funcionalidad:** Permite segmentar el informe por cliente específico o por grupos de clientes. Afecta a métricas como importe probable y número de oportunidades ganadas.

---

## Visual: Gráfico temporal de Importe probable y Operaciones ganadas (Año / Mes)
- **Tipo:** gráfico
- **Qué muestra:** Evolución mensual (desglosada por año y mes) del *importe probable* agregado y de las *operaciones ganadas*.
- **Funcionalidad:** Permite identificar tendencias temporales en valor económico potencial y en éxito comercial. Se puede filtrar por tipo de oportunidad, estado, cliente, empleado y probabilidad de éxito.
  
### Cálculo o lógica de la medida
- **Qué expresa:**  
  - *Importe probable:* suma del valor monetario asignado a las oportunidades, ponderado por su probabilidad si así se define en el modelo.  
  - *Operaciones ganadas:* conteo de oportunidades cuyo estado indica cierre exitoso.
- **Lógica:**  
  1. Agrupación por año y mes.  
  2. Agregación (suma) del importe probable para cada periodo.  
  3. Conteo de registros marcados como ganados para cada periodo.  
  4. Aplicación de filtros contextuales (cliente, empleado, tipo, estado, probabilidad).

---

## Visual: Serie mensual de oportunidades ganadas (Año / Mes)
- **Tipo:** gráfico
- **Qué muestra:** Conteo mensual de oportunidades marcadas como ganadas, por año y mes.
- **Funcionalidad:** Permite valorar la estacionalidad de cierres exitosos y comparar periodos. Se usa para analizar eficacia comercial y efectos de campañas o acciones comerciales en el tiempo.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empresas o entidades asociadas a las oportunidades.
- **Funcionalidad:** Filtra todas las visualizaciones para ver datos específicos por empresa. Es útil en entornos multiempresa o cuando se gestionan distintas unidades de negocio.

---

## Visual: Selector de mes
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de meses del calendario (nombre de mes).
- **Funcionalidad:** Permite filtrar rápidamente el análisis al mes o meses seleccionados dentro del rango temporal activo. Complementa los selectores de año y YTD.

---

## Visual: Gráfico detallado por mes y tipo/estado (Año / Mes)
- **Tipo:** gráfico
- **Qué muestra:** Desglose mensual del importe probable y del conteo de oportunidades, con capacidad de segmentación por *tipo de oportunidad* y *estado*.
- **Funcionalidad:** Sirve para comparar el comportamiento por tipo o estado dentro de cada mes. Ideal para detectar qué tipos generan más valor probable o qué estados concentran más cierres.

### Cálculo o lógica de la medida
- **Qué expresa:** Agregaciones por periodo y por dimensión (tipo/estado): suma del importe probable y conteo de oportunidades ganadas.
- **Lógica:**  
  1. Filtrado por año y mes seleccionados.  
  2. Segmentación por tipo y estado.  
  3. Cómputo de sumatorio de importe probable y conteo de oportunidades ganadas por segmento.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de años del calendario disponibles en el modelo.
- **Funcionalidad:** Cambia el contexto temporal de la página para comparar años completos o seleccionar un año concreto sobre el que realizar el análisis.

---