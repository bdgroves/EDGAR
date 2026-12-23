# edgar/config.py
# Central config for the EDGAR project

import os

# ── Paths resolve correctly whether run from project root or data/ ──
_HERE = os.path.dirname(os.path.abspath(__file__))  # always the edgar/ root

# ── Team identifiers ──────────────────────────────────────────────
MARINERS_ID       = 136
MARINERS_ABBREV   = "SEA"
TACOMA_ID       = 529
TACOMA_ABBREV     = "TAC"

# ── AL West competitors ───────────────────────────────────────────
AL_WEST = {
    "SEA": {"name": "Mariners",  "id": 136, "color": "#005C5C"},
    "HOU": {"name": "Astros",    "id": 117, "color": "#EB6E1F"},
    "TEX": {"name": "Rangers",   "id": 140, "color": "#003278"},
    "LAA": {"name": "Angels",    "id": 108, "color": "#BA0021"},
    "ATH": {"name": "Athletics", "id": 133, "color": "#003831"},  # MLB abbreviation since the move from Oakland
}

# ── Mariners brand colors ─────────────────────────────────────────
COLORS = {
    "navy":      "#0C2340",
    "teal":      "#005C5C",
    "silver":    "#C4CED4",
    "white":     "#FFFFFF",
    "gold":      "#C0922B",
    "bg_dark":   "#080F1A",
    "bg_card":   "#0D1E30",
    "text_dim":  "#7A94A8",
}

# ── Season ────────────────────────────────────────────────────────
# Works itself out: last season stays up all winter as the final page, and the
# new one takes over on March 25, about when the regular season opens. The
# fetchers keep the old file until there are real games to show. To force a
# year, set EDGAR_SEASON.
from datetime import date as _date
_t = _date.today()
SEASON = int(os.environ.get("EDGAR_SEASON") or (_t.year if (_t.month, _t.day) >= (3, 25) else _t.year - 1))

# ── Output paths (always relative to project root) ───────────────
DATA_DIR  = os.path.join(_HERE, "data", "cache")
DOCS_DIR  = os.path.join(_HERE, "docs")
ASSET_DIR = os.path.join(_HERE, "docs", "assets", "data")
