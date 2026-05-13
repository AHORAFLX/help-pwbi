### Propósito de la página
Panel destinado al análisis de proveedores y su actividad de compras. Permite filtrar proveedores, comparar valores de compras entre años, identificar proveedores top por importe o por cantidad, y analizar métricas medias de compra (en unidades y en importe) tanto actuales como del periodo anterior. Incluye selectores contextuales (empresa, almacén, empleado, mes, año) y estados de línea/cabecera para depurar el universo de análisis.

---

### Visual: Selector de proveedor (lista de proveedores)
- **Tipo:** selector (slicer) / lista
- **Qué muestra:** Listado de proveedores disponibles en el modelo para filtrar el resto de visualizaciones de la página.
- **Funcionalidad:** Permite seleccionar uno o varios proveedores para limitar el análisis a dichos proveedores. Es la entrada principal para realizar análisis por proveedor.

---

### Visual: Top N proveedores por importe de compras
- **Tipo:** gráfico / tabla con Top N
- **Qué muestra:** Los proveedores ordenados por importe de compras del periodo, mostrando los principales proveedores que concentran el gasto.
- **Funcionalidad:** Identificar rápidamente los proveedores que representan el mayor volumen de gasto. Normalmente interactúa con el selector de Top N para ajustar cuántos proveedores se muestran.

### Cálculo o lógica de la medida
- **Qué expresa:** Total del importe de compras en el periodo seleccionado.
- **Lógica:**
  - Suma del importe de líneas de compra filtradas por contexto temporal y por filtros aplicados (proveedor, empresa, almacén, estado).
  - Ordena proveedores por dicho importe y devuelve los primeros N según el parámetro Top N.

---

### Visual: Top N proveedores por cantidad (unidades)
- **Tipo:** gráfico / tabla con Top N
- **Qué muestra:** Los proveedores ordenados por la cantidad (unidades) suministradas o compradas, destacando aquellos con mayor volumen físico.
- **Funcionalidad:** Permite ver qué proveedores suministran mayor volumen, útil para logística y gestión de stock, y para comparar con el Top N por importe.

### Cálculo o lógica de la medida
- **Qué expresa:** Total de unidades compradas a cada proveedor en el periodo seleccionado.
- **Lógica:**
  - Suma de cantidades de líneas de compra filtradas por contexto.
  - Ordena proveedores por la suma de unidades y devuelve los primeros N según el parámetro Top N.

---

### Visual: Empleado (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empleados vinculados a las compras (responsables, compradores).
- **Funcionalidad:** Filtrar el análisis por empleado responsable de la compra para evaluar desempeño o hábitos de aprovisionamiento por persona.

---

### Visual: Empresa (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de empresas o entidades legales dentro del grupo que están relacionadas con las compras.
- **Funcionalidad:** Permite segmentar los datos por empresa para comparar comportamientos entre entidades o para aislar la información de una compañía concreta.

---

### Visual: Almacén (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de almacenes donde se registran las recepciones o destinos de las compras.
- **Funcionalidad:** Filtrar la información por almacén para analizar compras por ubicación logística.

---

### Visual: Artículo (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Catálogo de artículos incluidos en las líneas de compra.
- **Funcionalidad:** Permite centrar el análisis en uno o varios artículos para ver proveedores asociados y comportamiento de compra por artículo.

---

### Visual: Familia de artículo vs Artículo (tabla o matriz)
- **Tipo:** gráfico / tabla (jerarquía)
- **Qué muestra:** Relación jerárquica entre la familia de primer nivel y los artículos; permite ver artículos agrupados por su familia.
- **Funcionalidad:** Navegar por la estructura de producto para identificar qué familias concentran compra y qué artículos específicos contribuyen. Probablemente usa la selección mínima de proveedor para mantener coherencia cuando se cruza con el filtro de proveedor.

---

### Visual: Contador de artículos por proveedor
- **Tipo:** KPI / tarjeta / medida agregada
- **Qué muestra:** Cuenta de artículos distintos asociados al proveedor (número de referencias suministradas por proveedor).
- **Funcionalidad:** Indicar el grado de diversidad de referencias suministradas por cada proveedor; utilizable para análisis de dependencia o cobertura de surtido.

### Cálculo o lógica de la medida
- **Qué expresa:** Número de artículos únicos comprados a un proveedor en el periodo y contexto seleccionado.
- **Lógica:**
  - Cuenta no nula de identificadores de artículo en las líneas de compra filtradas por proveedor y contexto.
  - Respeta los filtros aplicados en la página (empresa, almacén, periodo, estados).

---

### Visual: Estado de línea (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados posibles de las líneas de compra (por ejemplo: pendiente, recibido, cancelado).
- **Funcionalidad:** Filtrar las visualizaciones por estado de línea para analizar sólo las líneas en el estado de interés (p. ej. sólo recibidas o sólo pendientes).

---

### Visual: Estado de cabecera (selector)
- **Tipo:** selector (slicer)
- **Qué muestra:** Estados de la cabecera de la compra (por ejemplo: borrador, confirmado, contabilizado).
- **Funcionalidad:** Acotar el análisis a compras en estados específicos, útil para distinguir entre compras procesadas y transacciones en gestión.

