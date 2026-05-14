Esta página es una herramienta de *Autoservicio* para construir informes a medida. Permite combinar dimensiones (filas) y métricas/KPIs (columnas) y elegir el formato de visualización desde un menú superior. A continuación se documentan los tres pilares funcionales de la página: *Filas dinámicas*, *Columnas dinámicas* y *Selector de visualización*.

---

## Visual: Filas dinámicas — Selector de dimensiones

- **Tipo:** selector (slicer) / selector de filas
- **Qué muestra:** listado de dimensiones disponibles para agrupar los datos en la vista (por ejemplo: Cliente, Empresa, País, Provincia, Planta, Almacén, Artículo, Familia, Marca, Representante, Año, Mes, Estado de pedido, Tipo de cliente).
- **Funcionalidad:** permite elegir una o varias dimensiones que se usarán como las filas de la tabla/matriz resultante. Cada dimensión seleccionada añade un nivel de granularidad en el eje de filas, combinándose con las columnas dinámicas para construir la tabla de análisis.

### Cálculo o lógica de la medida
- **Qué expresa:** no realiza cálculos por sí mismo; define la dimensión por la que se agrupan las métricas.
- **Lógica:**  
  1. El usuario selecciona una o varias dimensiones en el selector.  
  2. El motor del informe agrupa los datos según las dimensiones seleccionadas, respetando los filtros globales.  
  3. Si se seleccionan múltiples dimensiones, se generan niveles jerárquicos (primera dimensión → segunda dimensión → …) en las filas de la vista.

---

## Visual: Columnas dinámicas — Selector de métricas y KPIs

- **Tipo:** selector (slicer) / selector de columnas
- **Qué muestra:** lista de métricas y KPIs disponibles para analizar (por ejemplo: Importe facturado, Margen, Número de pedidos, Unidades vendidas, Margen en el momento, % participación, valores por periodo).
- **Funcionalidad:** permite seleccionar una o varias métricas que se convertirán en las columnas de la tabla/matriz resultante. Las métricas elegidas se calculan para cada combinación de dimensiones seleccionadas en *Filas dinámicas*.

### Cálculo o lógica de la medida
- **Qué expresa:** cada métrica representa una agregación sobre las ventas/operaciones (suma, cuenta, porcentaje, media según la métrica).
- **Lógica:**  
  1. El usuario elige las métricas deseadas en el selector de columnas.  
  2. Para cada fila definida por las dimensiones, el informe calcula la agregación correspondiente (p. ej., suma del importe facturado, suma del margen, conteo de pedidos).  
  3. Las métricas se presentan como columnas paralelas, permitiendo comparaciones lado a lado.  
  4. Si se seleccionan métricas que son ratios (porcentaje o margen), se aplican las reglas de cálculo de dichas métricas sobre los totales filtrados.

---

## Visual: Selector de visualización — Tipo de gráfico

- **Tipo:** selector / menú superior de formato
- **Qué muestra:** pestañas o botones con formatos de salida disponibles (p. ej.: Matriz, Columnas, Circular, Líneas, Tabla).
- **Funcionalidad:** cambia el formato de presentación de la vista generada por la combinación de *Filas dinámicas* y *Columnas dinámicas*. No altera las selecciones de filas/columnas; solo transforma la representación visual (tabla pivot, gráfico de barras, gráfico circular, serie temporal, etc.).

### Cálculo o lógica de la medida
- **Qué expresa:** no modifica cálculos; adapta la vista de los resultados ya calculados.
- **Lógica:**  
  1. Tras definir filas y columnas, el usuario selecciona una pestaña de formato.  
  2. El sistema renderiza los datos en el tipo de visual elegido, aplicando las convenciones visuales del formato (p. ej., ejes en gráficos de líneas, segmentos en gráficos circulares, filas y columnas en matrices).  
  3. Algunas visualizaciones pueden activar ajustes adicionales (ordenación, leyendas, agrupación temporal) que se aplican sobre el conjunto de datos ya filtrado.

---

## Cómo crear un informe personalizado (flujo recomendado)

1. **Seleccionar las Filas (dimensiones):** elegir la(s) dimensión(es) que definirán el detalle por filas (por ejemplo: Cliente → Artículo → Mes).  
2. **Seleccionar las Columnas (métricas/KPIs):** escoger las métricas que quiere comparar por cada fila (por ejemplo: Importe facturado, Margen, Número de pedidos).  
3. **Elegir el tipo de visualización:** usar el menú superior para cambiar entre Matriz, Gráfico de columnas, Circular, Líneas, Tabla u otro formato disponible.  
4. **Ajustar filtros globales (si procede):** aplicar filtros de contexto (fechas, plantillas, estados) desde la página o panel de filtros para acotar el análisis.  
5. **Interactuar y refinar:** expandir/contraer niveles de filas, ordenar métricas, y cambiar métricas o dimensiones hasta obtener la vista deseada.

---

## Buenas prácticas de uso

- **Empiece por pocas dimensiones** y aumente el detalle gradualmente para evitar vistas demasiado densas.  
- **Combine métricas cuantitativas y porcentuales** para ver tanto volumen como eficiencia (por ejemplo, Importe facturado + Margen %).  
- **Use el formato adecuado:** la Matriz o Tabla para análisis tabular y comparativo; Gráficos de columnas o líneas para tendencias o comparaciones entre categorías; Circular solo para participaciones simples con pocas categorías.  
- **Aplique filtros antes de seleccionar métricas** si desea reducir el cálculo a un subconjunto concreto (periodo, planta, tipo de cliente).