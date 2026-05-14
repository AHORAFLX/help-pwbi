Esta página es una herramienta de *autoservicio* para construir informes personalizados cruzando dimensiones (filas) y métricas (columnas) y eligiendo el tipo de visualización. El usuario crea su propia vista seleccionando las dimensiones deseadas en *Filas Dinámicas*, las métricas/KPIs en *Columnas Dinámicas* y, finalmente, el formato en el *Selector de Visualización* del menú superior. A continuación se describen los tres pilares y su uso.

---

## Visual: Filas dinámicas (Selector de dimensiones)

- **Tipo:** selector (slicer) / panel de selección
- **Qué muestra:** lista de dimensiones disponibles para desagregar los datos, p. ej. Proveedor, Empresa, Cliente, País, Categoría, Artículo, Fecha (mes/año) y otras dimensiones del negocio.
- **Funcionalidad:** permite construir el eje de filas del informe seleccionando una o varias dimensiones. El orden de selección determina el nivel de desglose jerárquico (primera dimensión = nivel superior, segunda = subnivel, etc.). Soporta selección múltiple para agrupar por varios atributos a la vez y filtra dinámicamente las métricas seleccionadas en Columnas Dinámicas.

### Uso recomendado
1. Seleccionar la dimensión principal que representará las filas (por ejemplo, *Proveedor* o *Empresa*).
2. Añadir dimensiones secundarias para desgloses jerárquicos (por ejemplo, *Proveedor* > *Artículo*).
3. Utilizar selección múltiple o rangos (cuando aplique) para limitar el conjunto de datos antes de elegir las métricas.

---

## Visual: Columnas dinámicas (Selector de métricas y KPIs)

- **Tipo:** selector (slicer) / panel de selección de medidas
- **Qué muestra:** catálogo de métricas y KPIs disponibles para el análisis: Facturación total, Facturación año actual, Facturación año anterior, Líneas pendientes de facturación, Líneas retrasadas, Unidades compradas (actual/ anterior), Media de compra por proveedor, Media de compra por artículo, Nº de proveedores año actual y otros indicadores operativos y económicos.
- **Funcionalidad:** define las columnas del informe: cada métrica seleccionada se convierte en una columna agregada en la vista resultante. Permite seleccionar múltiples métricas para comparar simultáneamente distintas dimensiones. Las métricas se agregan automáticamente según la granularidad definida por Filas Dinámicas.

### Comportamiento y consideraciones
- Las métricas se calculan en el contexto de las dimensiones elegidas en Filas Dinámicas y de los filtros globales del informe.
- Seleccionar métricas temporales (año actual / año anterior) permite comparar periodos en la misma vista.
- El orden de las métricas en Columnas Dinámicas determina el orden de las columnas en la visualización final.

---

## Visual: Selector de visualización (Formato)

- **Tipo:** menú superior / selector de formato (pestañas)
- **Qué muestra:** opciones de formato para representar los datos resultantes del cruce Filas × Columnas. Pestañas típicas: *Matriz*, *Columnas*, *Circular*, *Líneas*, *Tabla*.
- **Funcionalidad:** cambia el tipo de visualización que renderiza la combinación actual de filas y columnas. El selector no altera los datos, solo el formato de presentación y las funcionalidades asociadas a cada tipo (por ejemplo, jerarquía y expandir/contraer en Matriz; series temporales en Líneas; proporciones en Circular).

### Comportamiento por formato
- *Matriz*: Presenta las dimensiones en filas y las métricas en columnas con soporte de jerarquía (expandir/contraer) y totales por nivel.
- *Columnas*: Visualiza métricas comparativas por categoría (ideal para comparar varias métricas por dimensión).
- *Circular*: Muestra la proporción de una métrica respecto al total por dimensión (recomendado para una métrica principal).
- *Líneas*: Representa series temporales cuando la fila incluye una variable temporal (mes/año).
- *Tabla*: Muestra datos tabulados listos para exportar o analizar detalle fila a fila.

---

## Flujo de trabajo (cómo crear un informe en esta página)

1. **Definir filas:** En *Filas dinámicas* seleccionar la(s) dimensión(es) por las que desea agrupar los datos.
2. **Elegir métricas:** En *Columnas dinámicas* seleccionar una o varias métricas/KPIs que se deseen analizar.
3. **Seleccionar formato:** En el *Selector de visualización* elegir la pestaña que mejor represente el análisis deseado (Matriz, Columnas, Circular, Líneas, Tabla).
4. **Aplicar filtros globales:** Usar los filtros de la página o del informe para acotar período, empresa, país u otros atributos corporativos.
5. **Ajustes finales:** Ordenar columnas, expandir/contraer jerarquías en Matriz, o seleccionar series en Gráficos para afinar la presentación.
6. **Exportar/Compartir:** Exportar datos o capturar la vista según el formato seleccionado para compartir o incluir en presentaciones.

---

## Buenas prácticas

- Seleccione primero las dimensiones más relevantes en Filas para evitar vistas excesivamente detalladas que compliquen la interpretación.
- Combine métricas homogéneas (por ejemplo, montantes monetarios juntos) para que la visualización mantenga coherencia de escala.
- Use el formato *Líneas* únicamente cuando la fila incluya una dimensión temporal para aprovechar la continuidad de la serie.
- Para análisis de participación o composición utilice *Circular* con una única métrica y una dimensión principal.
- Revisar siempre los filtros globales del informe antes de extraer conclusiones o exportar datos.

---

## Notas técnicas

- La vista resultante es el producto del cruce entre las dimensiones elegidas en *Filas dinámicas* y las métricas seleccionadas en *Columnas dinámicas*. El *Selector de visualización* solo cambia la representación gráfica de ese conjunto.
- Las métricas mostradas en Columnas Dinámicas corresponden a agregaciones predefinidas (sumas, medias y contadores) que se calculan en el contexto de las dimensiones y filtros aplicados. No hay medidas DAX adicionales a documentar en esta página.