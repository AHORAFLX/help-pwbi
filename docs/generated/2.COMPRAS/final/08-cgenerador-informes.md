## Página: C.GENERADOR INFORMES

Esta página es una herramienta de autoservicio BI destinada a diseñar y montar consultas y tablas dinámicas en tiempo real. Permite a los usuarios componer una vista analítica cruzando *dimensiones* y *métricas* a voluntad, y alternar inmediatamente la representación visual del conjunto de datos resultante. La experiencia está diseñada para que el usuario construya, explore y exporte reports sin intervención del departamento técnico.

---

## Visual: Selectores laterales — Dimensiones (filas/agrupaciones)

- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de dimensiones disponibles que el usuario puede marcar para definir las filas o agrupaciones de la tabla (por ejemplo: Cliente, Artículo, Planta, Familia, Representante).
- **Funcionalidad:** Permite añadir una o varias dimensiones al diseño de la tabla. Cada dimensión marcada se incorpora como nivel de agrupación en la matriz principal, determinando la granularidad del análisis y el desglose de las métricas seleccionadas.

### Comportamiento técnico y de uso
- Al marcar una dimensión, la matriz principal se reconstruye inmediatamente insertando esa dimensión como nuevo nivel de fila o agrupación.
- Al desmarcar una dimensión, se elimina el nivel de agrupación correspondiente y las métricas se re-agregan según la nueva estructura.
- La combinación de varias dimensiones genera una jerarquía de filas en el orden en que se aplican las selecciones; el orden de selección define la disposición de los niveles de agrupación.

---

## Visual: Selectores laterales — Medidas (columnas/KPIs)

- **Tipo:** selector (slicer)
- **Qué muestra:** Conjunto de KPIs y métricas numéricas disponibles (por ejemplo: importe facturado, unidades vendidas, coste, margen, rentabilidad).
- **Funcionalidad:** Determina qué columnas numéricas aparecen en la matriz principal. Cada medida seleccionada se calcula y se presenta como columna independiente, con agregación por las dimensiones seleccionadas.

### Cálculo o lógica de la medida
- **Qué expresa:** Cada elemento seleccionado representa una métrica agregada sobre el conjunto de datos filtrado y agrupado por las dimensiones elegidas.
- **Lógica:**
  1. Se aplica el conjunto actual de filtros (segmentaciones, periodo, etc.).
  2. Se agrupa por las dimensiones seleccionadas en el panel de dimensiones.
  3. Para cada grupo se calcula la agregación correspondiente de la métrica (p. ej., sumas para importes y unidades, medias o porcentajes si la métrica está definida así).
  4. El resultado se muestra como columna en la matriz; si se seleccionan varias métricas, cada una genera una columna independiente.

---

## Visual: Matriz principal generada dinámicamente — Tabla cruzada adaptativa

- **Tipo:** matriz (table / matrix)
- **Qué muestra:** Tabla cruzada que combina las dimensiones seleccionadas como filas y las medidas seleccionadas como columnas, con valores agregados por celda. Incluye totales y subtotales según la jerarquía de dimensiones.
- **Funcionalidad:** Es el núcleo del generador: presenta en tiempo real la estructura y los resultados de la consulta construida por el usuario. Sirve tanto para análisis exploratorio (drill down/agrupación) como para exportación de datos.

### Cálculo o lógica de la reconstrucción dinámica
- **Qué expresa:** La matriz refleja la intersección entre las dimensiones que actúan como agrupaciones y las métricas que se desean analizar.
- **Lógica:**
  1. Se recogen las dimensiones marcadas en el selector de dimensiones, en el orden establecido por el usuario.
  2. Se recogen las medidas marcadas en el selector de medidas.
  3. Se aplica el conjunto actual de filtros globales (fecha, selección de entidad, etc.).
  4. Se ejecuta la agregación de cada métrica por cada combinación de valores de las dimensiones (niveles de la jerarquía).
  5. Se calculan totales y subtotales a nivel de cada nivel jerárquico.
  6. La tabla se renderiza con la estructura resultante; cambios en selectores provocan la recomposición inmediata de la matriz.

### Funcionalidades adicionales habituales (implícitas en el comportamiento)
- Ordenación por columnas numéricas y por campos de dimensión.
- Posibilidad de expandir/contraer niveles jerárquicos según la jerarquía de dimensiones.
- Exportación de los datos mostrados (por ejemplo a Excel o CSV) manteniendo la estructura de agrupación seleccionada.

---

## Visual: Selector visual superior — Tipo de representación (gráfico interactivo)

- **Tipo:** selector / control de visualización
- **Qué muestra:** Opciones de formato para representar el mismo conjunto de datos generado (por ejemplo: matriz, gráfico de barras, gráfico de tarta y otros tipos disponibles).
- **Funcionalidad:** Permite alternar la representación del conjunto de datos sin modificar la estructura ni los filtros aplicados. Cambia la visualización para facilitar comparaciones, ver distribuciones porcentuales o presentar tablas detalladas.

### Comportamiento al cambiar tipo de visual
- La selección de tipo de gráfico aplica la misma consulta subyacente (mismas dimensiones, medidas y filtros) y redibuja los datos en el formato elegido.
- Para gráficos categóricos como tarta o barras, las dimensiones seleccionadas determinan las categorías y las medidas seleccionadas determinan las series o valores.
- Para la matriz, se mantiene la representación tabular detallada con jerarquías y totales.

---

## Visual: Gráfico de tarta — Distribución porcentual

- **Tipo:** gráfico
- **Qué muestra:** Distribución relativa de una métrica principal entre las categorías definidas por una dimensión seleccionada (por ejemplo porcentaje de facturación por cliente o por familia).
- **Funcionalidad:** Facilita la visualización de la proporción que representa cada categoría respecto al total. Es útil para identificar rápidamente concentraciones y participaciones de mercado.

### Comportamiento operativo
- Requiere al menos una dimensión y una medida seleccionadas; la dimensión define las porciones, la medida aporta el valor base para calcular porcentajes.
- Si hay múltiples medidas seleccionadas, el gráfico utiliza la medida marcada como principal o la primera métrica seleccionada según la configuración del selector de medidas.

---

## Visual: Gráfico de barras — Comparación de volúmenes

- **Tipo:** gráfico
- **Qué muestra:** Comparación absoluta de valores entre categorías (por ejemplo unidades vendidas por representante o importe por planta).
- **Funcionalidad:** Facilita la comparación directa de magnitudes entre categorías y permite ordenar, resaltar y filtrar elementos para análisis comparativos.

### Interacción y detalles
- Soporta apilados o series múltiples si se seleccionan varias medidas o si se utiliza una dimensión adicional como leyenda.
- Al seleccionar una barra se aplica un filtro contextual que repercute en la matriz y en otros gráficos del informe.

---

## Flujo de uso recomendado (pasos rápidos)

1. Seleccionar las *dimensiones* que deben conformar las filas/agrupaciones desde el panel lateral derecho.
2. Seleccionar las *medidas* (KPIs) que se desean visualizar como columnas en la matriz.
3. Ajustar filtros globales (periodos, entidades, segmentos) si están disponibles en el informe.
4. Conmutar el *tipo de visual* desde la barra superior para obtener la representación que mejor responda la pregunta de negocio.
5. Explorar la matriz: ordenar, expandir/contraer niveles y exportar los datos si se necesita.

---