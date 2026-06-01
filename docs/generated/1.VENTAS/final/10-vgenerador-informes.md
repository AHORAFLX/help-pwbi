## V.GENERADOR INFORMES — Generador de informes (Autoservicio BI)

Esta página es una herramienta de autoservicio que permite diseñar y montar dinámicamente consultas y tablas de datos en tiempo real. El usuario construye la estructura del informe mediante selectores de dimensiones y medidas y puede alternar la representación visual del conjunto de datos entre varios tipos de gráfico. La página reconstruye la visualización principal de forma inmediata al cambiar la selección, ofreciendo exploración interactiva y generación ad hoc de tablas y gráficos.

---

## Visual: Selectores laterales — Dimensiones (filas/agrupaciones)
- **Tipo:** Selector (slicer) multifunción  
- **Qué muestra:** Lista de dimensiones disponibles para agrupar los datos como filas en la tabla (por ejemplo: Cliente, Artículo, Planta, Familia de artículo, Representante).  
- **Funcionalidad:**  
  - Permite marcar una o varias dimensiones que se usarán como niveles de filas o agrupaciones en la matriz principal.  
  - Cada selección de dimensión modifica la estructura de filas de la tabla, creando combinaciones cruzadas cuando se seleccionan varias dimensiones.  
  - Soporta selección múltiple para análisis por jerarquía o por combinaciones de atributos.  
  - Actúa como filtro implícito: al seleccionar dimensiones concretas también se limita el ámbito de los datos mostrados en las visualizaciones dependientes.

### Cálculo o lógica del selector de dimensiones
- **Qué expresa:** Define la granularidad y el eje de filas del conjunto de datos.  
- **Lógica:**  
  1. El usuario marca una o varias dimensiones.  
  2. El generador construye las claves de fila combinando las dimensiones seleccionadas en el orden visual o predeterminado.  
  3. Para cada combinación de valores de dimensión se calcula el conjunto de medidas seleccionadas.  
  4. La matriz principal se actualiza inmediatamente con las nuevas filas y totales correspondientes.

---

## Visual: Selectores laterales — Medidas (columnas/KPIs)
- **Tipo:** Selector (slicer) de métricas  
- **Qué muestra:** Catálogo de métricas y KPIs disponibles para visualizar como columnas (por ejemplo: Importe facturado, Unidades vendidas, Coste momentáneo, Margen, Rentabilidad).  
- **Funcionalidad:**  
  - Permite seleccionar una o varias medidas que se calcularán y presentarán como columnas de la matriz o como valores en los gráficos.  
  - Al cambiar la selección, las columnas de la tabla se reconfiguran al instante mostrando las métricas elegidas.  
  - Soporta distintas agregaciones (suma, promedio u otras) según la configuración global o la lógica interna del informe.  
  - Las medidas se calculan en el contexto de las dimensiones seleccionadas y de los filtros activos.

### Cálculo o lógica de las medidas (comportamiento funcional)
- **Qué expresa:** Calculan los valores numéricos (totales o agregados) para cada combinación de dimensiones seleccionadas.  
- **Lógica:**  
  1. Se identifica la lista de medidas seleccionadas por el usuario.  
  2. Para cada fila (combinación de dimensiones) se aplica la agregación correspondiente sobre la base de datos subyacente.  
  3. Si existen filtros adicionales aplicados, las medidas se evalúan en ese contexto filtrado.  
  4. Los resultados se muestran como columnas en la matriz o como series/valores en el gráfico seleccionado.  
  5. Si no hay medidas seleccionadas, la matriz muestra solo estructura de filas y totales vacíos o por defecto.

---

## Visual: Matriz principal — Tabla dinámica generada
- **Tipo:** Matriz / tabla dinámica  
- **Qué muestra:** Estructura tabular con las dimensiones seleccionadas como filas y las medidas seleccionadas como columnas; incluye totales y subtotales según configuración.  
- **Funcionalidad:**  
  - Presenta el resultado agregado y cruzado de las dimensiones y medidas elegidas por el usuario.  
  - Se reconstruye y monta de manera inmediata al cambiar cualquier selector lateral (dimensiones o medidas).  
  - Permite ordenar por columnas, visualizar totales y, en la configuración habitual, desplegar jerarquías (expandir/contraer).  
  - Es la vista base para alternar a otras representaciones visuales mediante el selector superior, manteniendo el mismo conjunto de datos y agregaciones.

### Cálculo o lógica de la matriz
- **Qué expresa:** Muestra la tabla resultado del cruce entre dimensiones y medidas en el contexto de filtros aplicados.  
- **Lógica:**  
  1. Recibe la lista de dimensiones y medidas seleccionadas.  
  2. Genera todas las combinaciones de valores de las dimensiones (niveles de fila).  
  3. Para cada combinación aplica las agregaciones de las medidas y calcula subtotales y totales.  
  4. Renderiza la matriz con la estructura solicitada y habilita opciones de ordenación y paginación si procede.  
  5. Mantiene coherencia con otros elementos interactivos (resalta filas seleccionadas, exportación, etc.).

