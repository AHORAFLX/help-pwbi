## Visual: Clientes por patrón de compra
- **Tipo:** visual (tabla o matriz con segmentación)
- **Qué muestra:** Lista de clientes con su clasificación según patrón de compra: compran solo A, solo B, compran A y B, u otros estados.  
- **Funcionalidad:** Permite identificar y filtrar clientes por comportamiento de compra para comparar su impacto en ventas. La selección en este visual aplica un filtro al resto de la página.

### Cálculo o lógica de la medida
- **Qué expresa:** Clasificación categórica del cliente en función de si ha comprado producto/conjunto A, B, ambos o ninguno.
- **Lógica:**  
  1. Evaluar la presencia de ventas del conjunto A por cliente.  
  2. Evaluar la presencia de ventas del conjunto B por cliente.  
  3. Asignar la etiqueta correspondiente: *Solo A*, *Solo B*, *A y B* o *Sin compras*.

---

## Visual: Tipo de factura
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de tipos de documento comercial (por ejemplo: factura, abono, rectificativa).
- **Funcionalidad:** Filtra todas las visualizaciones de la página según el tipo de documento seleccionado, permitiendo analizar exclusivamente facturación o documentos específicos.

---

## Visual: Filtro A — Familias (nivel 1–5)
- **Tipo:** selector jerárquico (slicer)
- **Qué muestra:** Niveles de familia de artículos (desde Nivel 1 hasta Nivel 5) para el conjunto A.
- **Funcionalidad:** Define el conjunto A de productos sobre el que se centra el análisis comparativo. Permite seleccionar una o varias familias en distintos niveles jerárquicos para filtrar datos de ventas y análisis por familia.

---

## Visual: Filtro A — Artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos individuales pertenecientes al conjunto A.
- **Funcionalidad:** Permite afinar la selección del conjunto A hasta el nivel de artículo para comparar venta de artículos concretos entre conjuntos.

---

## Visual: Selector de cliente
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de clientes para filtrar análisis a nivel de cliente.
- **Funcionalidad:** Permite centrar el análisis en uno o varios clientes, afectando todas las visualizaciones de la página.

---

## Visual: Selector de año
- **Tipo:** selector (slicer)
- **Qué muestra:** Años disponibles en el calendario de ventas.
- **Funcionalidad:** Filtra los datos por año, habilitando comparativas anuales y activando cálculos de acumulado por año cuando proceda.

---

## Visual: Selector de representante
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de representantes comerciales.
- **Funcionalidad:** Filtra ventas y métricas por representante para analizar rendimiento por agente comercial.

---

## Visual: Selector de empresa
- **Tipo:** selector (slicer)
- **Qué muestra:** Empresas del grupo o entidades analizadas.
- **Funcionalidad:** Permite filtrar el informe por la entidad jurídica o centro de facturación relevante.

---

## Visual: Filtro B — Familias (nivel 1–5)
- **Tipo:** selector jerárquico (slicer)
- **Qué muestra:** Niveles de familia de artículos (desde Nivel 1 hasta Nivel 5) para el conjunto B.
- **Funcionalidad:** Define el conjunto B de productos para realizar comparativas frente al conjunto A. Permite seleccionar familias en distintos niveles para comparar rendimiento por grupo de producto.

---

## Visual: Selector de planta
- **Tipo:** selector (slicer)
- **Qué muestra:** Plantas o centros productivos/logísticos.
- **Funcionalidad:** Filtra las ventas y el inventario por planta para analizar origen o destino físico de las operaciones.

---

## Visual: Filtro B — Artículo
- **Tipo:** selector (slicer)
- **Qué muestra:** Lista de artículos individuales pertenecientes al conjunto B.
- **Funcionalidad:** Permite afinar la selección del conjunto B hasta el nivel de artículo para comparativas detalladas entre artículos de A y B.

---

## Visual: Selector de mes (nombre)
- **Tipo:** selector (slicer)
- **Qué muestra:** Meses del año por su nombre (enero, febrero, ...).
- **Funcionalidad:** Filtra datos por mes natural para análisis temporal por mes. Se usa en conjunto con el selector de año y con el indicador YTD para ver períodos específicos.

---

## Visual: Selector de provincia
- **Tipo:** selector (slicer)
- **Qué muestra:** Provincias de entrega o facturación.
- **Funcionalidad:** Filtra los datos geográficamente para comparar rendimiento por zona administrativa.

---

## Visual: Filtro facturada (sí/no)
- **Tipo:** selector (slicer / interruptor)
- **Qué muestra:** Estado de facturación de las líneas (facturada / no facturada).
- **Funcionalidad:** Permite incluir o excluir operaciones ya facturadas, facilitando análisis de facturación real frente a pedidos o albaranes pendientes.

---

## Visual: Facturación por familia de artículo
- **Tipo:** gráfico (barra / columna agrupada)
- **Qué muestra:** Importe total facturado por familia de artículo (Nivel 1) y la cantidad total vendida por cada familia.
- **Funcionalidad:** Identifica las familias con mayor contribución a la facturación y muestra volumen comercial. Se utiliza para priorizar familias, detectar oportunidades y comparar conjuntos A vs B cuando se aplican sus filtros.

### Cálculo o lógica de la medida
- **Qué expresa:** Agregados de negocio para *Importe facturado* y *Cantidad vendida* por familia.
- **Lógica:**  
  1. Filtrar transacciones aplicando los slicers activos (familias A/B, cliente, región, año, mes, tipo de factura, etc.).  
  2. Sumar el importe neto facturado por familia para obtener *Importe total facturado*.  
  3. Sumar las unidades vendidas por familia para obtener *Cantidad total*.  
  4. Presentar ambos valores en el mismo gráfico (por ejemplo, barras para importe y línea o etiqueta para cantidad) para facilitar la comparación relativa.

---

## Visual: Indicador Año a la Fecha (YTD)
- **Tipo:** visual (KPI / switch)
- **Qué muestra:** Indicador de acumulado del año hasta la fecha (YTD) aplicado a la métrica principal (facturación o cantidad).
- **Funcionalidad:** Permite alternar o visualizar los valores acumulados hasta la fecha en contraste con valores por periodo completo. Influye en cómo se interpretan los totales mostrados en la página.

---