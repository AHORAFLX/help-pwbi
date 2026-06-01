#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Multi-Report Orchestrator for pb_docparser — v1.0

Escanea todos los directorios *.Report dentro del directorio raíz configurado,
los documenta en paralelo utilizando pbib2txt de forma aislada, y compila
una navegación global y un portal centralizado en MkDocs.
"""

import os
import re
import sys
import json
import shutil
from pathlib import Path
from typing import Any, Dict, List, Tuple, Optional

# Aseguramos que la carpeta raíz del script esté en el path de importación
sys.path.append(str(Path(__file__).resolve().parent))
import pbib2txt


def read_text(path: Path) -> str:
    with path.open('r', encoding='utf-8-sig', errors='ignore') as f:
        return f.read()


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8') as f:
        f.write(text)


def extract_page_title(md_file_path: Path) -> str:
    """Extrae el primer encabezado # o ## del markdown como título de página, limpiando prefijos redundantes."""
    if md_file_path.exists():
        try:
            with md_file_path.open("r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    line = line.strip()
                    if line.startswith("# ") or line.startswith("## "):
                        title = line.split(" ", 1)[1].strip()
                        # Quitar prefijos redundantes tipo "Página:", "Visual:", "Página " o "Visual "
                        title = re.sub(r"^(P[áa]gina\s*:\s*|P[áa]gina\s+|Visual\s*:\s*|Visual\s+)", "", title, flags=re.IGNORECASE)
                        return title
        except Exception:
            pass
    # Fallback si no encuentra encabezado
    name = md_file_path.stem
    name = re.sub(r"^\d+[-_]*", "", name)  # Quita prefijos tipo 01-
    return name.replace("-", " ").replace("_", " ").title()


def update_mkdocs_yml(reports_info: List[Dict[str, Any]]) -> None:
    """
    Lee mkdocs.yml, reconstruye dinámicamente la sección de navegación (nav)
    con todos los informes escaneados y sus respectivas páginas, y guarda los cambios.
    """
    yml_path = Path("mkdocs.yml")
    if not yml_path.exists():
        print("ADVERTENCIA: No se encontró mkdocs.yml, no se pudo actualizar la navegación.")
        return

    content = read_text(yml_path)

    # 1. Conservar todo lo que esté antes de la clave 'nav:'
    lines = content.splitlines()
    nav_start_idx = -1
    for idx, line in enumerate(lines):
        if line.strip().startswith("nav:"):
            nav_start_idx = idx
            break

    if nav_start_idx != -1:
        base_lines = lines[:nav_start_idx]
    else:
        base_lines = lines

    # 2. Reconstruir bloque de navegación (nav)
    nav_lines = ["nav:", "  - Inicio: index.md"]
    
    for rep in sorted(reports_info, key=lambda x: x["name"]):
        rep_name = rep["name"]
        final_dir = Path("docs") / "generated" / rep_name / "final"
        
        rep_nav = [
            f"  - {rep_name}:",
            f"      - Resumen Ejecutivo: generated/{rep_name}/index.md"
        ]
        
        # Buscar todas las páginas .md del informe final
        if final_dir.exists():
            pages = sorted([p for p in final_dir.glob("*.md") if p.name.lower() != "index.md"],
                           key=lambda x: x.name.lower())
            
            if pages:
                rep_nav.append("      - Páginas del Informe:")
                for p in pages:
                    title = extract_page_title(p)
                    # Escapar comillas dobles y envolver el título en comillas para evitar errores de YAML si contiene ":" o caracteres especiales
                    title_escaped = title.replace('"', '\\"')
                    # Convertir ruta relativa para mkdocs (sin docs/)
                    rel_p = str(p.relative_to(Path("docs"))).replace("\\", "/")
                    rep_nav.append(f'          - "{title_escaped}": {rel_p}')
        
        nav_lines.extend(rep_nav)

    # Combinar y guardar
    new_yml = "\n".join(base_lines) + "\n" + "\n".join(nav_lines) + "\n"
    write_text(yml_path, new_yml)
    print("Navegación de mkdocs.yml actualizada exitosamente de forma dinámica.")


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    here = Path(__file__).resolve().parent
    settings_path = here / 'settings.py'
    
    if not settings_path.exists():
        print(f"ERROR: No se encontró settings.py en {here}. Ejecuta primero pbib2txt.py para generarlo.")
        sys.exit(1)

    # Cargar la configuración base desde settings.py
    cfg_base = pbib2txt.load_settings(settings_path)
    
    # Obtener el directorio raíz a escanear (el padre del proyecto configurado)
    configured_project = Path(cfg_base.get("project", ".")).resolve()
    root_dir = configured_project.parent

    print(f"=== ORQUESTRADOR MULTI-INFORME ===")
    print(f"Directorio raíz de escaneo: {root_dir}")

    # Descubrir directorios de informes (.Report)
    report_dirs = sorted([d for d in root_dir.iterdir() if d.is_dir() and d.name.lower().endswith(".report")],
                         key=lambda x: x.name.lower())

    if not report_dirs:
        print(f"ERROR: No se encontraron subcarpetas *.Report en {root_dir}")
        sys.exit(1)

    print(f"Se descubrieron {len(report_dirs)} informes para documentar:")
    for d in report_dirs:
        print(f"  -> {d.name}")
    print("==================================")

    processed_reports = []

    for report_dir in report_dirs:
        # Extraer nombre descriptivo (ej: 1.VENTAS)
        report_name = report_dir.name
        if report_name.lower().endswith(".report"):
            report_name = report_name[:-7]

        print(f"\n[Multi-Orquestador] Procesando informe: {report_name}...")

        # Clonar configuración base y personalizar para este informe
        cfg = json.loads(json.dumps(cfg_base))  # Clonación profunda básica
        
        cfg["project"] = str(report_dir)
        cfg["out"] = f"docs/generated/{report_name}"
        
        # Sobrescribir la ruta de la portada para evitar sobreescritura global
        if "llm" in cfg and "site_index" in cfg["llm"]:
            cfg["llm"]["site_index"]["target_relpath"] = f"{report_name}/index.md"

        # Re-inicializar directorios limpios si aplica
        clean_cfg = cfg.get("clean", {}) or {}
        out_root = Path(cfg["out"]).resolve()
        
        if clean_cfg.get("context", False):
            pbib2txt._clean_dir(out_root / 'context', patterns=("*.md",))
        if clean_cfg.get("final", False):
            pbib2txt._clean_dir(out_root / 'final', patterns=("*.md",))

        # Ejecutar el parser y generación por página (con ThreadPool y Caché integrados)
        try:
            pbib2txt.main(cfg)
            
            # Post-procesamiento para asegurar un título ejecutivo profesional
            executive_file = out_root / 'index.md'
            if executive_file.exists():
                text = read_text(executive_file)
                # Extraer nombre limpio y formateado para el título
                clean_name = re.sub(r"^\d+[-_\.]*", "", report_name).strip()
                if clean_name.upper() == "CRM":
                    clean_name = "CRM"
                else:
                    clean_name = clean_name.title()
                professional_title = f"# Resumen Ejecutivo - {clean_name}"
                
                # Reemplazar el primer encabezado H1 con el título profesional
                lines = text.splitlines()
                replaced = False
                for i, l in enumerate(lines[:5]):  # Buscar en las primeras 5 líneas
                    if l.startswith("# "):
                        lines[i] = professional_title
                        replaced = True
                        break
                if not replaced:
                    lines.insert(0, professional_title + "\n")
                
                write_text(executive_file, "\n".join(lines))
            
            processed_reports.append({
                "name": report_name,
                "path": report_dir,
                "out_final": out_root / 'final'
            })
            print(f"[OK] Informe '{report_name}' documentado con exito.")
        except Exception as e:
            print(f"[ERROR] Al procesar informe '{report_name}': {e}")
            continue

    # 4. Generar Portada Global (docs/index.md) - PRE-FABRICADA y actualizada dinámicamente
    index_path = Path("docs/index.md")
    print("\n[Multi-Orquestador] Generando portada global pre-fabricada en docs/index.md...")
    global_cover_lines = [
        "# CUADROS ESTÁNDAR",
        "",
        "Bienvenido al portal centralizado de Business Intelligence. Aquí encontrarás la documentación funcional, lógica de negocio y glosarios de todos los cuadros de mando corporativos de **Power BI**.",
        "",
        "---",
        "",
        "## Cuadros de Mando Disponibles",
        "",
        "| Informe / Dashboard | Estado | Portada Ejecutiva | Páginas del Informe |",
        "| :--- | :---: | :---: | :---: |"
    ]

    for rep in sorted(processed_reports, key=lambda x: x["name"]):
        rep_name = rep["name"]
        global_cover_lines.append(
            f"| **{rep_name}** | 🟢 Activo | [Ver Portada](generated/{rep_name}/index.md) | [Ver Páginas](generated/{rep_name}/final/index.md) |"
        )

    global_cover_lines.extend([
        "",
        "---",
        "",
        "### Cómo navegar por la documentación",
        "- Utiliza el **menú lateral** para explorar cada cuadro de mando y ver el desglose funcional de sus páginas.",
        "- Cada página de documentación detalla las **visualizaciones**, las **fuentes de datos** y las **fórmulas de cálculo DAX** de cada KPI.",
        "- Puedes alternar entre **Modo Claro** y **Modo Oscuro** usando el interruptor en la barra superior.",
        ""
    ])

    write_text(index_path, "\n".join(global_cover_lines))
    print("Portada global pre-fabricada (docs/index.md) creada y actualizada con éxito.")

    # 5. Actualizar mkdocs.yml
    print("\n[Multi-Orquestador] Actualizando navegación en mkdocs.yml...")
    update_mkdocs_yml(processed_reports)

    print("\n=== ¡ORQUESTRACIÓN MULTI-INFORME COMPLETADA CON ÉXITO! ===")
    print("Lanza la web interactiva con: python -m mkdocs serve -a 127.0.0.1:8001")


if __name__ == "__main__":
    main()