---

## Visual: Selector Visual Superior — Tipo de gráfico (cambio de representación)
- **Tipo:** Selector de visualización / botón de alternancia  
- **Qué muestra:** Opciones para cambiar la presentación del conjunto de datos generado entre múltiples formatos: gráfico de tarta, matriz, gráfico de barras y otros tipos gráficos interactivos.  
- **Funcionalidad:**  
  - Alterna instantáneamente la representación visual del conjunto de datos actualmente configurado por los selectores laterales.  
  - Mantiene la selección de dimensiones y medidas; adapta la visualización al formato elegido (por ejemplo, transformar columnas de la matriz en series de un gráfico de barras).  
  - Para gráficos de distribución (por ejemplo, tarta) presenta la participación porcentual de la(s) dimensión(es) y medida(s) seleccionadas; para gráficos comparativos (barras) muestra comparaciones directas por categorías.  
  - Preserva filtros y contexto; cambia únicamente la forma de visualización, no la lógica de cálculo de las medidas.

### Lógica de adaptación entre tipos de gráfico
- **Qué expresa:** Traduce la tabla generada a la estructura requerida por el tipo de gráfico seleccionado.  
- **Lógica:**  
  1. Se toma el conjunto de filas y columnas resultante de las selecciones.  
  2. Se mapea:  
     - Para gráficas de barras: cada categoría (fila o dimensión primaria) se transforma en una barra con una o varias series (medidas).  
     - Para gráficos de tarta: se utiliza una dimensión (o la agregación principal) y una medida para calcular porcentajes y porciones.  
     - Para matriz: se muestra la estructura tabular original.  
  3. Si el tipo de gráfico requiere una sola dimensión y el usuario ha seleccionado varias, la visualización prioriza la dimensión principal o solicita al usuario reducir la selección según la implementación.  
  4. Se actualiza la visualización sin recalcular las medidas más allá de las agregaciones ya aplicadas.

---

## Visual: Barra superior y opciones avanzadas (formatos y exportación)
- **Tipo:** Barra de herramientas / controles contextuales  
- **Qué muestra:** Controles para elegir tipos de gráfico adicionales, opciones de ordenación, formato y exportación de datos.  
- **Funcionalidad:**  
  - Permite seleccionar tipos de visualización adicionales y opciones de formato (leyendas, etiquetas, colores).  
  - Incluye acciones como exportar la matriz a Excel/CSV, copiar datos o abrir la vista de detalle.  
  - Ofrece opciones de ordenación y configuración de totales/subtotales, así como ajustes de agregación si están habilitados.

---

## Comportamiento dinámico y flujo de uso recomendado
- **Tipo:** Descripción funcional del flujo (no es una visual concreta)  
- **Qué muestra:** Secuencia de acciones y resultados esperados al usar la herramienta.  
- **Funcionalidad:**  
  - Flujo típico: 1) seleccionar una o varias dimensiones, 2) seleccionar una o varias medidas, 3) alternar el tipo de gráfico deseado, 4) ajustar formato y exportar si procede.  
  - La página responde en tiempo real: cualquier cambio en selectores laterales provoca la reconstrucción inmediata de la matriz o del gráfico activo.  
  - Permite exploración ad hoc sin necesidad de diseñar consultas ni crear nuevas páginas, facilitando análisis puntuales y generación de tablas personalizadas.

### Lógica de reconstrucción dinámica
- **Qué expresa:** Mecanismo por el que la interfaz actualiza la visualización principal al cambiar parámetros.  
- **Lógica:**  
  1. Captura de eventos de cambio en selectores de dimensiones o medidas.  
  2. Recalculo de combinaciones de filas y agregaciones de medidas en el contexto de filtros activos.  
  3. Reempaquetado de los datos en la estructura requerida por el tipo de visualización seleccionado.  
  4. Renderizado inmediato de la nueva visualización con mantenimiento de interacción (ordenación, drill, exportación).

---

## Notas técnicas y consideraciones
- No se requieren conocimientos de scripting para construir informes: la estructura y los cálculos se generan automáticamente a partir de las selecciones del usuario.  
- Las medidas se calculan en el contexto de filtros y dimensiones seleccionadas; la precisión y tipo de agregación dependen de la definición operativa de cada métrica (suma, promedio, etc.).  
- Al alternar a gráficos que requieren una sola dimensión (por ejemplo, tarta), la interfaz prioriza la dimensión principal o solicita ajustar la selección para garantizar la representación correcta.  
- La herramienta está diseñada para ofrecer exploración rápida: el rendimiento y la capacidad de interacción dependen del volumen de datos y de las capacidades del origen de datos subyacente.