# settings.py — plantilla para pbip2txt (v4)
# Rellena y guarda. Luego ejecuta:  python pbib2txt.py

CONFIG = {
    # Rutas
    "project": r"C:\Users\hcatalan\Documents\powerbi_estandar\ESTANDAR\2.COMPRAS.Report",   # carpeta raíz del proyecto PBIP
    "out": r"docs\generated",          # carpeta de salida (se crea si no existe)

    # Nombres de salida (contexto)
    "summary_pages_filename": "summary_pages.md",
    "measures_filename": "measures.md",

    # Filtrado de visuales (contexto)
    "exclude_visual_types": [
        "image", "shape", "textbox", "textBox", "button",
        "arrow", "oval", "rectangle", "line", "shapeMap"
    ],

    "page_order": { "mode": "alpha" },

    # Páginas a ignorar globalmente (no se incluyen en contexto ni en documentación final)
    "skip_pages_global": ["HUB", "PREDICCIONES"],

    "skip_visuals_without_fields": True,
    "include_slicers": True,  # si False, también se excluirán los slicers

    # Limpieza opcional al inicio de cada ejecución
    "clean": {
        "context": True,   # True -> borra *.md en docs/generated/context
        "final":   True,   # True -> borra *.md en docs/generated/final
    },

    # ===== LLM (documentación final por páginas y portada) =====
    "llm": {
        "enabled": True,   # ponlo a False para saltar la generación final
        # API Key: usa variable de entorno por seguridad (recomendado)
        "api_key_env": "OPENAI_API_KEY",
        # (opcional) API key directa si no quieres variable de entorno (no recomendado)
        "api_key": "",

        # Endpoint/modelo
        # Si usas OpenAI oficial, deja base_url a None. Para compatibilidad, también
        # se soporta un endpoint estilo OpenAI con /v1/chat/completions o /v1/responses.
        "base_url": None,               # ej.: "https://api.openai.com/v1"
        "model": "gpt-5-mini",          # ajusta al que uses

        # Parámetros de generación
        "temperature": 0.2,             # (se ignora automáticamente para gpt-5*)
        "max_tokens": 5000,             # mapeado a max_completion_tokens/max_output_tokens si es gpt-5*
        "timeout": 120,                 # segundos

        # Prompt principal (tal cual lo configuraste)
        "user_prompt": (
            "Quiero que, en base al contexto que te voy a pasar, crees una documentación profesional en Markdown sobre un informe de Power BI.\n\n"
            "Habla con certeza: no utilices expresiones como 'parece que' o 'por lo que interpreto'. Afirma con seguridad lo que se deduzca del contexto o del nombre de la página.\n\n"
            "Debes generar documentación funcional y descriptiva de cada página del informe. Explica para qué sirven las visualizaciones, qué información muestran y cómo se utilizan las medidas asociadas. Si una página tiene poca información, interpreta su función a partir de su nombre o del contexto global del informe.\n\n"
            "Estructura el documento en secciones por página, usando títulos (##) y subtítulos (###) si procede.\n\n"
            "Para cada visualización, usa un encabezado como:\n\n"
            "## Visual: NombreDelVisual (interpretalo, no lo pongas literal: FacAñoActual -> Facturado este año)\n\n"
            "Debajo, utiliza una lista con negritas para los atributos principales, siguiendo este patrón:\n\n"
            "- Tipo: KPI / gráfico / selector (slicer)\n"
            "- Qué muestra: Descripción clara y concisa.\n"
            "- Funcionalidad: Explicación de su uso práctico o su rol en el análisis.\n\n"
            "Si una visualización requiere detalle técnico adicional (como una medida DAX o una lógica funcional), incluye un bloque posterior con encabezado y lista:\n\n"
            "### Cálculo o lógica de la medida\n"
            "- Qué expresa: Explicación funcional.\n"
            "- Lógica: Pasos del cálculo o condiciones clave.\n\n"
            "Usa negritas, cursivas y listas ordenadas o no ordenadas según sea necesario. Separa bien las secciones con líneas en blanco.\n\n"
            "No uses tabulaciones ni espacios dobles al final de línea.\n\n"
            "No utilices nombres internos de campos o medidas si pueden interpretarse de forma funcional. Por ejemplo, en lugar de VENTAS.FactAñoActual, escribe Facturación del año actual.\n\n"
            "Responde SOLO con el Markdown final, sin introducir ni cerrar el texto con frases tipo 'aquí tienes'.\n\n"
            "No añadas conclusiones ni explicaciones adicionales fuera de la documentación.\n\n"
            "El documento debe poder renderizarse correctamente en MkDocs Material, sin dependencias HTML ni caracteres de tabulación.\n\n"
            "Genera una documentación funcional, clara y visualmente ordenada, con listas en Markdown correctamente anidadas y sin uso de tabulaciones. Prioriza la legibilidad y la consistencia del formato para que se vea perfecta en MkDocs Material.\n\n"
        ),

        # (Opcional) Prompt de sistema para sesgo de estilo (puedes dejarlo vacío)
        "system_prompt": "Eres un redactor técnico de BI que escribe documentación clara y profesional en español de España.",

        # ¿Qué medidas DAX se pasan a cada página?
        # - "page_referenced": solo las que la página referencia (recomendado)
        # - "all": todas las medidas
        "measures_scope": "page_referenced",

        # Formato de nombres de archivo por página
        "prefix_index_width": 2,  # NN-archivo.md

        # Portada del sitio (docs/index.md) generada con LLM
        "site_index": {
            "enabled": True,                     # genera docs/index.md con el LLM
            "target_relpath": "index.md",        # relativo a docs/
            "prompt": (
                "Quiero que, en base al contexto proporcionado, generes documentación profesional en Markdown para un informe de Power BI.\n\n"
                "Habla con certeza: no utilices expresiones como 'parece que' o 'por lo que interpreto'. Afirma con seguridad lo deducido del contexto o del nombre de la página.\n\n"
                "Responde SOLO con el Markdown final. No añadas introducciones ni cierres tipo 'aquí tienes'.\n\n"
                "REGLAS DE FORMATO (compatibles con MkDocs Material):\n"
                "- Cada gran bloque de contenido debe empezar con un encabezado de segundo nivel: ## 1) Título del bloque\n"
                "- Después de cada encabezado, deja SIEMPRE una línea en blanco.\n"
                "- Usa listas planas (un único nivel) con una LÍNEA EN BLANCO entre cada ítem de la lista para mejorar el espaciado visual.\n"
                "- Evita listas anidadas. Si necesitas subpuntos, crea una subsección con encabezado de tercer nivel (### Subtítulo) y usa de nuevo una lista plana con líneas en blanco entre ítems.\n"
                "- Si excepcionalmente debes anidar, termina el ítem padre con punto y deja una línea en blanco antes de los subítems.\n"
                "- Separa bloques mayores con un separador --- en una línea independiente y líneas en blanco alrededor.\n"
                "- No uses tabulaciones ni espacios dobles al final de línea. No insertes HTML.\n\n"
                "CONTENIDO Y ESTILO:\n"
                "- Prioriza la parte funcional: qué visualizaciones hay, qué muestran y cómo se usan. Explica medidas solo cuando aporte valor funcional.\n"
                "- No uses nombres internos de campos/medidas; expresa el significado funcional (por ejemplo, 'Facturación del año actual' en lugar de VENTAS.FactAñoActual).\n"
                "- Emplea negritas para etiquetas dentro de listas: Objetivo, Qué muestra, Funcionalidad, Audiencia, etc.\n"
                "- Mantén frases concisas. Un ítem de lista debe cubrir una idea principal.\n\n"
                "PLANTILLA A SEGUIR CUANDO PROCEDA:\n"
                "# Título general del informe\n\n"
                "Resumen breve en una o dos frases.\n\n"
                "---\n\n"
                "## 1) Resumen ejecutivo\n\n"
                "- Objetivo: frase clara.\n\n"
                "- Principales KPIs/ámbitos: listado breve y funcional.\n\n"
                "- Audiencia: dirección, analistas, operativa (si aplica).\n\n"
                "---\n\n"
                "## 2) Alcance y fuentes de datos\n\n"
                "- Alcance funcional: …\n\n"
                "- Fuentes de datos: …\n\n"
                "- Periodicidad/calidad: …\n\n"
                "---\n\n"
                "## 3) Estructura por páginas\n\n"
                "- Página A: descripción funcional.\n\n"
                "- Página B: descripción funcional.\n\n"
                "---\n\n"
                "## 4) Cómo usar el informe\n\n"
                "### Filtros principales y su uso\n"
                "- Ítem 1.\n\n"
                "- Ítem 2.\n\n"
                "### Navegación e interacciones\n"
                "- Ítem 1.\n\n"
                "- Ítem 2.\n\n"
                "### Lectura de KPIs y recomendaciones\n"
                "- Ítem 1.\n\n"
                "- Ítem 2.\n\n"
                "---\n\n"
                "## 5) Glosario breve\n\n"
                "- Término: definición breve.\n\n"
                "- Término: definición breve.\n\n"
                "FIN DE PLANTILLA.\n\n"
                "Asegúrate de cumplir estrictamente estas normas de encabezados, líneas en blanco y ausencia de listas anidadas para que el espaciado se vea correctamente en MkDocs Material.\n"



            ),
            # Qué contexto pasamos para construir la portada:
            "include_summary_pages": True,       # usa docs/generated/context/summary_pages.md
            "include_measures": True,            # más detalle global (si ves que se pasa de largo, cámbialo a False)
            "include_data_sources": False,       # añade lista concisa de orígenes (pon True si lo quieres)
            "include_roles": True,               # añade roles/RLS si hay
        },

        "partial_update": {
            "enabled": False,                 # True → solo se regeneran páginas seleccionadas
            # Lista de páginas a regenerar: admite
            #  - nombre exacto de la página (sin mayúsculas/acentos → indiferente)
            #  - slug de la página (p. ej. "facturacion")
            #  - índice 1-based como string o int (p. ej. 2 o "02")
            #  - nombre de archivo sin extensión ("02-facturacion")
            "pages": [
                # "FACTURACIÓN",
                # "DETALLE",
                # 2,
                # "03",
                # "03-detalle",
            ],
        },
        "images": {
            "enabled": True,
            "source_dir": r"docs\assets\report_images",
            "copy_to":   r"docs\assets\report_images",
            "extensions": ["png", "jpg", "jpeg", "webp", "svg"],
            "match_strategy": "slug_or_index",
            "max_per_page": 8,
            "alt_from_filename": True,
            "debug": True,

            # NUEVO: cómo insertar en el Markdown
            # - "auto":       (comportamiento actual) LLM intenta insertar; si no, fallback al final
            # - "prepend_first": inserta la PRIMERA imagen al inicio del .md, antes del texto del LLM
            # - "prepend_all":  inserta TODAS las imágenes al inicio del .md
            # - "append_all":   inserta TODAS al final (siempre), además del texto del LLM
            "insert_mode": "prepend_first",

            # Opcional: si True, además de insertar al principio, añade si quieres galería al final
            "always_append_gallery": False
        },
        "page_hints": {
            "GENERADOR INFORMES": (
                "Esta página es una herramienta de 'Autoservicio' (Self-Service BI) para construir informes a medida. "
                "IMPORTANTE: Genera ÚNICAMENTE la explicación de los tres pilares (Filas, Columnas, Selector) y cómo usarlos para crear informes. "
                "NO describas el resto de visualizaciones o gráficos individuales de esta página, ya que son dinámicos. "
                "Céntrate en:\n"
                "1) Filas Dinámicas (Derecha): Selector de dimensiones (Cliente, Empresa, País, etc.).\n"
                "2) Columnas Dinámicas (Debajo de filas): Selector de métricas y KPIs (Ventas, Margen, Pedidos, etc.).\n"
                "3) Selector de Visualización (Menú Superior): Pestañas para cambiar el formato (Matriz, Columnas, Circular, Líneas, Tabla).\n"
                "Lógica clave: El usuario cruza Filas y Columnas para crear su propia vista y luego elige el formato con el menú superior."
            ),
            "FINCONFIGURACION": (
                "Esta página es el panel de parametrización (backend/setup) del módulo financiero. "
                "No muestra importes, sino que permite mapear conceptos (Ventas, Activo, etc.) con códigos contables (Ej: 'A82', 'B64').\n"
                "Mecánica:\n"
                "1) Selectores de Entorno: Ejercicio fiscal y Esquemas de Balance/Resultados (NBS, NPG).\n"
                "2) Matriz de Parametrización: Menús desplegables para asignar códigos contables a cada concepto maestro.\n"
                "Propósito: Estructurar el modelo de datos. Esta página alimenta al resto de páginas financieras; "
                "los cambios aquí definen cómo se calcularán los KPIs de liquidez, rentabilidad y balances en todo el informe."
            )
        },

    },
}
