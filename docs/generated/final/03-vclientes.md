# Página: V.CLIENTES

## Visual: Facturación (valor total)
- **Tipo:** KPI
- **Qué muestra:** *Importe total facturado* en el contexto de filtros aplicados (periodo, cliente, empresa, planta, etc.).
- **Funcionalidad:** Proporciona un indicador rápido del volumen de negocio actual; sirve como referencia principal para comparar con periodos anteriores o metas.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista desplegable de *clientes* disponibles en el informe.
- **Funcionalidad:** Filtra todas las visualizaciones del informe por cliente seleccionado. Permite enfoque detallado por cliente para análisis de ventas, últimas compras y clasificación.

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *representantes comerciales*.
- **Funcionalidad:** Filtra las métricas del informe por responsable comercial, útil para análisis por fuerza de ventas y rendimiento por representante.

---

## Visual: Tabla de clientes por planta (resumen comercial)
- **Tipo:** tabla/matriz
- **Qué muestra:** Por cada combinación *cliente – planta* presenta:
  - *Fecha de última compra* del cliente.
  - *Facturación del año actual*.
  - *Facturación del año anterior*.
  - *Diferencia de facturación* entre años.
  - *Crecimiento* (variación porcentual interanual).
- **Funcionalidad:** Permite comparar el rendimiento por cliente y por planta, identificar clientes con caída o crecimiento de ventas y detectar inactividad (fechas de última compra).

### Cálculo o lógica de la medida
- **Qué expresa:** Indicadores de evolución comercial por cliente y planta.
- **Lógica:**
  1. *Fecha de última compra* se obtiene como la fecha mínima/última registrada de compra por cliente dentro de la tabla de fechas de clientes.
  2. *Facturación del año actual* suma los importes de ventas dentro del periodo del año en curso.
  3. *Facturación del año anterior* suma los importes del año inmediatamente anterior.
  4. *Diferencia de facturación* = Facturación año actual − Facturación año anterior.
  5. *Crecimiento* = Diferencia de facturación / Facturación año anterior (gestiona nulos/casos con cero en anterior).

---

## Visual: Selector de mes (nombre del mes)
- **Tipo:** selector (slicer) / eje temporal
- **Qué muestra:** Nombres de *meses* (enero, febrero, …) para filtrar por periodo mensual.
- **Funcionalidad:** Permite seleccionar uno o varios meses para ver métricas y comparar periodos dentro del año.

---

## Visual: Distribución por tipo de factura
- **Tipo:** gráfico (barras o pastel)
- **Qué muestra:** Proporción del *importe facturado* distribuido por *tipo de factura* (por ejemplo: factura normal, abono, rectificativa).
- **Funcionalidad:** Identifica qué tipos de documento representan mayor volumen facturado y ayuda a detectar impacto de abonos o rectificaciones sobre la facturación neta.

---

## Visual: Evolución anual de la fecha de última compra de clientes
- **Tipo:** gráfico de líneas / gráfico de columnas con jerarquía temporal
- **Qué muestra:** Agregación anual de la *fecha de última compra* por cliente, mostrando la variación interanual (cuántos clientes tuvieron su última compra en cada año o la tendencia agregada de la última compra).
- **Funcionalidad:** Permite analizar la recencia de clientes a nivel anual y observar si hay desplazamientos en la última compra (indicador de retención o pérdida de clientes).

### Cálculo o lógica de la medida
- **Qué expresa:** Cambio anual en la recencia de las compras de clientes.
- **Lógica:**
  1. Agrupación por año de la *fecha de última compra* (jerarquía de fechas: año).
  2. Conteo o agregación de clientes cuya última compra corresponde a cada año.
  3. Cálculo de la *variación* anual como diferencia absoluta y/o porcentaje respecto al año anterior.

---

## Visual: Ranking de clientes y curva acumulada (Pareto)
- **Tipo:** gráfico combinado (barras de importe + línea de % acumulado)
- **Qué muestra:** Ordenación de clientes por *importe total facturado*, indicando además:
  - *Porcentaje de clientes acumulado*.
  - *Importe facturado acumulado* y *porcentaje facturado acumulado*.
  - *Clasificación ABC* que segmenta clientes según su contribución al total.
- **Funcionalidad:** Identifica clientes clave (top contributors), muestra la concentración de ventas (curva de Pareto) y facilita la segmentación ABC para priorizar acciones comerciales.

### Cálculo o lógica de la medida
- **Qué expresa:** Ranking y acumulación de facturación para definir prioridades comerciales.
- **Lógica:**
  1. Ordenar clientes por *importe total facturado* en orden descendente.
  2. Calcular *importe facturado acumulado* sumando progresivamente los importes ordenados.
  3. Calcular *% facturado acumulado* = Importe facturado acumulado / Importe facturado total del conjunto.
  4. Calcular *% clientes acumulado* como relación del número de clientes acumulados respecto al total de clientes.
  5. Asignar *clasificación ABC* según umbrales de contribución acumulada (por ejemplo: A: hasta 80% del facturado, B: siguiente 15%, C: resto) — los umbrales pueden adaptarse a la política de la compañía.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *empresas* o sociedades presentes en el modelo.
- **Funcionalidad:** Filtra todo el informe por empresa, indispensable en entornos multi-legal/empresa para analizar ventas por entidad.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de *plantas* (centros logísticos o de producción).
- **Funcionalidad:** Permite segmentar la información por centro físico, útil para analizar rendimiento por ubicación operativa.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario del modelo.
- **Funcionalidad:** Filtra las visualizaciones por año fiscal o natural, usado para comparativas anuales y para activar cálculos de periodo.

---

## Visual: Indicador YTD (Año a la fecha)
- **Tipo:** selector / indicador lógico
- **Qué muestra:** Estado que activa el cálculo *Año a la fecha* (YTD) para las métricas temporales.
- **Funcionalidad:** Cuando está activo, las medidas temporales (como facturación) se calculan acumuladas desde inicio de año hasta la fecha seleccionada; cuando está desactivado, las medidas muestran valores del periodo completo seleccionado. Sirve para comparar rendimiento parcial del año frente al mismo periodo de años anteriores.

### Cálculo o lógica de la medida
- **Qué expresa:** Cambio del alcance temporal de las métricas entre acumulado YTD y periodo completo.
- **Lógica:**
  1. Si el selector YTD está activo, filtrar las fechas desde el 1 de enero del año seleccionado hasta la fecha final del filtro.
  2. Aplicar el filtro resultante a las medidas de facturación y resto de KPIs para obtener acumulados YTD.
  3. Si está inactivo, respetar el periodo exactamente tal y como se haya seleccionado en los filtros de fecha.

---