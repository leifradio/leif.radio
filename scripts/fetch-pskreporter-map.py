#!/usr/bin/env python3
"""Fetch SM4T reception reports from PSKReporter (last 24 h), maintain a rolling
7-day log in data/pskreporter_sm4t.json, and render SV/EN SVG world maps to
static/img/pskreporter-karta-{sv,en}.svg.

Gracefully preserves existing data and exits 0 if PSKReporter is temporarily
unavailable or rate-limited, so automated workflows never break.

Usage:
  python3 scripts/fetch-pskreporter-map.py [--force] [--no-fetch]
"""
from __future__ import annotations

import argparse
import gzip
import html
import json
import math
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

CALL = "SM4T"
HOME = {"lat": 60.5208, "lon": 15.4583, "grid": "JP70RM", "qth": "Borlänge"}
PSK_URL = "https://retrieve.pskreporter.info/query"
USER_AGENT = "leif.radio-pskreporter/1.0 (leif@leif.radio)"
APP_CONTACT = "leif@leif.radio"
FETCH_WINDOW_SEC = 86400
ROLLING_DAYS = 7
ROLLING_WINDOW_SEC = ROLLING_DAYS * 86400
TZ_STOCKHOLM = ZoneInfo("Europe/Stockholm")

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = REPO_ROOT / "data" / "pskreporter_sm4t.json"
WORLD_PATH = REPO_ROOT / "scripts" / "data" / "world-110m.json"
IMG_DIR = REPO_ROOT / "static" / "img"

# Matches static/js/qso-map.js palette
BAND_COLORS: dict[str, str] = {
    "160m": "#7c3aed",
    "80m": "#2563eb",
    "60m": "#0891b2",
    "40m": "#059669",
    "30m": "#65a30d",
    "20m": "#eab308",
    "17m": "#ea580c",
    "15m": "#dc2626",
    "12m": "#db2777",
    "10m": "#c026d3",
    "6m": "#4f46e5",
    "2m": "#0ea5e9",
}
BAND_ORDER = ["2200m", "630m", "160m", "80m", "60m", "40m", "30m", "20m", "17m", "15m", "12m", "10m", "6m", "4m", "2m", "70cm"]
DEFAULT_LEGEND_BANDS = ["80m", "40m", "30m", "20m", "17m", "15m", "10m"]
FALLBACK_COLOR = "#94a3b8"

MODE_LABELS: dict[str, str] = {
    "VARAC": "VarAC",
    "VARA": "VARA",
    "VARA HF": "VARA HF",
    "JS8": "JS8Call",
    "JS8CALL": "JS8Call",
    "FT8": "FT8",
    "FT4": "FT4",
    "CW": "CW",
    "PSK31": "PSK31",
    "PSK63": "PSK63",
    "RTTY": "RTTY",
    "WSPR": "WSPR",
    "OLIVIA": "Olivia",
    "MSK144": "MSK144",
    "Q65": "Q65",
    "ARDOP": "ARDOP",
}

# Amateur band edges in kHz
BAND_RANGES_KHZ: list[tuple[float, float, str]] = [
    (135.7, 137.8, "2200m"),
    (472.0, 479.0, "630m"),
    (1800.0, 2000.0, "160m"),
    (3500.0, 4000.0, "80m"),
    (5250.0, 5450.0, "60m"),
    (7000.0, 7300.0, "40m"),
    (10100.0, 10150.0, "30m"),
    (14000.0, 14350.0, "20m"),
    (18068.0, 18168.0, "17m"),
    (21000.0, 21450.0, "15m"),
    (24890.0, 24990.0, "12m"),
    (28000.0, 29700.0, "10m"),
    (50000.0, 54000.0, "6m"),
    (70000.0, 70500.0, "4m"),
    (144000.0, 148000.0, "2m"),
    (420000.0, 450000.0, "70cm"),
]


def is_our_call(call: str) -> bool:
    c = (call or "").strip().upper()
    if not c:
        return False
    return c == CALL or c.startswith(CALL + "/") or c.endswith("/" + CALL)


