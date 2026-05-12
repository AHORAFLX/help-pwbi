# PB DocParser · PBIP → Markdown + Documentación con LLM + MkDocs Material

Genera documentación profesional (Markdown) de un proyecto **Power BI Project (PBIP)**:
1. Extrae **contexto** del informe (páginas, visualizaciones, medidas).
2. Crea **documentación por página** con un **LLM** (dividida en archivos).
3. Genera una **portada ejecutiva** (`docs/index.md`) con el LLM.
4. Sirve la documentación con **mkdocs-material** (look & feel corporativo).

---

## Requisitos

- **Python** 3.9+ (recomendado 3.10 o 3.11).
- Un proyecto **PBIP** (carpeta con `report.json` y modelo).
- **OpenAI API key** (u otro endpoint compatible con el API de OpenAI).
- Paquetes Python:
  - `openai>=1.0.0` (SDK nuevo; el script también funciona con `requests` si no lo instalas).
  - `requests`
  - `mkdocs`
  - `mkdocs-material`
  - *(opcional)* `mkdocs-git-revision-date-localized` (fecha de última actualización en las páginas).

> El script soporta modelos **GPT-4o** (Chat Completions) y **GPT-5** (Responses API).
> Con GPT-5 no se envía `temperature` y `max_tokens` se traduce a `max_completion_tokens`/`max_output_tokens`.

---

## Instalación rápida (Windows / PowerShell)

```powershell
# 1) Crear y activar un entorno virtual
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2) Instalar dependencias
pip install openai requests mkdocs mkdocs-material

# (opcional)
pip install mkdocs-git-revision-date-localized


## Ejecutar en local
mkdocs serve -a 127.0.0.1:8001