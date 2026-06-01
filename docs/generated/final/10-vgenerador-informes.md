## Página: V.GENERADOR INFORMES

Esta página está diseñada como un generador de informes configurables que permite filtrar y segmentar la facturación por cliente, empresa, planta, periodo y atributos de artículo. A continuación se documenta cada visual presente en la página, su propósito y su uso práctico.

---

## Visual: Tabla de clientes y empresas (listado detallado para selección)
- **Tipo:** tabla / listado
- **Qué muestra:** Listado detallado de clientes y su empresa asociada con atributos clave (dirección, provincia, código postal, tipo de cliente, estado de bloqueo, comunidad autónoma, país, planta asociada, almacén asociado y representante). Incluye además referencias a familias y marcas de artículo y datos temporales básicos para poder cruzar con ventas.
- **Funcionalidad:** Permite revisar y seleccionar clientes o empresas concretas para filtrar el resto del informe. Sirve como origen para segmentar informes por cliente/empresa y para identificar atributos territoriales o de bloqueo que condicionan el análisis de facturación.
- **Número de filtros aplicados en el visual:** 1

### Uso práctico
- Seleccionar una o varias filas para filtrar todos los gráficos de la página por los clientes/empresas elegidos.
- Verificar rápidamente datos maestros del cliente antes de generar un informe (dirección, provincia, representante).
- Combinar con filtros de producto, planta o periodo para obtener informes ad hoc.

---

## Visual: Facturación mensual (importe facturado por mes)
- **Tipo:** gráfico (serie temporal / columnas)
- **Qué muestra:** Importe total facturado agrupado por mes del año, mostrando la evolución mensual de la facturación.
- **Funcionalidad:** Permite analizar la estacionalidad y tendencias mensuales de la facturación. Se utiliza para comparar meses dentro del mismo año o entre años si se aplican filtros temporales adicionales.
- **Número de filtros aplicados en el visual:** 1

### Cálculo o lógica de la medida
- **Qué expresa:** La suma del importe facturado en el periodo seleccionado, desglosada por mes.
- **Lógica:** 
  1. Filtrar las facturas según el contexto de la página (selecciones de cliente, planta, etc.).
  2. Agrupar por mes calendario.
  3. Sumar el importe facturado por cada mes.

---

## Visual: Facturación por planta (resumen)
- **Tipo:** gráfico (barra horizontal / columna)
- **Qué muestra:** Importe total facturado desglosado por planta de producción o centro logístico.
- **Funcionalidad:** Proporciona una visión rápida de la contribución de cada planta a la facturación total. Se usa para comparar el rendimiento entre plantas y detectar centros con mayor o menor actividad comercial.
- **Número de filtros aplicados en el visual:** 1

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe facturado atribuible a cada planta.
- **Lógica:** 
  1. Determinar la planta asociada a cada pedido/factura.
  2. Aplicar filtros de contexto (cliente, período, artículo, etc.).
  3. Agregar la suma de importes por planta.

---

## Visual: Facturación por planta (detalle por producto/cliente)
- **Tipo:** gráfico (barra apilada / gráfico de columnas con detalle)
- **Qué muestra:** Facturación por planta con desagregación adicional que puede corresponder a familias de artículo, marca o clientes, permitiendo ver la composición del importe por cada planta.
- **Funcionalidad:** Facilita el análisis de qué productos o clientes generan la facturación en cada planta. Es adecuado para identificar concentraciones de ventas por categoría o para analizar la distribución de ventas entre plantas.
- **Número de filtros aplicados en el visual:** 28

### Cálculo o lógica de la medida
- **Qué expresa:** Suma del importe facturado por planta y por la dimensión secundaria seleccionada (familia, marca o cliente).
- **Lógica:**
  1. Aplicar las 28 condiciones/selecciones de filtro impuestas en el contexto.
  2. Agrupar por planta y por la dimensión secundaria.
  3. Sumar los importes facturados por cada combinación.

---

## Visual: Facturación por planta (filtros ampliados)
- **Tipo:** gráfico (barra / mapa de calor por planta)
- **Qué muestra:** Importe facturado por planta con un conjunto amplio de filtros aplicados que incluyen atributos comerciales, temporales y de producto, ofreciendo una vista muy filtrada y específica.
- **Funcionalidad:** Usado para análisis muy concretos, por ejemplo revisiones comerciales, auditorías de ventas o comparación de escenarios con múltiples condiciones combinadas. Permite profundizar en la causa de variaciones en la facturación por planta.
- **Número de filtros aplicados en el visual:** 38

### Cálculo o lógica de la medida
- **Qué expresa:** Importe facturado resultante tras aplicar todos los filtros del contexto extendido.
- **Lógica:**
  1. Aplicar las 38 condiciones/selecciones de filtro.
  2. Agrupar por planta.
  3. Sumar los importes resultantes por planta.

---

## Visual: Selector de filas dinámicas (Filas Dinámicas)
- **Tipo:** selector (slicer) / control dinámico
- **Qué muestra:** Opciones de atributos que pueden utilizarse como filas en una tabla o matriz dinámica (por ejemplo: cliente, familia de artículo, representante, planta, provincia).
- **Funcionalidad:** Permite al usuario elegir qué dimensión se utilizará como fila en la visualización tabular principal, cambiando dinámicamente la estructura del informe sin necesidad de editar el diseño. Facilita comparativas multivariables rápidas.
- **Número de filtros aplicados en el visual:** 0

---

## Visual: Selector de columnas dinámicas (Columnas Dinámicas)
- **Tipo:** selector (slicer) / control dinámico
- **Qué muestra:** Opciones de atributos que pueden utilizarse como columnas en una tabla o matriz dinámica (por ejemplo: mes, trimestre, marca, estado de pedido).
- **Funcionalidad:** Permite definir la dimensión por la que se desglosan las columnas en la matriz principal, habilitando análisis cruzados (por ejemplo, comparar meses frente a familias de producto) sin modificar la estructura del informe.
- **Número de filtros aplicados en el visual:** 0

---

Nota técnica sobre medidas
- No se disponen de medidas DAX explícitas en el contexto proporcionado. Todas las visualizaciones que muestran importes utilizan la *suma del importe facturado* como agregación base y aplican el filtrado contextual definido por los selectores y las tablas de la página.