def band_from_freq_hz(freq_hz: int | None) -> str:
    if not freq_hz or freq_hz <= 0:
        return ""
    khz = freq_hz / 1000.0
    for lo, hi, name in BAND_RANGES_KHZ:
        if lo <= khz <= hi:
            return name
    return ""


def normalize_mode(raw: str) -> str:
    m = (raw or "").strip().upper()
    if not m:
        return ""
    return MODE_LABELS.get(m, m)


def locator_to_latlon(grid: str) -> tuple[float, float] | None:
    """Convert 4-, 6- or 8-character Maidenhead locator to (lat, lon)."""
    g = (grid or "").strip().upper()
    if len(g) < 4:
        return None
    if not ("A" <= g[0] <= "R" and "A" <= g[1] <= "R" and g[2].isdigit() and g[3].isdigit()):
        return None
    lon = (ord(g[0]) - ord("A")) * 20.0 - 180.0 + int(g[2]) * 2.0
    lat = (ord(g[1]) - ord("A")) * 10.0 - 90.0 + int(g[3]) * 1.0
    if len(g) >= 6 and "A" <= g[4] <= "X" and "A" <= g[5] <= "X":
        lon += (ord(g[4]) - ord("A")) * (2.0 / 24.0) + (1.0 / 24.0)
        lat += (ord(g[5]) - ord("A")) * (1.0 / 24.0) + (0.5 / 24.0)
    else:
        lon += 1.0
        lat += 0.5
    if not (-90.0 <= lat <= 90.0 and -180.0 <= lon <= 180.0):
        return None
    return (round(lat, 4), round(lon, 4))


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2.0) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2.0) ** 2
    return 2.0 * r * math.asin(min(1.0, math.sqrt(a)))


def parse_int(val: str | None) -> int | None:
    if val is None or val == "":
        return None
    try:
        return int(float(val))
    except (ValueError, TypeError):
        return None


