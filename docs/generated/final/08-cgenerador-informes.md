## Visual: Filas dinámicas (Selector de dimensiones — panel derecho)
- **Tipo:** *selector (slicer) / panel de selección de filas*
- **Qué muestra:** Lista de dimensiones disponibles para usar como filas en el informe (por ejemplo: Cliente, Empresa, País, Proveedor, Categoría, Familia, Artículo, etc.).
- **Funcionalidad:** Permite elegir una o varias dimensiones que definirán las filas de la vista resultante. Las dimensiones seleccionadas se usan como eje de desglose principal al cruzarlas con las métricas seleccionadas en Columnas Dinámicas.

### Cálculo o lógica de la medida
- **Qué expresa:** No calcula valores por sí misma; establece el contexto dimensional para las medidas seleccionadas en Columnas Dinámicas.
- **Lógica:** 
  1. El usuario selecciona una o varias dimensiones desde este panel.
  2. Cada dimensión seleccionada actúa como nivel de granularidad (fila) para las métricas.
  3. Si se seleccionan múltiples dimensiones, la vista resultante muestra un desglosado jerárquico por esos niveles (primera dimensión, segunda dimensión, …).
  4. Las selecciones aquí filtran o agrupan los resultados de las métricas sin modificar la lógica de cálculo de las medidas.

---

## Visual: Columnas dinámicas (Selector de métricas y KPIs — zona inferior de filas)
- **Tipo:** *selector (slicer) / panel de métricas y KPIs*
- **Qué muestra:** Conjunto de métricas y KPIs disponibles para presentar como columnas (por ejemplo: Ventas/Facturación, Margen, Nº de Pedidos, Unidades, Compra media, Líneas pendientes, Líneas retrasadas, Nº de proveedores, etc.).
- **Funcionalidad:** Permite seleccionar las medidas que se mostrarán como columnas en la vista. Al elegir métricas aquí, el informe mostrará los valores calculados para esas medidas en el contexto definido por las Filas Dinámicas.

### Cálculo o lógica de la medida
- **Qué expresa:** Selecciona qué indicadores (medidas) se evaluarán y presentarán por cada combinación de filas.
- **Lógica:** 
  1. El usuario marca las métricas deseadas; cada métrica corresponde a un cálculo predefinido del modelo (facturación, unidades, medias, contadores de líneas, etc.).
  2. Las métricas se calculan en el contexto de las dimensiones seleccionadas en Filas Dinámicas y de los filtros globales del informe.
  3. Si se seleccionan varias métricas, cada una se añade como columna independiente en la vista resultante.
  4. El diseño y el nombre de las columnas permiten comparar indicadores paralelamente (por ejemplo, Ventas vs. Ventas año anterior, Unidades actuales vs. anteriores).

---

## Visual: Selector de visualización (Menú superior — formato de salida)
- **Tipo:** *selector / menú de opciones (pestañas)*
- **Qué muestra:** Opciones de formato de salida para representar los datos resultantes del cruce Filas vs Columnas. Pestañas típicas: Matriz, Columnas (gráfico de barras/columnas), Circular (torta), Líneas (serie temporal), Tabla.
- **Funcionalidad:** Cambia el tipo de visualización de la misma combinación de filas y columnas seleccionadas, permitiendo elegir la presentación más adecuada para el análisis (comparativo, distribucional, temporal, tabular).

### Lógica de funcionamiento
- **Qué expresa:** Controla la representación visual de los datos ya definidos por Filas y Columnas.
- **Lógica:** 
  1. Tras seleccionar dimensiones (Filas) y métricas (Columnas), el usuario elige una pestaña del menú superior para cambiar el formato de salida.
  2. El selector no altera los datos ni las medidas; solo transforma la visualización (por ejemplo, una misma combinación puede verse como matriz de valores o como gráfico de barras).
  3. El formato seleccionado puede activar visualizaciones con comportamiento propio (agrupaciones, ejes temporales, leyendas), manteniendo siempre el contexto definido por Filas y Columnas.

---

### Lógica de combinación y flujo de uso (how‑to)
1. **Seleccionar Filas (panel derecho):** Elija la(s) dimensión(es) que quiere usar como eje de filas (ej.: Cliente → País → Empresa).
2. **Seleccionar Columnas (panel inferior):** Marque las métricas/KPIs que desea analizar para esas filas (ej.: Facturación, Nº de pedidos, Unidades).
3. **Elegir formato (menú superior):** Seleccione la visualización más adecuada (Matriz para tablas cruzadas, Columnas para comparaciones, Líneas para series temporales, Circular para participación).
4. **Refinar y explorar:** 
   - Puede combinar varias dimensiones para desgloses jerárquicos.
   - Puede seleccionar múltiples métricas para comparativas paralelas.
   - Cambie el formato para obtener distintas perspectivas sin rehacer selecciones.
5. **Interpretación:** Los valores presentados corresponden a los cálculos de las métricas en el contexto de las dimensiones seleccionadas y de los filtros generales del informe.

---

### Notas de uso recomendadas
- Seleccione primero las *Filas* para definir la granularidad, y después las *Columnas* para que la tabla o gráfico muestre los indicadores adecuados por cada nivel.
- Use el *Selector de visualización* para validar rápidamente si los resultados requieren un análisis comparativo (gráficos) o un análisis detallado (matriz/tabla).
- Mantenga coherencia entre la granularidad de filas y la naturaleza de las métricas (por ejemplo, medidas agregadas a nivel proveedor vs. medidas por línea de pedido).