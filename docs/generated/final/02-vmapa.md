# Página: V.MAPA

## Visual: Selector de Año
- **Tipo:** selector (slicer)
- **Qué muestra:** Permite seleccionar uno o varios años del calendario para filtrar el resto de visualizaciones de la página.
- **Funcionalidad:** Filtra todas las visualizaciones temporales y métricas relacionadas con la facturación y análisis por periodo. Se utiliza para comparar periodos por año y para limitar el ámbito temporal de los mapas y tablas.

---

## Visual: Selector de Cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes disponibles para filtrar el informe.
- **Funcionalidad:** Filtra mapas y tablas por cliente seleccionado, permitiendo ver la distribución geográfica de la facturación y la actividad asociada a ese cliente concreto.

---

## Visual: Mapa de Plantas con Importe Facturado por Planta
- **Tipo:** gráfico (mapa)
- **Qué muestra:** Ubicación geográfica de las plantas, representadas por puntos/marcadores, con tamaño o color que refleja el *importe facturado* por cada planta.
- **Funcionalidad:** Permite identificar las plantas con mayor volumen de facturación y explorar su distribución geográfica. Interactúa con los selectores de cliente, país y año para aislar la facturación de interés.

---

## Visual: Mapa por Provincia de Cliente (Facturación)
- **Tipo:** gráfico (mapa coroplético / por provincias)
- **Qué muestra:** Importe total facturado agregado por provincia donde está ubicado el cliente.
- **Funcionalidad:** Facilita el análisis regional de la demanda y facturación de clientes por provincia. Es útil para priorizar acciones comerciales por zonas geográficas.

---

## Visual: Selector de Mes (Nombre del Mes)
- **Tipo:** selector (slicer)
- **Qué muestra:** Meses del año en formato de nombre (enero, febrero, ...).
- **Funcionalidad:** Filtra el informe por mes específico o conjuntos de meses para analizar estacionalidad y comparativas mensuales en mapas y tablas.

---

## Visual: Selector de Provincia (Catálogo de Provincias)
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de provincias disponibles para filtrar el resto de visualizaciones.
- **Funcionalidad:** Permite restringir el análisis geográfico a una o varias provincias concretas, afectando mapas y tablas que muestran detalle por provincia.

---

## Visual: Tabla/Detalle de Clientes por País con Facturación
- **Tipo:** gráfico (tabla detallada)
- **Qué muestra:** Lista de clientes con su país y el importe total facturado asociado.
- **Funcionalidad:** Proporciona detalle transaccional/relacional por cliente y país; sirve para identificar clientes clave por volumen y para combinar con filtros geográficos y temporales.

---

## Visual: Selector de Empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas del grupo o del conjunto de datos para filtrar el informe.
- **Funcionalidad:** Permite ver datos asociados a una empresa concreta, útil en entornos multi-empresa para aislar resultados financieros y geográficos.

---

## Visual: Selector de Artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Artículos o productos comercializados.
- **Funcionalidad:** Filtra mapas y tablas por artículo para analizar la distribución de ventas y facturación por producto y por planta/provincia.

---

## Visual: Mapa por Provincia de Planta (Facturación)
- **Tipo:** gráfico (mapa por provincias)
- **Qué muestra:** Importe total facturado agregado por provincia donde se ubican las plantas.
- **Funcionalidad:** Permite analizar la contribución geográfica de las plantas a la facturación total, identificar áreas de concentración productiva y soportar decisiones logísticas.

---

## Visual: Selector de Planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Listado de plantas disponibles en el modelo.
- **Funcionalidad:** Filtra mapas y métricas por planta específica para analizar su facturación, cobertura y relación con clientes.

---

## Visual: Selector de Representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Representantes comerciales o gestores asignados.
- **Funcionalidad:** Permite analizar la facturación asociada a un representante concreto y ver su cobertura geográfica en los mapas y tablas.

---

## Visual: Selector de País
- **Tipo:** selector (slicer)
- **Qué muestra:** Países del catálogo de clientes o plantas.
- **Funcionalidad:** Filtra el informe por país para análisis a nivel nacional y para reducir el ámbito de los mapas y tablas a una geografía concreta.

---

## Visual: Indicador Acumulado Año en Curso (YTD)
- **Tipo:** KPI
- **Qué muestra:** Valor acumulado de facturación en lo que va de año (*Year-To-Date*).
- **Funcionalidad:** Ofrece un indicador rápido del rendimiento anual hasta la fecha. Sirve como referencia para comparar contra objetivos u otros periodos cuando se combinan los selectores de año y mes.
- ### Cálculo o lógica de la medida
  - **Qué expresa:** Acumulado de importe facturado desde el inicio del año seleccionado hasta la fecha final del periodo filtrado (YTD).
  - **Lógica:** Suma de la facturación filtrada por año y por fecha menor o igual a la última fecha del contexto seleccionado. Se utiliza para mostrar el progreso anual acumulado en la página de mapa.