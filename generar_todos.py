#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_todos.py — Genera documentación para TODOS los informes Power BI
en la carpeta ESTANDAR/, uno tras otro, y construye un nav unificado.

Uso:
    python generar_todos.py

Requisitos:
    - Ejecutar desde C:\\Users\\hcatalan\\Documents\\bi\\
    - pbib2txt.py y settings.py en el mismo directorio
    - Variable OPENAI_API_KEY o api_key configurada en settings.py
"""

from __future__ import annotations
import copy
import re
import sys
from pathlib import Path

# ── Rutas base ────────────────────────────────────────────────────────────────
_HERE = Path(__file__).resolve().parent          # raíz del proyecto MkDocs
sys.path.insert(0, str(_HERE))                   # para importar pbib2txt

import pbib2txt  # noqa: E402  (import después de path)

# Carpeta con todas las subcarpetas de informes (*.Report)
ESTANDAR_ROOT = Path(r"C:\Users\hcatalan\Documents\powerbi_estandar\ESTANDAR")

# mkdocs.yml a actualizar
MKDOCS_YML = _HERE / "mkdocs.yml"


# ── Descubrimiento de informes ────────────────────────────────────────────────

def discover_report_folders() -> list[Path]:
    """Devuelve las carpetas *.Report ordenadas por su prefijo numérico."""
    if not ESTANDAR_ROOT.exists():
        print(f"ERROR: No existe ESTANDAR_ROOT: {ESTANDAR_ROOT}")
        return []
    folders = sorted(
        [
            d for d in ESTANDAR_ROOT.iterdir()
            if d.is_dir()
            and re.match(r"^\d+\.", d.name)
            and d.name.lower().endswith(".report")
        ],
        key=lambda d: d.name.lower(),
    )
    return folders


# ── Nav unificado ─────────────────────────────────────────────────────────────

def _nav_entries_for_report(
    report_name: str,
    report_slug: str,
    out_final: Path,
    slug_to_page: dict[str, str],
) -> list[str]:
    """Genera las líneas YAML del nav para UN informe."""
    base = f"generated/{report_slug}/final"
    lines = [f"  - {report_name}:", f"    - Portada: {base}/index.md"]
    md_files = sorted(
        [p for p in out_final.glob("*.md") if p.name.lower() != "index.md"],
        key=lambda x: x.name.lower(),
    )
    for md in md_files:
        label = slug_to_page.get(md.name)
        if not label:
            stem = re.sub(r"^\d+-(?:[cv]-)?", "", md.stem)
            label = stem.replace("-", " ").replace("_", " ").title()
        lines.append(f"    - {label}: {base}/{md.name}")
    return lines


def update_full_nav(
    all_reports: list[tuple[str, str, Path, dict[str, str]]]
) -> None:
    """
    Reescribe el bloque nav: de mkdocs.yml con TODOS los informes.
    all_reports: list of (report_name, report_slug, out_final, slug_to_page)
    """
    if not MKDOCS_YML.exists():
        print(f"AVISO: No se encontró mkdocs.yml en {MKDOCS_YML}")
        return

    raw = MKDOCS_YML.read_text(encoding="utf-8")
    lines = raw.splitlines()

    nav_start = nav_end = None
    in_nav = False
    for idx, line in enumerate(lines):
        if re.match(r"^nav\s*:", line):
            nav_start = idx
            in_nav = True
            continue
        if in_nav:
            stripped = line.strip()
            if stripped == "" or (
                line and not line[0].isspace() and not stripped.startswith("#")
            ):
                nav_end = idx
                break

    if nav_start is None:
        print("AVISO: No se encontró 'nav:' en mkdocs.yml. Nav no actualizado.")
        return
    if nav_end is None:
        nav_end = len(lines)

    new_nav = ["nav:", "  - Inicio: index.md"]
    for report_name, report_slug, out_final, slug_to_page in all_reports:
        new_nav += _nav_entries_for_report(
            report_name, report_slug, out_final, slug_to_page
        )

    new_lines = lines[:nav_start] + new_nav + lines[nav_end:]
    MKDOCS_YML.write_text("\n".join(new_lines) + "\n", encoding="utf-8")

    names = ", ".join(r[0] for r in all_reports)
    print(f"\n✓ mkdocs.yml nav actualizado — {len(all_reports)} informe(s): {names}")


def generate_global_index(
    all_reports: list[tuple[str, str, Path, dict]]
) -> None:
    """Genera docs/index.md con una landing page que enlaza todos los informes."""
    docs_root = _HERE / "docs"
    lines = [
        "# Documentación de Informes Power BI",
        "",
        "Portal de documentación técnica de todos los informes de Power BI.",
        "",
        "---",
        "",
        "## Informes disponibles",
        "",
    ]
    for report_name, report_slug, _, _ in all_reports:
        lines.append(
            f"- **[{report_name}](generated/{report_slug}/final/index.md)**"
        )
    lines.append("")
    target = docs_root / "index.md"
    pbib2txt.write_text(target, "\n".join(lines))
    print(f"✓ docs/index.md generado con {len(all_reports)} enlace(s).")


# ── Orquestador principal ─────────────────────────────────────────────────────

def main() -> None:
    folders = discover_report_folders()
    if not folders:
        print("No se encontraron carpetas *.Report. Revisa ESTANDAR_ROOT.")
        sys.exit(1)

    print(f"Informes encontrados ({len(folders)}):")
    for f in folders:
        print(f"  · {f.name}")

    # Cargar config base desde settings.py (reutiliza API key, prompts, etc.)
    settings_path = _HERE / "settings.py"
    base_cfg = pbib2txt.load_settings(settings_path)

    # Desactivar actualización individual de nav y portada global por informe
    base_cfg["_skip_nav_update"] = True
    llm_cfg = base_cfg.get("llm") or {}
    si = llm_cfg.get("site_index") or {}
    si["enabled"] = False          # la portada global la generamos nosotros
    llm_cfg["site_index"] = si
    base_cfg["llm"] = llm_cfg

    all_reports: list[tuple[str, str, Path, dict[str, str]]] = []
    errors: list[str] = []

    for folder in folders:
        report_name = pbib2txt._infer_report_name(folder)
        report_slug = report_name.lower()
        out_rel = f"docs\\generated\\{report_slug}"
        out_final = (_HERE / "docs" / "generated" / report_slug / "final").resolve()

        print(f"\n{'='*60}")
        print(f"  Procesando: {report_name}  ({folder.name})")
        print(f"{'='*60}")

        cfg = copy.deepcopy(base_cfg)
        cfg["project"] = str(folder)
        cfg["out"] = str(_HERE / "docs" / "generated" / report_slug)

        try:
            pbib2txt.main(cfg_override=cfg, show_usage=False)
        except Exception as exc:
            import traceback
            print(f"\nERROR procesando '{report_name}': {exc}")
            traceback.print_exc()
            errors.append(report_name)
            continue

        # Construir mapa slug->nombre para el nav
        slug_to_page: dict[str, str] = {}
        if out_final.exists():
            # Reconstruir el índice de nombres desde los archivos generados
            idx_width = int((cfg.get("llm") or {}).get("prefix_index_width", 2))
            # Aprovechamos que pbib2txt ya escribió los archivos con el slug
            for md in out_final.glob("*.md"):
                if md.name.lower() == "index.md":
                    continue
                # El stem ya es el slug — usamos título capitalizado como fallback
                stem = re.sub(r"^\d+-(?:[cv]-)?", "", md.stem)
                slug_to_page[md.name] = stem.replace("-", " ").replace("_", " ").title()

        all_reports.append((report_name, report_slug, out_final, slug_to_page))

    # ── Nav unificado y portada global ───────────────────────────────────────
    if all_reports:
        update_full_nav(all_reports)
        generate_global_index(all_reports)

    # ── Resumen ──────────────────────────────────────────────────────────────
    print(f"\n{'='*60}")
    print(f"  COMPLETADO: {len(all_reports)} informe(s) generado(s).")
    if errors:
        print(f"  ERRORES en: {', '.join(errors)}")
    print(f"{'='*60}")
    print("  Ejecuta:  python -m mkdocs serve  para visualizar.")

    # ── Resumen de consumo total ─────────────────────────────────────────────
    pbib2txt.print_usage_summary()


if __name__ == "__main__":
    main()