---

### Visual: Comparativa mensual de compras — Año actual vs Año anterior
- **Tipo:** gráfico (líneas o columnas temporales)
- **Qué muestra:** Evolución mensual del importe de compras del año actual frente al año anterior.
- **Funcionalidad:** Detectar tendencias estacionales, picos o descensos mes a mes y comparar rendimiento del periodo en curso con el mismo periodo del año anterior.

### Cálculo o lógica de la medida
- **Qué expresa:** Importe mensual de compras para el año en curso y para el año anterior.
- **Lógica:**
  - Agregación mensual del importe de compras para el año seleccionado (YTD o completo según filtro).
  - Medida paralela que calcula el mismo agregado desplazado un año atrás (comparación interanual).
  - El gráfico muestra ambos series para facilitar la comparación directa.

---

### Visual: Selector de mes (nombre del mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de meses por su nombre para filtrar periodo mensual.
- **Funcionalidad:** Permite seleccionar un mes específico para centrar el análisis o comparar meses concretos entre años.

---

### Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de años disponibles en el calendario.
- **Funcionalidad:** Cambiar el contexto temporal del resto de visualizaciones; al seleccionar un año se actualizan métricas como importe total y medias por periodo.

---

### Visual: Indicador YTD (Año hasta la fecha)
- **Tipo:** KPI / tarjeta
- **Qué muestra:** Valor acumulado de compras desde inicio de año hasta la fecha seleccionada o actual.
- **Funcionalidad:** Permite evaluar el comportamiento acumulado del año para compararlo con objetivos o con el mismo periodo del año anterior.

### Cálculo o lógica de la medida
- **Qué expresa:** Suma acumulada de compras desde 1 de enero hasta la fecha activa en el filtro.
- **Lógica:**
  - Suma del importe de compras filtradas por fecha dentro del rango de inicio de año hasta la fecha seleccionada.
  - Respeta filtros adicionales (proveedor, empresa, estado, etc.).

---

### Visual: Media de compra por proveedor (unidades) — periodo actual
- **Tipo:** KPI / tarjeta / medida agregada
- **Qué muestra:** Media de unidades por línea o por pedido para cada proveedor en el periodo actual.
- **Funcionalidad:** Evalúa el tamaño medio de las compras en unidades a cada proveedor, útil para políticas de pedido y negociación.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de unidades por transacción o por línea para el proveedor en el contexto seleccionado.
- **Lógica:**
  - Agrega la suma de unidades y la divide entre el número de transacciones o líneas (según definición del negocio).
  - Se calcula para el periodo actual o rango temporal seleccionado.

---

### Visual: Media de compra por proveedor (unidades) — periodo anterior
- **Tipo:** KPI / tarjeta / medida agregada
- **Qué muestra:** Media de unidades por proveedor en el periodo equivalente anterior (por ejemplo, año anterior).
- **Funcionalidad:** Comparar la media actual con la media del periodo anterior para detectar variaciones en tamaño de pedidos.

---

### Visual: Media de compra por proveedor (importe) — periodo actual
- **Tipo:** KPI / tarjeta / medida agregada
- **Qué muestra:** Importe medio por pedido o por línea a cada proveedor en el periodo actual.
- **Funcionalidad:** Ayuda a evaluar el valor medio de las compras al proveedor para análisis de coste y negociación.

### Cálculo o lógica de la medida
- **Qué expresa:** Promedio de importe por transacción o por línea para el proveedor en el contexto seleccionado.
- **Lógica:**
  - Suma del importe de las compras dividida entre el número de transacciones o líneas relevantes.
  - Se presenta para el periodo activo en los filtros (año, mes, YTD).

---

### Visual: Media de compra por proveedor (importe) — periodo anterior
- **Tipo:** KPI / tarjeta / medida agregada
- **Qué muestra:** Importe medio por proveedor en el periodo anterior equivalente.
- **Funcionalidad:** Permite comparar la evolución del importe medio por proveedor entre periodos y detectar incrementos o reducciones.

---

### Visual: Minimizador / control de selección de proveedor en contexto de artículo
- **Tipo:** visual auxiliar (control de relación)
- **Qué muestra:** Mecanismo que define la selección mínima de proveedor cuando se visualiza por familia/artículo.
- **Funcionalidad:** Garantiza coherencia en tablas jerárquicas al obligar a una selección o al consolidar la relación proveedor-artículo para mostrar datos agregados correctamente.

---

Notas de uso general
- Los selectores de empresa, empleado, almacén, mes y año afectan a todas las visualizaciones de la página y se deben usar para acotar el universo.
- Los indicadores de medias y las comparativas con el periodo anterior son medidas derivadas que siempre respetan los filtros aplicados en la página (proveedor, estados, empresa, almacén y periodo).
- Los Top N (por importe o por cantidad) funcionan con un parámetro de número de elementos a mostrar; al interactuar con otros filtros, el ranking se recalcula automáticamente.