def fetch_pskreporter_reports() -> list[dict[str, Any]] | None:
    """Fetch last 24 h reception reports for SM4T. Returns None on transient error."""
    params = {
        "senderCallsign": CALL,
        "flowStartSeconds": str(-FETCH_WINDOW_SEC),
        "rronly": "1",
        "noactive": "1",
        "appcontact": APP_CONTACT,
    }
    url = PSK_URL + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/xml,text/xml,*/*", "Accept-Encoding": "gzip"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            status = getattr(resp, "status", 200)
            if status != 200:
                print(f"warning: PSKReporter HTTP {status}", file=sys.stderr)
                return None
            raw = resp.read()
            if raw[:2] == b"\x1f\x8b":
                raw = gzip.decompress(raw)
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        print(f"warning: PSKReporter fetch failed: {exc}", file=sys.stderr)
        return None

    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        print(f"warning: PSKReporter XML parse error: {exc}", file=sys.stderr)
        return None

    out: list[dict[str, Any]] = []
    for el in root.iter():
        tag = el.tag.split("}")[-1].lower()
        if tag != "receptionreport":
            continue
        attrs = {k.lower(): v for k, v in el.attrib.items()}
        sender = attrs.get("sendercallsign", "")
        if sender and not is_our_call(sender):
            continue
        receiver = (attrs.get("receivercallsign") or "").strip().upper()
        if receiver and is_our_call(receiver):
            continue
        locator = (attrs.get("receiverlocator") or "").strip().upper()
        dxcc = (attrs.get("receiverdxcc") or "").strip()
        freq_hz = parse_int(attrs.get("frequency"))
        band = band_from_freq_hz(freq_hz)
        mode = normalize_mode(attrs.get("mode") or "")
        if mode.upper() == "CW":
            continue
        snr = parse_int(attrs.get("snr"))
        epoch = parse_int(attrs.get("flowstartseconds"))
        if epoch is None:
            continue
        coords = locator_to_latlon(locator)
        out.append({
            "receiver": receiver,
            "locator": locator,
            "lat": coords[0] if coords else None,
            "lon": coords[1] if coords else None,
            "dxcc": dxcc,
            "freq_hz": freq_hz,
            "band": band,
            "mode": mode,
            "snr": snr,
            "epoch": epoch,
        })
    return out


def report_key(rep: dict[str, Any]) -> tuple[Any, ...]:
    return (
        (rep.get("receiver") or "").upper(),
        int(rep.get("epoch") or 0),
        int(rep.get("freq_hz") or 0),
        (rep.get("mode") or "").upper(),
    )


def load_existing_reports() -> list[dict[str, Any]]:
    if not DATA_PATH.exists():
        return []
    try:
        data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
        reps = data.get("reports")
        return reps if isinstance(reps, list) else []
    except Exception as exc:
        print(f"warning: could not read existing {DATA_PATH}: {exc}", file=sys.stderr)
        return []


def merge_and_prune(existing: list[dict[str, Any]], incoming: list[dict[str, Any]], now_epoch: int) -> list[dict[str, Any]]:
    cutoff = now_epoch - ROLLING_WINDOW_SEC
    by_key: dict[tuple[Any, ...], dict[str, Any]] = {}
    for rep in existing + incoming:
        if (rep.get("mode") or "").strip().upper() == "CW":
            continue
        ep = parse_int(str(rep.get("epoch"))) if rep.get("epoch") is not None else None
        if ep is None or ep < cutoff:
            continue
        # Ensure coordinates are populated if locator is valid
        if (rep.get("lat") is None or rep.get("lon") is None) and rep.get("locator"):
            coords = locator_to_latlon(rep["locator"])
            if coords:
                rep = {**rep, "lat": coords[0], "lon": coords[1]}
        by_key[report_key(rep)] = rep
    return sorted(by_key.values(), key=lambda r: (r["epoch"], r.get("receiver", "")))


def summarize(reports: list[dict[str, Any]]) -> dict[str, Any]:
    stations: set[str] = set()
    countries: set[str] = set()
    bands_present: set[str] = set()
    mode_counts: Counter[str] = Counter()
    farthest_km: int | None = None

    for r in reports:
        st = (r.get("receiver") or "").strip().upper() or (r.get("locator") or "").strip().upper()
        if st:
            stations.add(st)
        dxcc = (r.get("dxcc") or "").strip()
        if dxcc:
            countries.add(dxcc)
        b = (r.get("band") or "").strip()
        if b:
            bands_present.add(b)
        m = (r.get("mode") or "").strip()
        if m:
            mode_counts[m] += 1
        if r.get("lat") is not None and r.get("lon") is not None:
            km = round(haversine_km(HOME["lat"], HOME["lon"], r["lat"], r["lon"]))
            if farthest_km is None or km > farthest_km:
                farthest_km = km

    ordered_bands = [b for b in BAND_ORDER if b in bands_present] + sorted(b for b in bands_present if b not in BAND_ORDER)
    ordered_modes = [m for m, _ in mode_counts.most_common()]
    return {
        "reports": len(reports),
        "stations": len(stations),
        "countries": len(countries),
        "bands": ordered_bands,
        "modes": ordered_modes,
        "farthest_km": farthest_km,
    }


# --- Natural Earth I projection (Tom Patterson / Bojan Šavrič) --------------
_A0 = 0.8707
_A1 = -0.131979
_A2 = -0.013791
_A3 = 0.003971
_A4 = -0.001529

_B0 = 1.007226
_B1 = 0.015085
_B2 = -0.044475
_B3 = 0.028874
_B4 = -0.005916


def _ne_raw(lat_deg: float, lon_deg: float) -> tuple[float, float]:
    phi = math.radians(max(-85.0, min(85.0, lat_deg)))
    lam = math.radians(lon_deg)
    phi2 = phi * phi
    phi4 = phi2 * phi2
    x = lam * (_A0 + phi2 * (_A1 + phi2 * (_A2 + phi4 * (_A3 + phi2 * _A4))))
    y = phi * (_B0 + phi2 * (_B1 + phi4 * (_B2 + phi2 * (_B3 + phi2 * _B4))))
    return x, y


# Map viewport inside 960x540 SVG
SVG_W = 960.0
SVG_H = 540.0
MAP_X0 = 18.0
MAP_X1 = 942.0
MAP_Y0 = 56.0
MAP_Y1 = 474.0

# Natural Earth raw bounds for lat in [-58, 82], lon in [-180, 180]
_X_MAX = _ne_raw(0.0, 180.0)[0]
_Y_MIN = _ne_raw(-58.0, 0.0)[1]
_Y_MAX = _ne_raw(82.0, 0.0)[1]


def project(lat_deg: float, lon_deg: float) -> tuple[float, float]:
    rx, ry = _ne_raw(lat_deg, lon_deg)
    # Fit aspect-preserving inside [MAP_X0..MAP_X1] x [MAP_Y0..MAP_Y1]
    scale_x = (MAP_X1 - MAP_X0) / (2.0 * _X_MAX)
    scale_y = (MAP_Y1 - MAP_Y0) / (_Y_MAX - _Y_MIN)
    scale = min(scale_x, scale_y)
    cx = (MAP_X0 + MAP_X1) / 2.0
    cy = (MAP_Y0 + MAP_Y1) / 2.0
    mid_y = (_Y_MIN + _Y_MAX) / 2.0
    px = cx + rx * scale
    py = cy - (ry - mid_y) * scale
    return round(px, 1), round(py, 1)


def great_circle_segments(lat1: float, lon1: float, lat2: float, lon2: float, steps: int = 40) -> list[list[tuple[float, float]]]:
    """Spherical interpolation returning one or more polyline segments split at the antimeridian."""
    p1, l1 = math.radians(lat1), math.radians(lon1)
    p2, l2 = math.radians(lat2), math.radians(lon2)
    x1, y1, z1 = math.cos(p1) * math.cos(l1), math.cos(p1) * math.sin(l1), math.sin(p1)
    x2, y2, z2 = math.cos(p2) * math.cos(l2), math.cos(p2) * math.sin(l2), math.sin(p2)
    dot = max(-1.0, min(1.0, x1 * x2 + y1 * y2 + z1 * z2))
    omega = math.acos(dot)
    if omega < 1e-4:
        return [[project(lat1, lon1), project(lat2, lon2)]]

    sin_omega = math.sin(omega)
    segments: list[list[tuple[float, float]]] = [[]]
    prev_lon: float | None = None
    for i in range(steps + 1):
        t = i / steps
        a = math.sin((1.0 - t) * omega) / sin_omega
        b = math.sin(t * omega) / sin_omega
        x = a * x1 + b * x2
        y = a * y1 + b * y2
        z = a * z1 + b * z2
        lat = math.degrees(math.atan2(z, math.hypot(x, y)))
        lon = math.degrees(math.atan2(y, x))
        if prev_lon is not None and abs(lon - prev_lon) > 180.0:
            if segments[-1]:
                segments.append([])
        segments[-1].append(project(lat, lon))
        prev_lon = lon
    return [seg for seg in segments if len(seg) >= 2]


def globe_outline_path() -> str:
    pts: list[tuple[float, float]] = []
    # Top edge (lat 82, lon -180..180)
    for lon in range(-180, 181, 10):
        pts.append(project(82.0, float(lon)))
    # Right edge (lon 180, lat 82..-58)
    for lat in range(80, -59, -4):
        pts.append(project(float(lat), 180.0))
    pts.append(project(-58.0, 180.0))
    # Bottom edge (lat -58, lon 180..-180)
    for lon in range(180, -181, -10):
        pts.append(project(-58.0, float(lon)))
    # Left edge (lon -180, lat -58..82)
    for lat in range(-56, 83, 4):
        pts.append(project(float(lat), -180.0))
    return "M" + "L".join(f"{x} {y}" for x, y in pts) + "Z"


def build_world_paths() -> tuple[str, str]:
    """Return (other_countries_d, sweden_d) SVG path strings."""
    features = json.loads(WORLD_PATH.read_text(encoding="utf-8"))
    other_parts: list[str] = []
    se_parts: list[str] = []
    for feat in features:
        target = se_parts if feat.get("id") == "SE" else other_parts
        for ring in feat.get("rings") or []:
            pts = [project(max(-58.0, min(82.0, pt[1])), pt[0]) for pt in ring]
            if len(pts) >= 3:
                target.append("M" + "L".join(f"{x} {y}" for x, y in pts) + "Z")
    return "".join(other_parts), "".join(se_parts)


def build_graticule_path() -> str:
    parts: list[str] = []
    for lat in (-30, 0, 30, 60):
        pts = [project(float(lat), float(lon)) for lon in range(-180, 181, 10)]
        parts.append("M" + "L".join(f"{x} {y}" for x, y in pts))
    for lon in (-120, -60, 0, 60, 120):
        pts = [project(float(lat), float(lon)) for lat in range(-58, 83, 5)]
        parts.append("M" + "L".join(f"{x} {y}" for x, y in pts))
    return "".join(parts)


def unique_station_points(reports: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Collapse reports into unique plottable stations, keeping latest band/mode/snr."""
    by_st: dict[str, dict[str, Any]] = {}
    for r in reports:
        if r.get("lat") is None or r.get("lon") is None:
            continue
        key = (r.get("receiver") or "").strip().upper() or (r.get("locator") or "").strip().upper()
        if not key:
            continue
        prev = by_st.get(key)
        if prev is None or int(r.get("epoch") or 0) >= int(prev.get("epoch") or 0):
            by_st[key] = {
                "receiver": r.get("receiver") or key,
                "lat": float(r["lat"]),
                "lon": float(r["lon"]),
                "band": r.get("band") or "",
                "mode": r.get("mode") or "",
                "dxcc": r.get("dxcc") or "",
                "epoch": int(r.get("epoch") or 0),
            }
    return list(by_st.values())


def render_svg(lang: str, reports: list[dict[str, Any]], summary: dict[str, Any], now_utc: datetime) -> str:
    now_se = now_utc.astimezone(TZ_STOCKHOLM)
    tz_label = now_se.tzname() or "CET"
    updated_str = now_se.strftime(f"%Y-%m-%d %H:%M {tz_label}")

    sv = lang == "sv"
    title_text = "SM4T på PSKReporter – senaste 7 dygnen" if sv else "SM4T on PSKReporter – last 7 days"
    if summary["stations"] > 0:
        st_n = summary["stations"]
        co_n = summary["countries"]
        modes_str = ", ".join(summary["modes"][:4])
        if len(summary["modes"]) > 4:
            modes_str += "…"
        if sv:
            st_lbl = "station" if st_n == 1 else "stationer"
            co_lbl = "land" if co_n == 1 else "länder"
            stat_parts = [f"{st_n} {st_lbl}"]
            if co_n > 0:
                stat_parts.append(f"{co_n} {co_lbl}")
            if modes_str:
                stat_parts.append(modes_str)
            if summary.get("farthest_km"):
                stat_parts.append(f"max {summary['farthest_km']:,} km".replace(",", " "))
        else:
            st_lbl = "station" if st_n == 1 else "stations"
            co_lbl = "country" if co_n == 1 else "countries"
            stat_parts = [f"{st_n} {st_lbl}"]
            if co_n > 0:
                stat_parts.append(f"{co_n} {co_lbl}")
            if modes_str:
                stat_parts.append(modes_str)
            if summary.get("farthest_km"):
                stat_parts.append(f"max {summary['farthest_km']:,} km")
        stats_line = " · ".join(stat_parts)
        desc_text = f"{title_text}: {stats_line}."
    else:
        stats_line = "Digitala moder · 0 stationer" if sv else "Digital modes · 0 stations"
        desc_text = (
            "Världskarta över var SM4T har hörts på PSKReporter senaste 7 dygnen. Inga mottagningsrapporter just nu."
            if sv
            else "World map of where SM4T has been heard on PSKReporter over the last 7 days. No reception reports right now."
        )

    updated_label = f"Uppdaterad {updated_str}" if sv else f"Updated {updated_str}"
    globe_d = globe_outline_path()
    world_d, sweden_d = build_world_paths()
    grat_d = build_graticule_path()

    stations = unique_station_points(reports)
    hx, hy = project(HOME["lat"], HOME["lon"])

    arcs_svg: list[str] = []
    dots_svg: list[str] = []
    for st in stations:
        color = BAND_COLORS.get(st["band"], FALLBACK_COLOR)
        for seg in great_circle_segments(HOME["lat"], HOME["lon"], st["lat"], st["lon"]):
            d = "M" + "L".join(f"{x} {y}" for x, y in seg)
            arcs_svg.append(
                f'<path d="{d}" fill="none" stroke="{color}" stroke-opacity="0.58" stroke-width="1.45" stroke-linecap="round"/>'
            )
        sx, sy = project(st["lat"], st["lon"])
        dots_svg.append(
            f'<circle cx="{sx}" cy="{sy}" r="3.8" fill="{color}" stroke="#2B2A22" stroke-width="0.95"/>'
        )

    empty_svg = ""
    if not stations:
        msg1 = "Inga mottagningsrapporter senaste 7 dygnen" if sv else "No reception reports in the last 7 days"
        msg2 = (
            "Kartan uppdateras automatiskt så snart SM4T hörs på PSKReporter"
            if sv
            else "The map updates automatically as soon as SM4T is heard on PSKReporter"
        )
        empty_svg = (
            '<g>'
            '<rect x="240" y="346" width="480" height="54" rx="10" fill="#2B2A22" fill-opacity="0.88" stroke="#EDE6D3" stroke-opacity="0.24" stroke-width="1"/>'
            f'<text x="480" y="369" text-anchor="middle" font-size="13.5" font-weight="600" fill="#EDE6D3">{html.escape(msg1)}</text>'
            f'<text x="480" y="388" text-anchor="middle" font-size="11.5" fill="#EDE6D3" fill-opacity="0.72">{html.escape(msg2)}</text>'
            '</g>'
        )

    # Legend items
    legend_bands = summary["bands"] if summary["bands"] else DEFAULT_LEGEND_BANDS
    legend_opacity = "1" if summary["bands"] else "0.55"
    legend_label = "Band:" if sv else "Bands:"
    legend_parts: list[str] = [
        f'<text x="20" y="499" font-size="11.5" font-weight="600" fill="#EDE6D3" fill-opacity="0.78">{legend_label}</text>'
    ]
    lx = 68.0
    for b in legend_bands[:10]:
        col = BAND_COLORS.get(b, FALLBACK_COLOR)
        legend_parts.append(
            f'<circle cx="{lx}" cy="495" r="4.2" fill="{col}" fill-opacity="{legend_opacity}"/>'
            f'<text x="{lx + 8}" y="499" font-size="11.5" fill="#EDE6D3" fill-opacity="0.88">{html.escape(b)}</text>'
        )
        lx += 16 + len(b) * 7.4 + 14

    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {int(SVG_W)} {int(SVG_H)}" width="{int(SVG_W)}" height="{int(SVG_H)}" role="img" aria-labelledby="title desc" lang="{lang}">',
        f'<title id="title">{html.escape(title_text)}</title><desc id="desc">{html.escape(desc_text)}</desc>',
        '<defs>'
        f'<clipPath id="frame"><rect width="{int(SVG_W)}" height="{int(SVG_H)}" rx="14" ry="14"/></clipPath>'
        f'<clipPath id="globe"><path d="{globe_d}"/></clipPath>'
        '</defs>',
        '<style>'
        'text{font-family:"IBM Plex Sans",Bitter,"Helvetica Neue",Arial,sans-serif}'
        '.halo{paint-order:stroke;stroke:#2B2A22;stroke-width:3.4px;stroke-linejoin:round}'
        '</style>',
        '<g clip-path="url(#frame)">',
        f'<rect width="{int(SVG_W)}" height="{int(SVG_H)}" fill="#2B2A22"/>',
        # Header
        f'<text x="20" y="34" font-size="16" font-weight="700" fill="#EDE6D3">{html.escape(title_text)}</text>',
        f'<text x="940" y="34" text-anchor="end" font-size="12.5" fill="#EDE6D3" fill-opacity="0.82">{html.escape(stats_line)}</text>',
        '<line x1="20" y1="46" x2="940" y2="46" stroke="#EDE6D3" stroke-opacity="0.14" stroke-width="1"/>',
        # Globe ocean + graticule + landmasses
        f'<path d="{globe_d}" fill="#23221B"/>',
        '<g clip-path="url(#globe)">',
        f'<path d="{grat_d}" fill="none" stroke="#EDE6D3" stroke-opacity="0.08" stroke-width="0.7"/>',
        f'<path d="{world_d}" fill="#38362B" fill-rule="evenodd" stroke="#EDE6D3" stroke-opacity="0.32" stroke-width="0.6" stroke-linejoin="round"/>',
        f'<path d="{sweden_d}" fill="#4A473A" fill-rule="evenodd" stroke="#EDE6D3" stroke-opacity="0.68" stroke-width="0.8" stroke-linejoin="round"/>',
        # Great-circle paths & receiver dots
        "".join(arcs_svg),
        "".join(dots_svg),
        # Home QTH Borlänge
        f'<circle cx="{hx}" cy="{hy}" r="8.5" fill="#E0A030" fill-opacity="0.26"/>',
        f'<circle cx="{hx}" cy="{hy}" r="4.2" fill="#E0A030" stroke="#2B2A22" stroke-width="1.2"/>',
        f'<text class="halo" x="{round(hx + 10, 1)}" y="{round(hy + 4, 1)}" font-size="12" font-weight="700" fill="#E0A030">SM4T · Borlänge</text>',
        '</g>',
        f'<path d="{globe_d}" fill="none" stroke="#EDE6D3" stroke-opacity="0.18" stroke-width="0.9"/>',
        empty_svg,
        # Footer
        '<line x1="20" y1="480" x2="940" y2="480" stroke="#EDE6D3" stroke-opacity="0.14" stroke-width="1"/>',
        "".join(legend_parts),
        f'<text x="20" y="523" font-size="11" fill="#EDE6D3" fill-opacity="0.68">{html.escape(updated_label)}</text>',
        '<text x="940" y="523" text-anchor="end" font-size="11.5" font-weight="600" fill="#E0A030">Leif.radio</text>',
        '</g></svg>\n',
    ]
    return "".join(parts)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="Always rewrite JSON and SVG files even if reports did not change")
    ap.add_argument("--no-fetch", action="store_true", help="Skip live PSKReporter fetch and re-render from existing JSON")
    args = ap.parse_args()

    now_utc = datetime.now(timezone.utc)
    now_epoch = int(now_utc.timestamp())

    existing = load_existing_reports()
    incoming: list[dict[str, Any]] = []
    fetch_ok = True
    if not args.no_fetch:
        fetched = fetch_pskreporter_reports()
        if fetched is None:
            fetch_ok = False
        else:
            incoming = fetched

    merged = merge_and_prune(existing, incoming, now_epoch)
    old_keys = [report_key(r) for r in existing]
    new_keys = [report_key(r) for r in merged]
    reports_changed = old_keys != new_keys

    summary = summarize(merged)
    payload = {
        "callsign": CALL,
        "home": HOME,
        "updated": now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "window_days": ROLLING_DAYS,
        "summary": summary,
        "reports": merged,
    }

    sv_path = IMG_DIR / "pskreporter-karta-sv.svg"
    en_path = IMG_DIR / "pskreporter-karta-en.svg"
    files_missing = not (DATA_PATH.exists() and sv_path.exists() and en_path.exists())

    if reports_changed or files_missing or args.force:
        DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
        DATA_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        IMG_DIR.mkdir(parents=True, exist_ok=True)
        sv_path.write_text(render_svg("sv", merged, summary, now_utc), encoding="utf-8")
        en_path.write_text(render_svg("en", merged, summary, now_utc), encoding="utf-8")

    status = "ok" if fetch_ok else "fallback (PSKReporter unreachable)"
    print(
        f"pskreporter: {status}; fetched={len(incoming)}, rolling7d={len(merged)}, "
        f"stations={summary['stations']}, countries={summary['countries']}, changed={reports_changed}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
