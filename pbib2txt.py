#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PBIP → Contexto + Documentación final con LLM (por páginas) + Portada LLM — v4.6

Novedades v4.6:
- PBIR: cuando se detecta, el orden de páginas SIEMPRE se toma de definition/pages/pages.json,
  ignorando settings["page_order"]. (Señalamos la fuente con rs._order_source='pbir_pages_json'.)
- Mantenemos fallback seguro si pages.json no aporta orden utilizable.

Histórico:
- v4.5: Soporte PBIR (definition/pages/pages.json, page.json, visuals/*/visual.json).
- v4.4: Heurística formato split; orden desde secciones/config; etc.
"""

from __future__ import annotations
import unicodedata
import importlib.util
import json
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# Global para rastreo de consumo (tokens)
USAGE_STATS = {
    "prompt_tokens": 0,
    "completion_tokens": 0,
    "total_tokens": 0,
    "models": set()
}

def print_usage_summary():
    """Imprime un resumen del consumo de tokens y modelos usados."""
    if USAGE_STATS["total_tokens"] > 0:
        print("\n" + "="*40)
        print("RESUMEN DE CONSUMO LLM (TOTAL ACUMULADO)")
        print("="*40)
        print(f"Modelo(s) usado(s): {', '.join(sorted(USAGE_STATS['models']))}")
        print(f"Tokens de entrada (prompt):   {USAGE_STATS['prompt_tokens']}")
        print(f"Tokens de salida (completion): {USAGE_STATS['completion_tokens']}")
        print(f"Total tokens gastados:         {USAGE_STATS['total_tokens']}")
        print("="*40 + "\n")

# =============================
# Utilidades
# =============================

def read_text(path: Path) -> str:
    with path.open('r', encoding='utf-8-sig', errors='ignore') as f:
        return f.read()

def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8') as f:
        f.write(text)

def md_escape(s: str) -> str:
    return (s or "").replace("|", "\\|")

def slugify(name: str) -> str:
    # Normaliza a NFD y elimina diacríticos (acentos) para URLs limpias
    s = unicodedata.normalize("NFD", (name or ""))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.lower()
    s = re.sub(r"[^\w\s-]", "", s, flags=re.U)
    s = re.sub(r"\s+", "-", s, flags=re.U).strip("-")
    s = re.sub(r"-{2,}", "-", s)
    return s or "pagina"

def norm_page(s: Optional[str]) -> str:
    return re.sub(r"\s+", " ", (s or "").strip())

def redacted(s: str) -> str:
    if not s:
        return s or ""
    patterns = [
        r"(?i)(password\s*=)\s*[^;\s]+",
        r"(?i)(pwd\s*=)\s*[^;\s]+",
        r"(?i)(AccountKey\s*=)\s*[^;\s]+",
        r"(?i)(SharedAccessSignature\s*=)\s*[^;\s]+",
        r"(?i)(aws_secret_access_key\s*=)\s*[^;\s]+",
        r"(?i)(client_secret\s*=)\s*[^;\s]+",
    ]
    out = s
    for pat in patterns:
        out = re.sub(pat, lambda m: m.group(1) + "******", out)
    return out

def _clean_dir(path: Path, patterns=("*.md",)):
    if not path.exists():
        return
    for pat in patterns:
        for f in path.glob(pat):
            try:
                f.unlink()
            except Exception:
                pass

def load_json_tolerant(path: Path) -> Optional[Any]:
    raw = read_text(path)
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        fixed = re.sub(r",\s*([}\]])", r"\1", raw)
        try:
            return json.loads(fixed)
        except Exception:
            return None

def _get_str_safe(d: dict, key: str, default: str = "") -> str:
    if not isinstance(d, dict):
        return default
    v = d.get(key, default)
    if v is Ellipsis or v is ... or v is None:
        return default
    return v if isinstance(v, str) else default

def _warn_ellipsis_in_cfg(obj, path="CONFIG"):
    try:
        for k, v in (obj.items() if isinstance(obj, dict) else []):
            if v is Ellipsis or v is ...:
                print(f"ADVERTENCIA: {path}['{k}'] contiene '...' sin comillas. Cámbialo por string o None.")
            elif isinstance(v, dict):
                _warn_ellipsis_in_cfg(v, f"{path}['{k}']")
    except Exception:
        pass

def _alt_from_filename(stem: str) -> str:
    s = re.sub(r"^\d+[-_]*", "", stem)  # quita prefijos tipo 01-
    s = s.replace("_", " ").replace("-", " ").strip()
    return s.capitalize() or "Captura"

# =============================
# Descubrimiento de ficheros
# =============================

def discover_files(root: Path) -> Dict[str, Any]:
    """
    Descubre:
      - TMDL (.tmdl) o DataModelSchema / model.bim
      - report.json (legacy)
      - Carpeta PBIR: .../definition/ con pages/
    """
    found: Dict[str, Any] = {}
    tmdl_candidates: List[Path] = []
    model_json_candidates: List[Path] = []
    report_candidates: List[Path] = []
    connection_candidates: List[Path] = []
    pbir_definition_dirs: List[Path] = []

    for p in root.rglob("*"):
        if p.is_dir():
            if p.name.lower() == "definition" and (p / "pages").exists():
                pbir_definition_dirs.append(p)
            continue

        name_lower = p.name.lower()
        suf = p.suffix.lower()

        if suf == ".tmdl":
            tmdl_candidates.append(p)
        if name_lower in {"datamodelschema.json", "model.bim"}:
            model_json_candidates.append(p)
        if name_lower in {"report.json", "layout.json"}:
            report_candidates.append(p)
        if name_lower in {"connections.json", "datasources.json", "data sources.json"}:
            connection_candidates.append(p)

    if tmdl_candidates:
        def tmdl_key(x: Path) -> tuple:
            s = str(x).replace("\\", "/").lower()
            bias = -1 if "/dataset/model/" in s else 0
            return (bias, s)
        found["model_tmdl_list"] = sorted(tmdl_candidates, key=tmdl_key)

    if "model_tmdl_list" not in found and model_json_candidates:
        found["model_json"] = sorted(model_json_candidates, key=lambda x: str(x).lower())[0]

    for cand in report_candidates:
        js = load_json_tolerant(cand)
        if isinstance(js, dict) and any(k in js for k in ("sections", "Sections", "visualContainers")):
            found["report_json"] = cand
            break
    if 'report_json' not in found:
        for p in root.rglob("*.json"):
            js = load_json_tolerant(p)
            if isinstance(js, dict) and ("sections" in js or "Sections" in js):
                found["report_json"] = p
                break

    if connection_candidates:
        found["connections_json"] = connection_candidates[0]

    if pbir_definition_dirs:
        def _score(d: Path) -> Tuple[int, str]:
            up = d.parent
            score = 0
            if up.name.lower().endswith(".report"):
                score -= 10
            return (score, str(d).lower())
        found["pbir_definition_dir"] = sorted(pbir_definition_dirs, key=_score)[0]

    return found

# =============================
# Modelo (TMSL/TMDL)
# =============================

@dataclass
class Measure:
    table: str
    name: str
    expression: str
    display_folder: Optional[str] = None
    description: Optional[str] = None

@dataclass
class Column:
    table: str
    name: str
    data_type: Optional[str] = None
    is_hidden: Optional[bool] = None

@dataclass
class Relationship:
    from_table: str
    from_column: str
    to_table: str
    to_column: str
    cross_filter: Optional[str] = None
    is_active: Optional[bool] = None

@dataclass
class Role:
    name: str
    filter_expression: Optional[str] = None

@dataclass
class ModelSummary:
    tables: Dict[str, List[Column]] = field(default_factory=dict)
    measures: List[Measure] = field(default_factory=list)
    relationships: List[Relationship] = field(default_factory=list)
    roles: List[Role] = field(default_factory=list)
    expressions: Dict[str, str] = field(default_factory=dict)
    partitions_m: Dict[str, List[str]] = field(default_factory=dict)
    data_sources: List[Dict[str, Any]] = field(default_factory=list)

def parse_model_json(path: Path) -> ModelSummary:
    js = load_json_tolerant(path)
    if not isinstance(js, dict):
        raise ValueError(f"No se pudo parsear JSON del modelo: {path}")
    model = js.get("model", js)
    ms = ModelSummary()

    for t in model.get("tables", []):
        tname = t.get("name") or t.get("tableName") or "<SinNombre>"
        for c in t.get("columns", []):
            ms.tables.setdefault(tname, []).append(Column(
                table=tname,
                name=c.get("name", "<SinNombre>"),
                data_type=c.get("dataType"),
                is_hidden=c.get("isHidden"),
            ))
        for m in t.get("measures", []):
            ms.measures.append(Measure(
                table=tname,
                name=m.get("name", "<SinNombre>"),
                expression=m.get("expression", ""),
                display_folder=m.get("displayFolder"),
                description=m.get("description"),
            ))
        for p in t.get("partitions", []):
            expr = (p.get("source", {}) or {}).get("expression")
            if expr:
                ms.partitions_m.setdefault(tname, []).append(expr)

    for r in model.get("relationships", []):
        ms.relationships.append(Relationship(
            from_table=r.get("fromTable") or r.get("fromTableName") or "",
            from_column=r.get("fromColumn") or r.get("fromColumnName") or "",
            to_table=r.get("toTable") or r.get("toTableName") or "",
            to_column=r.get("toColumn") or r.get("toColumnName") or "",
            cross_filter=r.get("crossFilteringBehavior") or r.get("crossFilterDirection"),
            is_active=r.get("isActive"),
        ))

    for role in model.get("roles", []):
        filt = None
        parts = []
        for it in role.get("tablePermissions", []) or []:
            if it.get("filterExpression"):
                parts.append(it["filterExpression"])
        if parts:
            filt = " AND\n".join(parts)
        ms.roles.append(Role(name=role.get("name", "<SinNombre>"), filter_expression=filt))

    for ex in model.get("expressions", []):
        if isinstance(ex, dict) and ex.get("name") and ex.get("expression"):
            ms.expressions[ex["name"]] = ex["expression"]

    for ds in model.get("dataSources", []):
        keep = {k: ds.get(k) for k in ("name", "type")}
        conn = ds.get("connectionDetails") or ds.get("connectionString")
        if isinstance(conn, dict):
            addr = conn.get("address", {})
            keep["server"] = addr.get("server") or addr.get("serverName")
            keep["database"] = addr.get("database") or addr.get("databaseName")
            keep["protocol"] = conn.get("protocol")
        elif isinstance(conn, str):
            keep["connectionString"] = redacted(conn)
        ms.data_sources.append(keep)

    return ms

# --- TMDL (.tmdl) ---
_TMDL_TABLE_RE = re.compile(r"(?m)^\s*table\s+'([^']+)'\s*\{\s*$")
_TMDL_COLUMN_RE = re.compile(r"(?m)^\s*column\s+'([^']+)'\s*:\s*([A-Za-z0-9_\.]+).*?$")
_TMDL_MEASURE_RE = re.compile(r"(?m)^\s*measure\s+'([^']+)'\s*=\s*(.+?)(?:(?=\n\s*(measure|column|table|relationship|role)\b)|\Z)", re.S)
_TMDL_REL_RE = re.compile(r"(?m)^\s*relationship\s+'[^']*'\s*\{\s*from\s*=\s*'([^']+)'.'([^']+)'\s*;\s*to\s*=\s*'([^']+)'.'([^']+)'\s*;\s*(?:crossFilteringBehavior\s*=\s*([A-Za-z]+)\s*;)?\s*(?:isActive\s*=\s*(true|false)\s*;)?[\s\S]*?\}\s*$")
_TMDL_ROLE_RE = re.compile(r"(?m)^\s*role\s+'([^']+)'\s*\{[\s\S]*?filter\s*=\s*\((.+?)\)\s*;[\s\S]*?\}\s*$")

def parse_model_tmdl(paths: List[Path]) -> ModelSummary:
    txt = "\n\n".join(read_text(p) for p in paths)
    ms = ModelSummary()

    current_table: Optional[str] = None
    for line in txt.splitlines():
        mt = _TMDL_TABLE_RE.match(line)
        if mt:
            current_table = mt.group(1)
            ms.tables.setdefault(current_table, [])
            continue
        mc = _TMDL_COLUMN_RE.match(line)
        if mc and current_table:
            ms.tables[current_table].append(Column(
                table=current_table,
                name=mc.group(1),
                data_type=mc.group(2)
            ))

    for mm in _TMDL_MEASURE_RE.finditer(txt):
        name = mm.group(1)
        expr = mm.group(2).strip()
        table = "<Desconocida>"
        up_to = txt[: mm.start()]
        mprev = list(_TMDL_TABLE_RE.finditer(up_to))
        if mprev:
            table = mprev[-1].group(1)
        ms.measures.append(Measure(table=table, name=name, expression=expr))

    for rr in _TMDL_REL_RE.finditer(txt):
        from_t, from_c, to_t, to_c, xfilter, active = rr.groups()
        ms.relationships.append(Relationship(
            from_table=from_t, from_column=from_c, to_table=to_t, to_column=to_c,
            cross_filter=xfilter, is_active=(active == 'true') if active is not None else None
        ))

    for ro in _TMDL_ROLE_RE.finditer(txt):
        ms.roles.append(Role(name=ro.group(1), filter_expression=ro.group(2)))

    return ms

# =============================
# Informe (layout)
# =============================

@dataclass
class VisualSummary:
    page: str
    visual_type: str
    title: Optional[str]
    mapped_fields: List[str] = field(default_factory=list)
    filters_count: int = 0

@dataclass
class ReportSummary:
    pages: List[str] = field(default_factory=list)
    visuals: List[VisualSummary] = field(default_factory=list)

def _extract_literal_title_from_objects(objs: dict) -> Optional[str]:
    try:
        title_obj = objs.get("title")
        if isinstance(title_obj, dict):
            for _k, v in title_obj.items():
                if isinstance(v, list):
                    for it in v:
                        expr = (it.get("properties", {}).get("text", {}) or {}).get("expr")
                        if isinstance(expr, dict):
                            lit = expr.get("Literal", {}).get("Value")
                            if isinstance(lit, str) and lit.strip():
                                return lit.strip().strip('"')
    except Exception:
        pass
    return None

def _pick_visual_title(vc_like: dict, sv_like: dict) -> Optional[str]:
    dn = vc_like.get("displayName")
    if isinstance(dn, str) and dn.strip():
        return dn.strip()
    if isinstance(sv_like, dict):
        objs = sv_like.get("objects") or {}
        if isinstance(objs, dict):
            lit = _extract_literal_title_from_objects(objs)
            if lit:
                return lit
        vcobjs = sv_like.get("vcObjects") or {}
        if isinstance(vcobjs, dict):
            lit2 = _extract_literal_title_from_objects(vcobjs)
            if lit2:
                return lit2
    return None

def _parse_page_section_like(sec: dict,
                             rs: ReportSummary,
                             visual_counter_start: int = 0) -> int:
    """Compat con report.json legacy (sections[].visualContainers[])."""
    visual_counter = visual_counter_start
    page_name = sec.get("displayName") or sec.get("name") or "Página"
    rs.pages.append(norm_page(page_name))

    for vc in sec.get("visualContainers") or []:
        cfg_raw = vc.get("config")
        cfg = None
        if isinstance(cfg_raw, str):
            try:
                cfg = json.loads(cfg_raw)
            except Exception:
                cfg = None
        elif isinstance(cfg_raw, dict):
            cfg = cfg_raw

        sv = cfg.get("singleVisual") if isinstance(cfg, dict) else {}
        vtype = (sv.get("visualType") if isinstance(sv, dict) else None) or vc.get("type") or "visual"

        mapped_fields: List[str] = []
        try:
            proj = (sv.get("projections") or {}) if isinstance(sv, dict) else {}
            for _role, items in (proj.items() if isinstance(proj, dict) else []):
                for it in items or []:
                    qref = it.get("queryRef") or it.get("queryRefId")
                    if qref:
                        mapped_fields.append(qref)
        except Exception:
            pass

        title = _pick_visual_title(vc, sv)
        if not title:
            if mapped_fields:
                title = f"{vtype} — " + ", ".join(mapped_fields[:2])
            else:
                visual_counter += 1
                title = f"{vtype} #{visual_counter}"

        filters_count = 0
        try:
            filters = sv.get("filters", []) if isinstance(sv, dict) else []
            filters_count = len(filters) if isinstance(filters, list) else 0
        except Exception:
            pass

        rs.visuals.append(VisualSummary(
            page=norm_page(page_name),
            visual_type=vtype,
            title=title,
            mapped_fields=mapped_fields,
            filters_count=filters_count
        ))

    return visual_counter

def parse_report_json(path: Path) -> ReportSummary:
    js = load_json_tolerant(path)
    if not isinstance(js, dict):
        raise ValueError(f"No se pudo parsear JSON del informe: {path}")
    rs = ReportSummary()

    sections = js.get("sections") or js.get("Sections") or []
    visual_counter = 0
    for sec in sections:
        visual_counter = _parse_page_section_like(sec, rs, visual_counter)
    return rs

def inject_desktop_tab_order(rs: ReportSummary, report_json_path: Path) -> None:
    try:
        data = json.loads(report_json_path.read_text(encoding="utf-8", errors="ignore"))
    except Exception:
        return

    sections = data.get("sections") or data.get("Sections") or []
    if not isinstance(sections, list) or not sections:
        return

    order_map: Dict[str, int] = {}
    for i, sec in enumerate(sections):
        raw_name = sec.get("displayName") or sec.get("name") or f"Página {i+1}"
        name = norm_page(raw_name)
        candidates = [
            sec.get("ordinal"),
            sec.get("displayOrder"),
            sec.get("order"),
            sec.get("tabOrder"),
            (sec.get("config") or {}).get("displayState", {}).get("index"),
            (sec.get("config") or {}).get("displayState", {}).get("tabOrder"),
        ]
        ord_val = None
        for c in candidates:
            if isinstance(c, (int, float)):
                ord_val = int(c); break
            if isinstance(c, str) and c.strip().isdigit():
                ord_val = int(c.strip()); break
        if ord_val is None:
            ord_val = i
        order_map[name] = ord_val

    setattr(rs, "page_order_index", order_map)

# -------- PBIR: Parser dedicado --------

def _find_all_queryrefs(obj: Any, acc: Optional[List[str]] = None) -> List[str]:
    if acc is None:
        acc = []
    try:
        if isinstance(obj, dict):
            for k, v in obj.items():
                if k in ("queryRef", "queryRefId") and isinstance(v, str):
                    acc.append(v)
                else:
                    _find_all_queryrefs(v, acc)
        elif isinstance(obj, list):
            for it in obj:
                _find_all_queryrefs(it, acc)
    except Exception:
        pass
    return acc

def _visual_title_from_visualjson(vj: dict) -> Optional[str]:
    for key in ("objects", "vcObjects"):
        objs = vj.get(key)
        if isinstance(objs, dict):
            lit = _extract_literal_title_from_objects(objs)
            if lit:
                return lit
    dn = vj.get("displayName")
    if isinstance(dn, str) and dn.strip():
        return dn.strip()
    return None

def parse_report_pbir(definition_dir: Path) -> Optional[ReportSummary]:
    """
    PBIR: Espera estructura:
      definition/
        pages/
          <pageFolder>/
            page.json
            visuals/<visualFolder>/visual.json
          pages.json   (orden real)
    """
    pages_root = definition_dir / "pages"
    if not pages_root.exists():
        return None

    # --- pages.json: orden y lista de carpetas ---
    order_from_pagesjson: List[str] = []
    pages_json_path = pages_root / "pages.json"
    if pages_json_path.exists():
        pj = load_json_tolerant(pages_json_path) or {}
        candidates = []
        for k, v in (pj.items() if isinstance(pj, dict) else []):
            if isinstance(v, list) and v:
                candidates.append((k, v))
        chosen = None
        for k, v in candidates:
            if all(isinstance(x, str) for x in v):
                chosen = v; break
            if all(isinstance(x, dict) and isinstance(x.get("name"), str) for x in v):
                chosen = [x.get("name") for x in v]; break
        if isinstance(chosen, list):
            order_from_pagesjson = [str(x) for x in chosen if isinstance(x, (str, int))]

    rs = ReportSummary()
    page_folder_names = [p for p in pages_root.iterdir() if p.is_dir()]
    page_display_by_folder: Dict[str, str] = {}

    def _sort_pages(folders: List[Path]) -> List[Path]:
        if not order_from_pagesjson:
            return sorted(folders, key=lambda x: x.name.lower())
        order_map = {str(n): i for i, n in enumerate(order_from_pagesjson)}
        return sorted(folders, key=lambda x: order_map.get(x.name, 10**9))

    visual_counter_global = 0
    for page_dir in _sort_pages(page_folder_names):
        page_json = page_dir / "page.json"
        if not page_json.exists():
            continue
        pjs = load_json_tolerant(page_json) or {}
        display = pjs.get("displayName") or pjs.get("name") or page_dir.name
        page_disp_norm = norm_page(str(display))
        rs.pages.append(page_disp_norm)
        page_display_by_folder[page_dir.name] = page_disp_norm

        visuals_dir = page_dir / "visuals"
        if visuals_dir.exists():
            for vis_dir in sorted([d for d in visuals_dir.iterdir() if d.is_dir()], key=lambda x: x.name.lower()):
                vjson = vis_dir / "visual.json"
                if not vjson.exists():
                    continue
                vj = load_json_tolerant(vjson) or {}

                vtype = (vj.get("visualType")
                         or vj.get("type")
                         or (vj.get("visual") or {}).get("type")
                         or "visual")

                mapped = _find_all_queryrefs(vj)
                title = _visual_title_from_visualjson(vj)
                if not title:
                    if mapped:
                        title = f"{vtype} — " + ", ".join(mapped[:2])
                    else:
                        visual_counter_global += 1
                        title = f"{vtype} #{visual_counter_global}"

                # Conteo simple de filtros en árbol
                def _count_filters(o: Any) -> int:
                    if isinstance(o, dict):
                        c = 0
                        for k, v in o.items():
                            if k == "filters" and isinstance(v, list):
                                c += len(v)
                            c += _count_filters(v)
                        return c
                    if isinstance(o, list):
                        return sum(_count_filters(x) for x in o)
                    return 0

                filters_count = 0
                try:
                    filters_count = _count_filters(vj)
                except Exception:
                    filters_count = 0

                rs.visuals.append(VisualSummary(
                    page=page_disp_norm,
                    visual_type=str(vtype),
                    title=title,
                    mapped_fields=mapped,
                    filters_count=filters_count
                ))

    # --- Orden PBIR estricto: construimos índice por displayName según pages.json ---
    if order_from_pagesjson:
        idx = {}
        pbir_order_display: List[str] = []
        for i, folder_name in enumerate(order_from_pagesjson):
            disp = page_display_by_folder.get(str(folder_name))
            if disp:
                idx[norm_page(disp)] = i
                pbir_order_display.append(norm_page(disp))
        if idx:
            setattr(rs, "page_order_index", idx)
            setattr(rs, "_order_source", "pbir_pages_json")          # ← marca de orden PBIR
            setattr(rs, "_pbir_order_display", pbir_order_display)   # ← lista ordenada por displayName

    return rs if rs.pages else None

# =============================
# Clasificación de referencias
# =============================

@dataclass
class ModelIndex:
    measure_full: set
    measure_names: set
    column_full: set
    column_names: set

def build_model_index(ms: Optional[ModelSummary]) -> ModelIndex:
    m_full, m_names, c_full, c_names = set(), set(), set(), set()
    if ms:
        for m in ms.measures:
            m_full.add(f"{m.table}.{m.name}".lower())
            m_names.add(m.name.lower())
        for tname, cols in ms.tables.items():
            for c in cols:
                c_full.add(f"{tname}.{c.name}".lower())
                c_names.add(c.name.lower())
    return ModelIndex(m_full, m_names, c_full, c_names)

_REF_BRACKET = re.compile(r"^\s*([^\[\].]+)\s*\[\s*([^\]]+)\s*\]\s*$")

def normalize_ref(ref: str) -> Tuple[str, Optional[str], Optional[str]]:
    r = (ref or "").strip()
    if not r:
        return "", None, None
    m = _REF_BRACKET.match(r)
    if m:
        table = m.group(1).strip()
        name = m.group(2).strip()
        return f"{table}.{name}".lower(), table, name
    if "." in r:
        parts = r.split(".", 1)
        return r.lower(), parts[0].strip(), parts[1].strip()
    return r.lower(), None, r

def classify_refs(refs: List[str], index: ModelIndex) -> Tuple[List[str], List[str], List[str]]:
    measures, fields, unknowns = [], [], []
    for ref in refs:
        ref_lc, _table, name = normalize_ref(ref)
        if ref_lc in index.measure_full:
            measures.append(ref); continue
        if ref_lc in index.column_full:
            fields.append(ref); continue
        if name and name.lower() in index.measure_names:
            measures.append(ref); continue
        if name and name.lower() in index.column_names:
            fields.append(ref); continue
        unknowns.append(ref)
    return measures, fields, unknowns

# =============================
# Orden de páginas
# =============================

def get_ordered_pages(cfg: Dict[str, Any],
                      rs: Optional['ReportSummary'],
                      candidates: List[str]) -> List[str]:
    """
    Orden de páginas con prioridad:
      1) Si rs._order_source == 'pbir_pages_json' → usar SIEMPRE el orden PBIR (page_order_index/_pbir_order_display).
      2) Si no, y settings['page_order']=="alpha" → alfabético.
      3) Si hay rs.page_order_index → usarlo.
      4) Si no, usar el orden de aparición en rs.pages.
    """
    if not rs or not candidates:
        return sorted(candidates, key=lambda x: x.casefold())

    # 1) PBIR estricto
    if getattr(rs, "_order_source", "") == "pbir_pages_json":
        pos_map = getattr(rs, "page_order_index", {}) or {}
        if isinstance(pos_map, dict) and pos_map:
            return sorted(candidates, key=lambda p: (pos_map.get(p, 10**9)))
        # Fallback: si por algún motivo no hay índice, probar con lista displayName
        display_list = getattr(rs, "_pbir_order_display", []) or []
        if display_list:
            pos_list = {name: i for i, name in enumerate(display_list)}
            return sorted(candidates, key=lambda p: pos_list.get(p, 10**9))
        # Último recurso: alfabético
        return sorted(candidates, key=lambda x: x.casefold())

    # 2) Config alpha
    mode = (cfg.get("page_order", {}) or {}).get("mode", "report").lower()
    if mode == "alpha":
        return sorted(candidates, key=lambda x: x.casefold())

    # 3) Índice genérico (Desktop/split legacy)
    page_order_index = getattr(rs, "page_order_index", None)
    if isinstance(page_order_index, dict) and page_order_index:
        pos_in_rs = {p: i for i, p in enumerate(rs.pages or [], 1)}
        return sorted(
            candidates,
            key=lambda p: (page_order_index.get(p, 10**9), pos_in_rs.get(p, 10**9))
        )

    # 4) Orden de aparición
    rs_order = {p: i for i, p in enumerate(rs.pages or [], 1)}
    return sorted(candidates, key=lambda p: rs_order.get(p, 10**9))

# =============================
# A Markdown (contexto)
# =============================

def summarize_pages_markdown(rs: Optional[ReportSummary],
                             ms: Optional[ModelSummary],
                             exclude_visual_types: List[str],
                             skip_visuals_without_fields: bool,
                             include_slicers: bool) -> str:
    out: List[str] = ["# Resumen por páginas (para contexto de LLM)"]
    if not rs:
        out.append("\n(No se encontró report.json ni PBIR/definition)")
        return "\n".join(out)

    index = build_model_index(ms)
    excl = {t.lower() for t in exclude_visual_types}

    pages_iter = get_ordered_pages({"page_order": {"mode": "report"}}, rs, rs.pages)

    for page in pages_iter:
        out.append(f"\n## Página: {md_escape(page)}")
        page_visuals = [v for v in rs.visuals if v.page == page]

        filtered: List[VisualSummary] = []
        for v in page_visuals:
            vtype = (v.visual_type or "").lower()
            if vtype in excl:
                if vtype == "slicer" and include_slicers:
                    pass
                else:
                    continue
            if skip_visuals_without_fields and not v.mapped_fields:
                continue
            filtered.append(v)

        if not filtered:
            out.append("\n*(No hay visuales relevantes tras el filtrado)*")
            continue

        for v in filtered:
            title = v.title or "(Sin título)"
            out.append(f"\n### {md_escape(title)}")
            out.append(f"- **Tipo:** `{v.visual_type}`")
            m_list, f_list, u_list = classify_refs(v.mapped_fields, index)
            if m_list:
                out.append(f"- **Medidas:**")
                for r in m_list:
                    out.append(f"  - `{r}`")
            if f_list:
                out.append(f"- **Campos:**")
                for r in f_list:
                    out.append(f"  - `{r}`")
            if u_list:
                out.append(f"- **Referencias desconocidas:**")
                for r in u_list:
                    out.append(f"  - `{r}`")
            out.append(f"- **Nº de filtros en el visual:** {v.filters_count}")

    return "\n".join(out)

def summarize_measures_markdown(ms: Optional[ModelSummary]) -> str:
    out: List[str] = ["# Medidas (DAX) — Contexto para LLM"]
    if not ms or not ms.measures:
        out.append("\n(No se han encontrado medidas)")
        return "\n".join(out)

    measures = sorted(ms.measures, key=lambda x: (x.table or "", x.display_folder or "", x.name or ""))
    current_table = None
    current_folder = None

    for m in measures:
        if m.table != current_table:
            current_table = m.table
            out.append(f"\n## Tabla: {md_escape(current_table)}")
            current_folder = None
        folder = m.display_folder or "(raíz)"
        if folder != current_folder:
            current_folder = folder
            out.append(f"\n### Carpeta: {md_escape(current_folder)}")
        out.append(f"\n#### {md_escape(m.name)}")
        if m.description:
            out.append(f"**Descripción:** {md_escape(m.description)}")
        out.append("```DAX")
        out.append((m.expression or "").strip())
        out.append("```")

    return "\n".join(out)

# =============================
# Configuración (settings.py)
# =============================

SETTINGS_TEMPLATE = r'''# settings.py — plantilla para pbip2txt (v4.6)
CONFIG = {
    "project": r"C:\ruta\a\tu\PBIP",
    "out": r"docs\generated",
    "summary_pages_filename": "summary_pages.md",
    "measures_filename": "measures.md",

    "exclude_visual_types": [
        "image", "shape", "textbox", "textBox", "button",
        "arrow", "oval", "rectangle", "line", "shapeMap"
    ],
    "skip_visuals_without_fields": True,
    "include_slicers": True,

    "clean": { "context": False, "final": False },
    "skip_pages_global": ["HUB"],
    "page_order": { "mode": "report" },

    "images": {
        "enabled": True,
        "source_dir": r"docs\assets\report_images",
        "copy_to":   r"docs\assets\report_images",
        "extensions": ["png", "jpg", "jpeg", "webp", "svg"],
        "max_per_page": 8,
        "match_strategy": "slug_or_index",
        "alt_from_filename": True,
    },

    "llm": {
        "enabled": True,
        "api_key_env": "OPENAI_API_KEY",
        "api_key": "",
        "base_url": None,
        "model": "gpt-4o-mini",
        "temperature": 0.2,
        "max_tokens": 3000,
        "timeout": 120,
        "user_prompt": "…",
        "system_prompt": "Eres un redactor técnico de BI…",
        "measures_scope": "page_referenced",
        "prefix_index_width": 2,
        "site_index": {
            "enabled": True,
            "target_relpath": "index.md",
            "prompt": "…",
            "include_summary_pages": True,
            "include_measures": False,
            "include_data_sources": True,
            "include_roles": True,
        },
        "partial_update": { "enabled": False, "pages": [] },
        "page_hints": {
            "Generador de informes": "Esta página es un motor de informes dinámicos...",
        },
    },
}
'''

def load_settings(settings_path: Path) -> Dict[str, Any]:
    if not settings_path.exists():
        write_text(settings_path, SETTINGS_TEMPLATE)
        print(f"Se creó la plantilla de configuración: {settings_path}")
        print("Rellénala y vuelve a ejecutar:  python pbip2txt.py")
        sys.exit(0)

    spec = importlib.util.spec_from_file_location("settings", str(settings_path))
    if spec is None or spec.loader is None:
        raise RuntimeError("No se pudo cargar settings.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore
    cfg = getattr(mod, "CONFIG", None)
    if not isinstance(cfg, dict):
        raise RuntimeError("settings.py debe definir un dict CONFIG")
    return cfg

# =============================
# LLM (wrapper compat gpt-5 / chat)
# =============================

def _get_api_key(llm_cfg: Dict[str, Any]) -> Optional[str]:
    key = (llm_cfg.get("api_key") or "").strip()
    if key:
        return key
    env_name = llm_cfg.get("api_key_env")
    if env_name:
        v = os.environ.get(env_name, "").strip()
        if v:
            return v
    return None

def _call_llm_chat(base_url: Optional[str],
                   api_key: str,
                   model: str,
                   system_prompt: Optional[str],
                   user_prompt: str,
                   temperature: float,
                   max_tokens: int,
                   timeout: int) -> str:
    USAGE_STATS["models"].add(model)
    use_responses = model.lower().startswith("gpt-5")
    input_text = (f"[SYSTEM]\n{system_prompt}\n\n" if system_prompt else "") + f"[USER]\n{user_prompt}"
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key, base_url=base_url or None)

        if use_responses:
            try:
                resp = client.responses.create(
                    model=model,
                    input=input_text,
                    max_completion_tokens=int(max_tokens),
                    timeout=timeout,
                )
                # Intento extraer usage si existe
                if hasattr(resp, "usage") and resp.usage:
                    USAGE_STATS["prompt_tokens"] += getattr(resp.usage, "prompt_tokens", 0)
                    USAGE_STATS["completion_tokens"] += getattr(resp.usage, "completion_tokens", 0)
                    USAGE_STATS["total_tokens"] += getattr(resp.usage, "total_tokens", 0)

                text = (getattr(resp, "output_text", None) or "").strip()
                if not text:
                    try:
                        text = (resp.output[0].content[0].text).strip()
                    except Exception:
                        pass
                return text
            except Exception:
                resp = client.responses.create(
                    model=model,
                    input=input_text,
                    max_output_tokens=int(max_tokens),
                    timeout=timeout,
                )
                if hasattr(resp, "usage") and resp.usage:
                    USAGE_STATS["prompt_tokens"] += getattr(resp.usage, "prompt_tokens", 0)
                    USAGE_STATS["completion_tokens"] += getattr(resp.usage, "completion_tokens", 0)
                    USAGE_STATS["total_tokens"] += getattr(resp.usage, "total_tokens", 0)

                text = (getattr(resp, "output_text", None) or "").strip()
                if not text:
                    try:
                        text = (resp.output[0].content[0].text).strip()
                    except Exception:
                        pass
                return text
        else:
            msgs = []
            if system_prompt:
                msgs.append({"role": "system", "content": system_prompt})
            msgs.append({"role": "user", "content": user_prompt})

            resp = client.chat.completions.create(
                model=model,
                messages=msgs,
                temperature=float(temperature),
                max_tokens=int(max_tokens),
                timeout=timeout,
            )
            if resp.usage:
                USAGE_STATS["prompt_tokens"] += resp.usage.prompt_tokens
                USAGE_STATS["completion_tokens"] += resp.usage.completion_tokens
                USAGE_STATS["total_tokens"] += resp.usage.total_tokens

            return (resp.choices[0].message.content or "").strip()
    except Exception:
        pass

    import json as _json
    try:
        import requests
        from requests import HTTPError
    except ImportError:
        raise RuntimeError("No se pudo llamar al LLM: instala 'openai' o 'requests'.")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    if use_responses:
        endpoint = (base_url or "https://api.openai.com/v1").rstrip("/") + "/responses"
        payload = {"model": model, "input": input_text, "max_completion_tokens": int(max_tokens)}
        r = requests.post(endpoint, headers=headers, data=_json.dumps(payload), timeout=timeout)
        try:
            r.raise_for_status()
        except HTTPError as e1:
            body = r.text if hasattr(r, "text") else ""
            if "max_output_tokens" in (body or "").lower():
                payload2 = {"model": model, "input": input_text, "max_output_tokens": int(max_tokens)}
                r2 = requests.post(endpoint, headers=headers, data=_json.dumps(payload2), timeout=timeout)
                r2.raise_for_status()
                data = r2.json()

                usage = data.get("usage", {})
                USAGE_STATS["prompt_tokens"] += usage.get("prompt_tokens", 0)
                USAGE_STATS["completion_tokens"] += usage.get("completion_tokens", 0)
                USAGE_STATS["total_tokens"] += usage.get("total_tokens", 0)

                text = (data.get("output_text") or "").strip()
                if not text:
                    try:
                        text = (data["output"][0]["content"][0]["text"]).strip()
                    except Exception:
                        pass
                return text or ""
            err_text = (body or "")[:2000]
            raise RuntimeError(f"Responses 400: {e1}\n{err_text}") from e1
        data = r.json()

        usage = data.get("usage", {})
        USAGE_STATS["prompt_tokens"] += usage.get("prompt_tokens", 0)
        USAGE_STATS["completion_tokens"] += usage.get("completion_tokens", 0)
        USAGE_STATS["total_tokens"] += usage.get("total_tokens", 0)

        text = (data.get("output_text") or "").strip()
        if not text:
            try:
                text = (data["output"][0]["content"][0]["text"]).strip()
            except Exception:
                pass
        return text or ""
    else:
        endpoint = (base_url or "https://api.openai.com/v1").rstrip("/") + "/chat/completions"
        msgs = []
        if system_prompt:
            msgs.append({"role": "system", "content": system_prompt})
        msgs.append({"role": "user", "content": user_prompt})
        payload = {"model": model, "messages": msgs, "temperature": float(temperature), "max_tokens": int(max_tokens)}
        r = requests.post(endpoint, headers=headers, data=_json.dumps(payload), timeout=timeout)
        r.raise_for_status()
        data = r.json()

        usage = data.get("usage", {})
        USAGE_STATS["prompt_tokens"] += usage.get("prompt_tokens", 0)
        USAGE_STATS["completion_tokens"] += usage.get("completion_tokens", 0)
        USAGE_STATS["total_tokens"] += usage.get("total_tokens", 0)

        return (data["choices"][0]["message"]["content"] or "").strip()

# =============================
# LLM: utilidades páginas
# =============================

def _page_measures_markdown_for_page(rs: Optional[ReportSummary],
                                     ms: Optional[ModelSummary],
                                     page_name: str,
                                     scope: str) -> str:
    if not ms or not ms.measures:
        return "(No hay medidas disponibles)"
    if scope == "all" or not rs:
        return summarize_measures_markdown(ms)

    index = build_model_index(ms)
    page_visuals = [v for v in (rs.visuals if rs else []) if v.page == page_name]
    ref_measures: List[Tuple[str, str]] = []
    seen = set()
    for v in page_visuals:
        m_list, _, _ = classify_refs(v.mapped_fields, index)
        for r in m_list:
            _lc, table, name = normalize_ref(r)
            if name:
                key = (table or "", name)
                if key not in seen:
                    seen.add(key)
                    ref_measures.append(key)

    if not ref_measures:
        return summarize_measures_markdown(ms)

    out: List[str] = ["# Medidas (DAX) — Selección relevante para esta página"]
    by_table: Dict[str, List[Measure]] = {}
    for m in ms.measures:
        by_table.setdefault(m.table or "", []).append(m)

    for table, name in sorted(ref_measures, key=lambda x: (x[0], x[1])):
        found = None
        for m in by_table.get(table or "", []):
            if m.name == name:
                found = m; break
        if not found:
            for m in ms.measures:
                if m.name == name:
                    found = m; break
        if not found:
            continue
        if table:
            out.append(f"\n## Tabla: {md_escape(table)}")
        out.append(f"\n#### {md_escape(found.name)}")
        if found.description:
            out.append(f"**Descripción:** {md_escape(found.description)}")
        out.append("```DAX")
        out.append((found.expression or "").strip())
        out.append("```")

    return "\n".join(out)

def _split_summary_text_by_pages(summary_text: str) -> Dict[str, str]:
    blocks: Dict[str, List[str]] = {}
    current: Optional[str] = None
    pat = re.compile(r"^##\s+P[aá]gina:\s+(.*)$", re.IGNORECASE)

    for line in summary_text.splitlines():
        m = pat.match(line)
        if m:
            name = norm_page(m.group(1))
            current = name
            if current not in blocks:
                blocks[current] = []
            blocks[current].append(f"## Página: {name}")
            continue
        if current is not None:
            blocks[current].append(line)

    return {k: "\n".join(v).strip() for k, v in blocks.items()}

def _write_final_index_from_dir(out_final_root: Path) -> None:
    files = sorted([p for p in out_final_root.glob("*.md") if p.name.lower() != "index.md"],
                   key=lambda x: x.name.lower())
    lines = ["# Documentación del informe (por páginas)\n"]
    for p in files:
        lines.append(f"- [{p.stem}]({p.name})")
    write_text(out_final_root / "index.md", "\n".join(lines))
    print(f"Índice de documentación actualizado: {out_final_root / 'index.md'}")

def _resolve_partial_selection(cfg: Dict[str, Any],
                               rs: Optional['ReportSummary'],
                               page_names_sorted: List[str]) -> Tuple[bool, List[str], Dict[str, int]]:
    llm_cfg = cfg.get("llm", {}) or {}
    pu = llm_cfg.get("partial_update") or {}

    page_index = {p: i for i, p in enumerate(page_names_sorted, 1)}
    slug_by_name = {p: slugify(p) for p in page_names_sorted}
    stem_by_name = {
        p: f"{str(page_index[p]).zfill(int(llm_cfg.get('prefix_index_width', 2)))}-{slug_by_name[p]}"
        for p in page_names_sorted
    }

    enabled = bool(pu.get("enabled", False))
    specs = pu.get("pages") or []
    if not enabled:
        return (False, page_names_sorted, page_index)
    if not specs:
        print("ADVERTENCIA: partial_update.enabled=True pero 'pages' está vacío. No se regenerará ninguna página.")
        return (True, [], page_index)

    want = []
    for raw in specs:
        s = str(raw).strip()
        s_lc = s.lower()

        if s_lc.isdigit():
            idx = int(s_lc)
            for p in page_names_sorted:
                if page_index[p] == idx:
                    want.append(p)
            continue

        for p in page_names_sorted:
            if p.lower() == s_lc:
                want.append(p)
                break
        else:
            s_slug = slugify(s)
            for p in page_names_sorted:
                p_slug = slug_by_name[p]
                if p_slug == s_slug or s_slug in p_slug:
                    want.append(p)
                    break
            else:
                for p in page_names_sorted:
                    if stem_by_name[p].lower() == s_lc:
                        want.append(p)
                        break

    seen = set()
    selected = [p for p in page_names_sorted if (p in want and not (p in seen or seen.add(p)))]
    return (True, selected, page_index)

# =============================
# Imágenes (in-place)
# =============================

def prepare_images_for_pages(cfg: Dict[str, Any],
                             rs: Optional['ReportSummary'],
                             docs_root: Path,
                             out_final_root: Path,
                             base_dir: Path) -> Dict[str, List[Tuple[str, str]]]:
    img_cfg = cfg.get("images") or {}
    if not img_cfg or not img_cfg.get("enabled") or not rs or not rs.pages:
        return {}

    src_dir = Path(img_cfg.get("source_dir") or r"docs\assets\report_images")
    if not src_dir.is_absolute():
        src_dir = (base_dir / src_dir).resolve()

    dst_root = src_dir

    exts = {e.lower().lstrip(".") for e in (img_cfg.get("extensions") or ["png", "jpg", "jpeg", "webp", "svg"])}
    max_per_page = int(img_cfg.get("max_per_page", 8))
    strategy = (img_cfg.get("match_strategy") or "slug_or_index").lower()
    use_alt_from_filename = bool(img_cfg.get("alt_from_filename", True))
    debug = bool(img_cfg.get("debug", False))

    if not src_dir.exists():
        print(f"ADVERTENCIA: carpeta de imágenes no encontrada: {src_dir}")
        return {}

    skip_pages_global = {p.lower() for p in (cfg.get("skip_pages_global") or [])}
    ordered_pages = [p for p in rs.pages if p.lower() not in skip_pages_global]
    ordered_pages = get_ordered_pages(cfg, rs, ordered_pages)

    page_meta: List[Tuple[int, str, str]] = []
    for i, page_name in enumerate(ordered_pages, start=1):
        page_meta.append((i, page_name, slugify(page_name)))

    def _alt_from_filename_local(stem: str) -> str:
        s = re.sub(r"^\d+[-_]*", "", stem)
        s = s.replace("_", " ").replace("-", " ").strip()
        return s.capitalize() or "Captura"

    def _match_token_to_page(token_lc: str) -> Optional[str]:
        for idx, name, sl in page_meta:
            idx2 = str(idx).zfill(2)
            if token_lc == idx2:
                return name
        for idx, name, sl in page_meta:
            if token_lc == sl:
                return name
        for idx, name, sl in page_meta:
            idx2 = str(idx).zfill(2)
            if token_lc.startswith(idx2 + "-") or token_lc.startswith(idx2 + "_"):
                return name
        for idx, name, sl in page_meta:
            if token_lc.startswith(sl + "-") or token_lc.startswith(sl + "_"):
                return name
        return None

    def _guess_page_for_path(path: Path) -> Optional[str]:
        try:
            rel = path.relative_to(src_dir)
        except Exception:
            rel = path
        for part in [p.name.lower() for p in rel.parents if p != src_dir]:
            cand = _match_token_to_page(part)
            if cand:
                return cand
        return _match_token_to_page(path.stem.lower())

    mapping: Dict[str, List[Tuple[str, str]]] = {p: [] for p in ordered_pages}

    all_imgs: List[Path] = []
    for ext in exts:
        all_imgs.extend(src_dir.rglob(f"*.{ext}"))

    if debug:
        print(f"[IMG] Buscando en: {src_dir}")
        print(f"[IMG] Extensiones: {sorted(exts)}")
        print(f"[IMG] Páginas (orden): {', '.join(f'{i:02d}-{slugify(n)}' for i, n in enumerate(ordered_pages, 1))}")
        print(f"[IMG] Imágenes encontradas: {len(all_imgs)}")

    if not all_imgs:
        return mapping

    for img in all_imgs:
        page_name = _guess_page_for_path(img)
        if not page_name:
            if debug:
                print(f"[IMG]   (sin asignar) {img.name}")
            continue

        try:
            rel_from_final = os.path.relpath(img, start=out_final_root).replace("\\", "/")
        except Exception:
            rel_from_final = str(img).replace("\\", "/")

        alt = _alt_from_filename_local(img.stem) if use_alt_from_filename else f"Captura — {page_name}"
        if len(mapping[page_name]) < max_per_page:
            mapping[page_name].append((rel_from_final, alt))
            if debug:
                idx = next(i for i, n, _ in page_meta if n == page_name)
                print(f"[IMG]   {img.name}  →  {idx:02d}-{slugify(page_name)}  ({rel_from_final})")

    if debug:
        vacias = [p for p, lst in mapping.items() if not lst]
        if vacias:
            print(f"[IMG] Páginas sin imágenes asignadas: {', '.join(vacias)}")

    return mapping

# =============================
# LLM: generación final por página
# =============================

def generate_final_docs_with_llm(cfg: Dict[str, Any],
                                 rs: Optional[ReportSummary],
                                 ms: Optional[ModelSummary],
                                 out_ctx: Path,
                                 summary_pages_filename: str,
                                 measures_filename: str,
                                 out_final_root: Path,
                                 page_images: Optional[Dict[str, List[Tuple[str, str]]]] = None) -> None:
    llm_cfg = cfg.get("llm", {}) or {}
    if not llm_cfg.get("enabled", False):
        print("LLM deshabilitado en settings['llm']['enabled']=False. Se omite documentación final.")
        return

    api_key = _get_api_key(llm_cfg)
    if not api_key:
        print("ADVERTENCIA: No hay API key para LLM (settings['llm']). Se omite documentación final.")
        return

    _bu = llm_cfg.get("base_url")
    base_url = None if (_bu is Ellipsis or _bu is ...) else (_bu or None)
    model = _get_str_safe(llm_cfg, "model", "gpt-4o-mini") or "gpt-4o-mini"

    system_prompt_txt = _get_str_safe(llm_cfg, "system_prompt", "")
    system_prompt = system_prompt_txt.strip() or None
    user_prompt_base = _get_str_safe(llm_cfg, "user_prompt", "").strip()

    try:
        temperature = float(llm_cfg.get("temperature", 0.2))
    except Exception:
        temperature = 0.2
    try:
        max_tokens = int(llm_cfg.get("max_tokens", 3000))
    except Exception:
        max_tokens = 3000
    try:
        timeout = int(llm_cfg.get("timeout", 120))
    except Exception:
        timeout = 120

    measures_scope = _get_str_safe(llm_cfg, "measures_scope", "page_referenced").strip() or "page_referenced"
    try:
        idx_width = int(llm_cfg.get("prefix_index_width", 2))
    except Exception:
        idx_width = 2

    img_cfg = cfg.get("images") or {}
    insert_mode = (img_cfg.get("insert_mode") or "auto").lower()
    force_gallery = bool(img_cfg.get("always_append_gallery", False))
    img_debug = bool(img_cfg.get("debug", False))

    summary_text = read_text(out_ctx / summary_pages_filename) if (out_ctx / summary_pages_filename).exists() else ""
    measures_text = read_text(out_ctx / measures_filename) if (out_ctx / measures_filename).exists() else ""
    if not summary_text.strip():
        print("ADVERTENCIA: No hay summary_pages.md. Se omite documentación final.")
        return

    page_blocks = _split_summary_text_by_pages(summary_text)
    if not page_blocks:
        print("ADVERTENCIA: No se encontraron secciones '## Página: ...' en summary_pages.md.")
        return

    out_final_root.mkdir(parents=True, exist_ok=True)

    candidates = list(page_blocks.keys())
    if rs and rs.pages:
        candidates = [p for p in rs.pages if p in page_blocks]

    skip_pages_global = {p.lower() for p in (cfg.get("skip_pages_global") or [])}
    candidates = [p for p in candidates if p.lower() not in skip_pages_global]

    page_names_sorted = get_ordered_pages(cfg, rs, candidates)

    partial_enabled, selected_pages, page_index_map = _resolve_partial_selection(cfg, rs, page_names_sorted)
    if partial_enabled:
        target_pages = selected_pages
        if not target_pages:
            print("AVISO: partial_update activo pero no hay páginas seleccionadas tras el mapeo. Nada que regenerar.")
            _write_final_index_from_dir(out_final_root)
            return
    else:
        target_pages = page_names_sorted

    def _has_md_img_for(rel_path: str, text: str) -> bool:
        needle = f"]({rel_path})"
        pos = text.find(needle)
        if pos == -1:
            return False
        prefix = text[max(0, pos-80):pos]
        return "![" in prefix

    def _build_md_images(imgs: List[Tuple[str, str]], mode: str) -> str:
        if not imgs:
            return ""
        if mode == "prepend_first":
            rel, alt = imgs[0]
            return f"![{alt}]({rel})\n\n"
        if mode == "prepend_all":
            return "".join(f"![{alt}]({rel})\n" for rel, alt in imgs) + "\n"
        return ""

    generated_any = False

    for page_name in target_pages:
        page_chunk = page_blocks[page_name]
        i = page_index_map.get(page_name, page_names_sorted.index(page_name) + 1)

        if measures_scope == "page_referenced":
            measures_chunk = _page_measures_markdown_for_page(rs, ms, page_name, scope="page_referenced")
        else:
            measures_chunk = measures_text if measures_text.strip() else "(No hay medidas disponibles)"

        imgs = (page_images or {}).get(page_name, [])
        images_block = ""
        if imgs:
            lines = ["### RECURSOS — Imágenes disponibles (usa estas rutas exactas)"]
            for rel, alt in imgs:
                lines.append(f"- {rel} | alt: {alt}")
            images_block = "\n" + "\n".join(lines) + "\n"
            if img_debug:
                print(f"[IMG] Página '{page_name}' → {len(imgs)} imagen(es):")
                for rel, alt in imgs:
                    print(f"      - {rel}  (alt: {alt})")

        page_hints = llm_cfg.get("page_hints", {}) or {}
        specific_hint = ""
        # Búsqueda por nombre exacto o contenido (case-insensitive)
        for k, v in page_hints.items():
            if k.lower() in page_name.lower():
                specific_hint = v
                break
        
        hint_block = f"\n### CONTEXTO ADICIONAL / INSTRUCCIONES ESPECÍFICAS\n{specific_hint}\n" if specific_hint else ""

        full_user_prompt = (
            f"{user_prompt_base}\n\n"
            f"---\n"
            f"### CONTEXTO — Página: {page_name}\n"
            f"{page_chunk}\n\n"
            f"{hint_block}"
            f"---\n"
            f"### MEDIDAS DAX (para contexto)\n"
            f"{measures_chunk}\n"
            f"{images_block}"
            f"\nInstrucciones adicionales para imágenes:\n"
            f"- Si hay imágenes listadas, INSÉRTALAS en los lugares que mejor ilustren el texto, con sintaxis Markdown.\n"
            f"- Usa exactamente las rutas relativas provistas (no inventes rutas).\n"
            f"- Usa un texto alternativo claro (puedes partir del 'alt' indicado).\n"
            f"- No coloques todas al principio salvo que tenga sentido; reparte según describas visualizaciones.\n"
        )

        try:
            llm_output = _call_llm_chat(
                base_url=None,
                api_key=_get_api_key(cfg.get("llm", {}) or {}) or "",
                model=_get_str_safe(cfg.get("llm", {}) or {}, "model", "gpt-4o-mini"),
                system_prompt=_get_str_safe(cfg.get("llm", {}) or {}, "system_prompt", "") or None,
                user_prompt=full_user_prompt,
                temperature=float((cfg.get("llm", {}) or {}).get("temperature", 0.2)),
                max_tokens=int((cfg.get("llm", {}) or {}).get("max_tokens", 3000)),
                timeout=int((cfg.get("llm", {}) or {}).get("timeout", 120)),
            )
        except Exception as e:
            print(f"ERROR LLM en página '{page_name}': {e}")
            continue

        doc_top = _build_md_images(imgs, insert_mode)
        body = llm_output or ""

        # Eliminar líneas "Página: <nombre>" que el LLM a veces incluye
        _pagina_re = re.compile(r"^#{0,6}\s*[Pp][áa]gina\s*:\s*.+$", re.MULTILINE)
        body = _pagina_re.sub("", body)
        # Limpiar líneas en blanco duplicadas que puedan quedar tras la eliminación
        body = re.sub(r"\n{3,}", "\n\n", body).strip()

        if insert_mode == "auto" and imgs and not any(_has_md_img_for(rel, body) for rel, _ in imgs):
            if img_debug:
                print(f"[IMG] Fallback 'Imágenes' para página '{page_name}' (no se detectaron ![](ruta)).")
            body += "\n\n## Imágenes\n"
            for rel, alt in imgs:
                body += f"\n![{alt}]({rel})"

        if insert_mode == "append_all" and imgs:
            body += "\n\n## Imágenes\n"
            for rel, alt in imgs:
                body += f"\n![{alt}]({rel})"

        final_md = (doc_top + body).strip()

        slug = slugify(page_name)
        idx_width = int((cfg.get("llm", {}) or {}).get("prefix_index_width", 2))
        fname = f"{str(i).zfill(idx_width)}-{slug}.md"
        out_file = out_final_root / fname

        partial_enabled = bool((cfg.get("llm", {}) or {}).get("partial_update", {}).get("enabled", False))
        if partial_enabled and out_file.exists():
            try:
                out_file.unlink()
            except Exception:
                pass

        write_text(out_file, final_md)
        print(f"Doc final (LLM) para página '{page_name}': {out_file}")
        generated_any = True

    _write_final_index_from_dir(out_final_root)

    if not generated_any:
        print("AVISO: no se generó ninguna página (revisa la selección de partial_update).")

# =============================
# LLM: portada del sitio (docs/index.md)
# =============================

def generate_site_index_with_llm(cfg: Dict[str, Any],
                                 rs: Optional[ReportSummary],
                                 ms: Optional[ModelSummary],
                                 out_ctx: Path,
                                 summary_pages_filename: str,
                                 measures_filename: str,
                                 docs_root: Path) -> None:
    llm_cfg = cfg.get("llm", {}) or {}
    site_cfg = (llm_cfg.get("site_index") or cfg.get("site_index") or {}) or {}
    if not site_cfg.get("enabled", False):
        return

    api_key = _get_api_key(llm_cfg)
    if not api_key:
        print("ADVERTENCIA: LLM site_index habilitado pero sin API key; se omite docs/index.md.")
        return

    _bu = llm_cfg.get("base_url")
    base_url = None if (_bu is Ellipsis or _bu is ...) else (_bu or None)
    model = _get_str_safe(llm_cfg, "model", "gpt-4o-mini") or "gpt-4o-mini"
    system_prompt_txt = _get_str_safe(llm_cfg, "system_prompt", "")
    system_prompt = system_prompt_txt.strip() or None

    try:
        temperature = float(llm_cfg.get("temperature", 0.2))
    except Exception:
        temperature = 0.2
    try:
        max_tokens = int(llm_cfg.get("max_tokens", 3000))
    except Exception:
        max_tokens = 3000
    try:
        timeout = int(llm_cfg.get("timeout", 120))
    except Exception:
        timeout = 120

    use_summary = bool(site_cfg.get("include_summary_pages", True))
    use_measures = bool(site_cfg.get("include_measures", False))
    use_sources = bool(site_cfg.get("include_data_sources", True))
    use_roles = bool(site_cfg.get("include_roles", True))

    summary_text = read_text(out_ctx / summary_pages_filename) if use_summary and (out_ctx / summary_pages_filename).exists() else ""
    measures_text = read_text(out_ctx / measures_filename) if use_measures and (out_ctx / measures_filename).exists() else ""

    pages_list: List[str] = []
    if rs and rs.pages:
        skip_pages_global = {p.lower() for p in (cfg.get("skip_pages_global") or [])}
        candidates = [p for p in rs.pages if p.lower() not in skip_pages_global]
        pages_list = get_ordered_pages(cfg, rs, candidates)

    sources_md = ""
    if use_sources and ms and ms.data_sources:
        lines = ["### Fuentes de datos (resumen)"]
        for ds in ms.data_sources:
            nm = ds.get("name") or "(sin nombre)"
            lines.append(f"- {md_escape(nm)}")
        sources_md = "\n".join(lines)

    roles_md = ""
    if use_roles and ms and ms.roles:
        lines = ["### Seguridad (RLS)"]
        for r in ms.roles:
            desc = (r.filter_expression or "").strip()
            if desc:
                lines.append(f"- **{md_escape(r.name)}**: `{desc}`")
            else:
                lines.append(f"- **{md_escape(r.name)}**")
        roles_md = "\n".join(lines)

    site_prompt = _get_str_safe(site_cfg, "prompt", "").strip()
    if not site_prompt:
        site_prompt = "Escribe una portada ejecutiva en Markdown para un informe de Power BI."

    bullets_pages = "\n".join([f"- {p}" for p in pages_list]) if pages_list else "(no se detectaron páginas)"
    parts = [
        site_prompt,
        "\n---\n### CONTEXTO GLOBAL — Páginas del informe\n",
        bullets_pages,
    ]
    if summary_text:
        parts.append("\n---\n### CONTEXTO — Resumen por páginas (auto)\n")
        parts.append(summary_text)
    if measures_text:
        parts.append("\n---\n### CONTEXTO — Medidas DAX (auto)\n")
        parts.append(measures_text)
    if sources_md:
        parts.append("\n---\n")
        parts.append(sources_md)
    if roles_md:
        parts.append("\n---\n")
        parts.append(roles_md)

    user_prompt_full = "\n".join(parts)

    try:
        llm_output = _call_llm_chat(
            base_url=base_url,
            api_key=api_key,
            model=model,
            system_prompt=system_prompt,
            user_prompt=user_prompt_full,
            temperature=temperature,
            max_tokens=max_tokens,
            timeout=timeout,
        )
    except Exception as e:
        print(f"ADVERTENCIA: error al generar portada LLM (docs/index.md): {e}")
        return

    target_rel = _get_str_safe(site_cfg, "target_relpath", "index.md").strip() or "index.md"
    target_path = (docs_root / target_rel).resolve()
    write_text(target_path, llm_output)
    print(f"Portada generada por LLM: {target_path}")

# =============================
# Auto-actualización de mkdocs.yml nav
# =============================

def _infer_report_name(project_path: Path) -> str:
    """Extrae el nombre del informe desde la ruta del proyecto.
    Ej: '1.VENTAS.Report' -> 'VENTAS',  '2.COMPRAS.Report' -> 'COMPRAS'
    """
    stem = project_path.name  # e.g. '1.VENTAS.Report'
    # Eliminar prefijo numérico y sufijo '.Report' (case-insensitive)
    name = re.sub(r'^\d+\.', '', stem)       # '1.VENTAS.Report' -> 'VENTAS.Report'
    name = re.sub(r'\.report$', '', name, flags=re.IGNORECASE)  # -> 'VENTAS'
    return name.strip() or stem


def update_mkdocs_nav(mkdocs_yml_path: Path,
                      out_final_root: Path,
                      project_path: Path,
                      page_names_ordered: Optional[List[str]],
                      cfg: Dict[str, Any]) -> None:
    """
    Actualiza dinámicamente la sección `nav` de mkdocs.yml.
    - Mantiene la entrada `Inicio: index.md` fija.
    - Reemplaza el grupo del informe actual con los archivos generados.
    - Usa el nombre del proyecto como título de sección.
    """
    if not mkdocs_yml_path.exists():
        print(f"AVISO: No se encontró mkdocs.yml en {mkdocs_yml_path}")
        return

    report_name = _infer_report_name(project_path)
    idx_width = int((cfg.get("llm", {}) or {}).get("prefix_index_width", 2))

    # Recoger archivos generados en orden
    md_files = sorted(
        [p for p in out_final_root.glob("*.md") if p.name.lower() != "index.md"],
        key=lambda x: x.name.lower()
    )

    # Construir entradas del nav para este informe
    nav_entries = [f"    - Portada: generated/final/index.md"]

    # Mapear slug -> nombre de página legible
    slug_to_page: Dict[str, str] = {}
    if page_names_ordered:
        for i, pname in enumerate(page_names_ordered, 1):
            sl = slugify(pname)
            fname = f"{str(i).zfill(idx_width)}-{sl}.md"
            slug_to_page[fname] = pname

    for md in md_files:
        # Nombre legible: usar el nombre de página original si está disponible
        label = slug_to_page.get(md.name)
        if not label:
            # Fallback: convertir el stem del archivo a título legible
            stem = re.sub(r"^\d+-(?:[cv]-)?", "", md.stem)  # quitar prefijo numérico y 'v-'/'c-'
            stem = stem.replace('-', ' ').replace('_', ' ')
            # Restaurar acentos básicos no es posible fácilmente; usar título capitalizado
            label = stem.title()
        rel_path = f"generated/final/{md.name}"
        nav_entries.append(f"    - {label}: {rel_path}")

    # Leer el yaml como texto plano para preservar comentarios y formato
    raw = mkdocs_yml_path.read_text(encoding='utf-8')
    lines = raw.splitlines()

    # Localizar el bloque nav existente y reemplazarlo
    nav_start = None
    nav_end = None
    in_nav = False
    nav_indent = 0

    for idx, line in enumerate(lines):
        stripped = line.strip()
        if re.match(r'^nav\s*:', line):
            nav_start = idx
            in_nav = True
            nav_indent = len(line) - len(line.lstrip())
            continue
        if in_nav:
            if stripped == '' or (line and not line[0].isspace() and not stripped.startswith('#')):
                # Llegamos al final del bloque nav (línea sin indentación que no es comentario)
                nav_end = idx
                break

    if nav_start is None:
        print("AVISO: No se encontró la sección 'nav:' en mkdocs.yml. El nav no se actualizó.")
        return

    if nav_end is None:
        nav_end = len(lines)

    # Construir nuevo bloque nav
    new_nav_lines = [
        "nav:",
        "  - Inicio: index.md",
        f"  - {report_name}:",
    ] + nav_entries

    # Reemplazar en el texto
    new_lines = lines[:nav_start] + new_nav_lines + lines[nav_end:]
    mkdocs_yml_path.write_text('\n'.join(new_lines) + '\n', encoding='utf-8')
    print(f"mkdocs.yml nav actualizado: sección '{report_name}' con {len(md_files)} páginas.")


# =============================
# Orquestador
# =============================

def main(cfg_override: Optional[Dict[str, Any]] = None, show_usage: bool = True) -> None:
    here = Path(__file__).resolve().parent
    if cfg_override is not None:
        cfg = cfg_override
    else:
        settings_path = here / 'settings.py'
        cfg = load_settings(settings_path)

    try:
        _warn_ellipsis_in_cfg(cfg)
    except Exception:
        pass

    project = Path(cfg.get('project', '.')).resolve()
    out_root = Path(cfg.get('out', 'docs/generated')).resolve()
    out_ctx = out_root / 'context'
    out_final = out_root / 'final'
    docs_root = out_root.parent

    summary_pages_filename = str(cfg.get("summary_pages_filename", "summary_pages.md"))
    measures_filename = str(cfg.get("measures_filename", "measures.md"))
    exclude_visual_types = list(cfg.get("exclude_visual_types", []))
    skip_visuals_without_fields = bool(cfg.get("skip_visuals_without_fields", True))
    include_slicers = bool(cfg.get("include_slicers", True))

    clean_cfg = cfg.get("clean", {}) or {}
    if clean_cfg.get("context", False):
        _clean_dir(out_ctx, patterns=("*.md",))

    llm_cfg = cfg.get("llm", {}) or {}
    pu = llm_cfg.get("partial_update") or {}
    partial_enabled = bool(pu.get("enabled", False))

    if clean_cfg.get("final", False) and not partial_enabled:
        _clean_dir(out_final, patterns=("*.md",))

    if not project.exists():
        print(f"ERROR: No existe la ruta del proyecto: {project}")
        sys.exit(1)

    files = discover_files(project)
    if not ("model_tmdl_list" in files or "model_json" in files):
        print("ADVERTENCIA: No se encontró TMDL ni DataModelSchema/Model.bim")
    if 'report_json' not in files and 'pbir_definition_dir' not in files:
        print("AVISO: No se encontró report.json ni PBIR/definition; intentaré heurísticas mínimas.")

    # --- Modelo
    ms: Optional[ModelSummary] = None
    if 'model_tmdl_list' in files:
        ms = parse_model_tmdl(files['model_tmdl_list'])
    elif 'model_json' in files:
        ms = parse_model_json(files['model_json'])

    # --- Informe
    rs: Optional[ReportSummary] = None
    if 'report_json' in files:
        rs = parse_report_json(files['report_json'])
        try:
            inject_desktop_tab_order(rs, Path(files['report_json']))
        except Exception:
            pass
    if rs is None and 'pbir_definition_dir' in files:
        rs = parse_report_pbir(Path(files['pbir_definition_dir']))
        if rs:
            print(f"Detectado formato PBIR en: {files['pbir_definition_dir']}")

    # Normalización y filtrado global
    if rs:
        norm_map = {p: norm_page(p) for p in rs.pages}
        rs.pages = [norm_map[p] for p in rs.pages]
        for v in rs.visuals:
            v.page = norm_map.get(v.page, norm_page(v.page))

        skip_pages_global = {norm_page(p).lower() for p in (cfg.get("skip_pages_global") or [])}
        if skip_pages_global:
            rs.pages = [p for p in rs.pages if norm_page(p).lower() not in skip_pages_global]
            rs.visuals = [v for v in rs.visuals if norm_page(v.page).lower() not in skip_pages_global]

    # --- Contexto
    out_ctx.mkdir(parents=True, exist_ok=True)
    out_final.mkdir(parents=True, exist_ok=True)

    summary_md = summarize_pages_markdown(
        rs=rs,
        ms=ms,
        exclude_visual_types=exclude_visual_types,
        skip_visuals_without_fields=skip_visuals_without_fields,
        include_slicers=include_slicers,
    )
    write_text(out_ctx / summary_pages_filename, summary_md)

    measures_md = summarize_measures_markdown(ms)
    write_text(out_ctx / measures_filename, measures_md)

    print(f"Resumen por páginas: {out_ctx / summary_pages_filename}")
    print(f"Medidas:             {out_ctx / measures_filename}")

    # --- Imágenes
    page_images: Dict[str, List[Tuple[str, str]]] = {}
    try:
        page_images = prepare_images_for_pages(
            cfg=cfg,
            rs=rs,
            docs_root=docs_root,
            out_final_root=out_final,
            base_dir=here,
        )
    except Exception as e:
        print(f"ADVERTENCIA: error al preparar imágenes: {e}")

    # --- LLM por página
    try:
        generate_final_docs_with_llm(
            cfg=cfg,
            rs=rs,
            ms=ms,
            out_ctx=out_ctx,
            summary_pages_filename=summary_pages_filename,
            measures_filename=measures_filename,
            out_final_root=out_final,
            page_images=page_images,
        )
    except Exception as e:
        print(f"ADVERTENCIA: error al generar documentación final con LLM: {e}")

    # --- Portada
    try:
        generate_site_index_with_llm(
            cfg=cfg,
            rs=rs,
            ms=ms,
            out_ctx=out_ctx,
            summary_pages_filename=summary_pages_filename,
            measures_filename=measures_filename,
            docs_root=out_root.parent,
        )
    except Exception as e:
        print(f"ADVERTENCIA: error al generar portada LLM: {e}")

    # --- Actualizar mkdocs.yml nav (solo cuando NO lo gestiona un orquestador externo)
    if not cfg.get("_skip_nav_update", False):
        try:
            mkdocs_yml_path = here / "mkdocs.yml"
            page_names_ordered: Optional[List[str]] = None
            if rs:
                skip_pages_global_set = {norm_page(p).lower() for p in (cfg.get("skip_pages_global") or [])}
                candidates = [p for p in rs.pages if norm_page(p).lower() not in skip_pages_global_set]
                page_names_ordered = get_ordered_pages(cfg, rs, candidates)
            update_mkdocs_nav(
                mkdocs_yml_path=mkdocs_yml_path,
                out_final_root=out_final,
                project_path=project,
                page_names_ordered=page_names_ordered,
                cfg=cfg,
            )
        except Exception as e:
            print(f"ADVERTENCIA: error al actualizar mkdocs.yml nav: {e}")

    # --- Resumen final de consumo ---
    if show_usage:
        print_usage_summary()

if __name__ == "__main__":
    main()
