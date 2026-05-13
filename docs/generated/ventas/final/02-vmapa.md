## Visual: Selector de año
- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de años del calendario fiscal para filtrar el resto del informe.  
- **Funcionalidad:** Permite seleccionar uno o varios años para segmentar todos los visuales de la página por período anual. Actúa como filtro principal temporal que afecta mapas, totales y tablas.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)  
- **Qué muestra:** Listado de clientes disponibles en el modelo.  
- **Funcionalidad:** Filtra mapas y tablas para mostrar únicamente la información correspondiente al cliente seleccionado. Admite selección múltiple y cruza con provincia/país de cliente.

---

## Visual: Plantas en mapa (ubicaciones y facturación)
- **Tipo:** mapa / gráfico geográfico  
- **Qué muestra:** Localización de las plantas por nombre, provincia y país, con una representación visual del *importe facturado* asociado a cada planta (tamaño o color de marcador).  
- **Funcionalidad:**  
  - Permite identificar geográficamente las plantas activas y su contribución en facturación.  
  - Al hacer hover muestra detalles de la planta (nombre, provincia, país, facturación).  
  - Al seleccionar una planta cruza filtros con el resto de visuales (clientes, artículos, representantes).  
  - Incluye la lógica de “Filtro Planta Total” para normalizar o sumar la facturación según la planta seleccionada.

### Cálculo o lógica de la medida «Importe facturado (con filtro de planta)»
- **Qué expresa:** Volumen monetario facturado atribuible a cada planta considerando el contexto de selección (planta, cliente, periodo).  
- **Lógica:**  
  1. Agrega los importes de facturación por documento/registro vinculados a la planta.  
  2. Aplica los filtros activos (año, mes, cliente, etc.).  
  3. Si existe un modo de “Planta Total”, suma o normaliza la facturación para comparar plantas en igualdad de condiciones.

---

## Visual: Mapa provincial de clientes (facturación por provincia de cliente)
- **Tipo:** mapa / coropleta o burbujas por provincia  
- **Qué muestra:** Distribución del *importe total facturado* por provincia del cliente, permitiendo ver qué provincias concentran mayor facturación.  
- **Funcionalidad:**  
  - Identifica regiones con mayor volumen de ventas.  
  - Sirve para priorizar acciones comerciales por provincia.  
  - La selección de una provincia filtra clientes y plantas relacionados en la página.

### Cálculo o lógica de la medida «Importe total facturado»
- **Qué expresa:** Suma de la facturación registrada en el periodo y contexto seleccionados.  
- **Lógica:**  
  1. Suma los registros de facturación dentro del contexto temporal y dimensional (cliente, planta, artículo, representante).  
  2. Respeta todos los filtros aplicados en la página (año, mes, cliente, planta, etc.).  
  3. Devuelve el total por provincia para su representación geográfica.

---

## Visual: Selector de mes (nombre de mes)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Nombres de los meses del calendario fiscal.  
- **Funcionalidad:** Filtra análisis por mes concreto o por rango de meses (según modo de selección). Afecta series temporales y totales de facturación presentes en la página.

---

## Visual: Selector de provincia (maestra)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Listado de provincias del modelo (dominio geográfico general).  
- **Funcionalidad:** Permite filtrar por una provincia específica para analizar clientes, plantas y facturación dentro de esa área territorial.

---

## Visual: Tabla/Listado de clientes por facturación
- **Tipo:** tabla / lista  
- **Qué muestra:** Clientes con su país, provincia y el importe facturado correspondiente en el contexto actual.  
- **Funcionalidad:**  
  - Facilita identificar clientes clave por volumen de facturación.  
  - Permite ordenar por importe y navegar hacia la ficha de cliente mediante selección.  
  - Actúa como fuente de selección para filtrar el mapa y otras visuales.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)  
- **Qué muestra:** Empresas del grupo/entidad que generan facturación en el modelo.  
- **Funcionalidad:** Filtra el informe por la empresa seleccionada, útil en entornos multiempresa para aislar resultados por entidad jurídica.

---

## Visual: Selector de artículo (producto)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Listado de artículos/productos comercializados.  
- **Funcionalidad:** Permite segmentar facturación y mapa por producto, identificando geográficamente dónde se venden más determinados artículos.

---

## Visual: Mapa provincial de plantas (facturación por provincia de planta)
- **Tipo:** mapa / coropleta o burbujas por provincia de planta  
- **Qué muestra:** Contribución de la facturación agrupada por provincia donde se ubican las plantas.  
- **Funcionalidad:**  
  - Permite comparar rendimiento territorial de las plantas.  
  - Seleccionar una provincia filtra la lista de plantas y la facturación mostrada en la página.

---

## Visual: Selector de planta (lista)
- **Tipo:** selector (slicer)  
- **Qué muestra:** Listado de plantas por nombre.  
- **Funcionalidad:** Filtra mapas y tablas para centrarse en una o varias plantas específicas; afecta a la medida de facturación por planta.

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)  
- **Qué muestra:** Lista de representantes comerciales.  
- **Funcionalidad:** Filtra la facturación y los clientes por representante, permitiendo analizar rendimiento por fuerza de ventas y su cobertura geográfica.

---

## Visual: Selector de país
- **Tipo:** selector (slicer)  
- **Qué muestra:** Países del modelo de datos (clientes o plantas según contexto).  
- **Funcionalidad:** Filtra la página por país, útil para comparar regiones internacionales o limitar el mapa a una nación concreta.

---

## Visual: Selector YTD (Year-To-Date)
- **Tipo:** selector (slicer) / interruptor lógico  
- **Qué muestra:** Opción para activar el modo *Year-To-Date* que limita el análisis al acumulado del año en curso según la fecha de corte.  
- **Funcionalidad:**  
  - Cuando está activo, las medidas temporales se calculan como acumulado desde inicio de año hasta la fecha seleccionada.  
  - Al cambiar este selector se modifica el contexto temporal de totales y mapas para mostrar valores YTD.

---

## Notas técnicas sobre medidas referenciadas
- **No hay definiciones DAX disponibles en el contexto proporcionado; a continuación se documenta la lógica funcional de las medidas utilizadas en la página.**

1. *Importe total facturado*  
   - **Qué expresa:** Total monetario facturado en el contexto temporal y dimensional seleccionado.  
   - **Lógica:** Agregación de los importes de ventas filtrados por periodo, cliente, planta, artículo y demás selecciones activas.

2. *Importe facturado (Filtro Planta Total)*  
   - **Qué expresa:** Facturación atribuible a plantas, adaptada para comparativas entre plantas mediante un filtro o normalización especial.  
   - **Lógica:**  
     - Suma la facturación por planta aplicando el filtro “planta total” cuando proceda.  
     - Respeta contexto de cliente, periodo y otros slicers; puede incluir ajustes para comparar plantas en condiciones homogéneas.

---