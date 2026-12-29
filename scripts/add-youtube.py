#!/usr/bin/env python3
"""Add or update a YouTube video entry in data/youtube.yaml.

Used by the daily Morse-novel routine (and any one-off training video) so the
Telegrafi / CW YouTube page stays current.

Does not commit or push. See scripts/README-notiser.md (YouTube-filmer).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = REPO_ROOT / "data" / "youtube.yaml"
VALID_CATEGORIES = ("morsenovell", "traning", "ovrigt")
ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")
LENGTH_RE = re.compile(r"^\d+:[0-5]\d$")


def die(msg: str, code: int = 1) -> None:
    print(f"add-youtube.py: {msg}", file=sys.stderr)
    raise SystemExit(code)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Append or update a video in data/youtube.yaml."
    )
    p.add_argument("--id", required=True, help="YouTube video id (11 characters)")
    p.add_argument("--date", required=True, help="Publication date YYYY-MM-DD (Europe/Stockholm)")
    p.add_argument(
        "--title",
        help="Title shown on the page. If omitted, the title is taken from YouTube oembed.",
    )
    p.add_argument(
        "--category",
        required=True,
        choices=VALID_CATEGORIES,
        help="morsenovell, traning or ovrigt",
    )
    p.add_argument(
        "--wpm",
        default=None,
        help="Speed in WPM, e.g. 25 or 30/35/40/50. Inferred from the title if omitted.",
    )
    p.add_argument(
        "--lang",
        default=None,
        choices=("sv", "en"),
        help="Spoken/written language of the video (sv or en). Inferred from the title if omitted.",
    )
    p.add_argument("--length", default=None, help="Duration as M:SS or MM:SS")
    p.add_argument(
        "--text-file",
        default=None,
        help="Optional path to a .txt file with the story or joke text.",
    )
    return p.parse_args()


def normalize_id(raw: str) -> str:
    raw = raw.strip()
    m = re.search(r"(?:youtu\.be/|v=|/video/|/embed/)([A-Za-z0-9_-]{11})", raw)
    if m:
        raw = m.group(1)
    if not ID_RE.match(raw):
        die(f"invalid YouTube id {raw!r}; expected 11 characters or a youtu.be URL")
    return raw


def parse_date(raw: str) -> str:
    raw = raw.strip()
    try:
        return date.fromisoformat(raw[:10]).isoformat()
    except ValueError:
        die(f"invalid date {raw!r}; expected YYYY-MM-DD")
    raise AssertionError


def fetch_oembed_title(video_id: str) -> str:
    url = f"https://www.youtube.com/oembed?url=https://youtu.be/{video_id}&format=json"
    try:
        with urllib.request.urlopen(url, timeout=20) as resp:
            data = json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        die(f"YouTube oembed returned HTTP {e.code} for {video_id}; not adding it")
    except Exception as e:
        die(f"could not fetch oembed title for {video_id}: {e}")
    title = (data.get("title") or "").strip()
    if not title:
        die(f"oembed for {video_id} had no title")
    return title


SV_TITLE_RE = re.compile(
    r"svenska|siffertr[aä]ning|sp[åa]ret|skogen|lyktan|v[äa]gen|f[åa]gelbordet|"
    r"f[åa]gel|genom",
    re.I,
)
WPM_IN_TITLE_RE = re.compile(
    r"(\d+(?:\s*[\/,→\-–]+\s*\d+)*)\s*WPM",
    re.I,
)


def infer_lang(title: str) -> str | None:
    """Guess sv/en from the title. Swedish novels say 'svenska' or use å/ä/ö."""
    title = title or ""
    if re.search(r"svenska", title, re.I) or SV_TITLE_RE.search(title) or re.search(r"[åäöÅÄÖ]", title):
        return "sv"
    if title.strip():
        return "en"
    return None


def parse_wpm(value: object) -> int | list[int] | None:
    """Normalize a WPM value to an int or a sorted unique list of ints."""
    if value is None or value == "":
        return None
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value if 5 <= value <= 80 else None
    if isinstance(value, float):
        return int(value) if value == int(value) and 5 <= value <= 80 else None
    if isinstance(value, list):
        nums = []
        for item in value:
            parsed = parse_wpm(item)
            if isinstance(parsed, int):
                nums.append(parsed)
            elif isinstance(parsed, list):
                nums.extend(parsed)
        nums = sorted(set(nums))
        if not nums:
            return None
        return nums[0] if len(nums) == 1 else nums
    text = str(value).strip()
    nums = [int(n) for n in re.findall(r"\d+", text) if 5 <= int(n) <= 80]
    if not nums:
        return None
    nums = sorted(set(nums))
    return nums[0] if len(nums) == 1 else nums


def infer_wpm(title: str) -> int | list[int] | None:
    """Read speeds from titles such as '(30 WPM)' or '30/35/40/50 WPM'."""
    match = WPM_IN_TITLE_RE.search(title or "")
    if not match:
        return None
    return parse_wpm(match.group(1))


EN_ALWAYS_CAP = {
    "i", "i'm", "i'll", "i've", "i'd",
    "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday",
    "january", "february", "march", "april", "june", "july", "august",
    "september", "october", "november", "december", "christmas",
}


# Names and places that have appeared in the Morse stories. The ALL-CAPS Morse
# text carries no capital letters, so sentence casing alone loses them.
PROPER_NOUNS = {
    "agnes", "anders", "antarctic", "bertil", "carnegie hall", "anna", "arctic circle", "arthur", "arvid", "astrid",
    "balder", "bengt", "bergen", "bjorn", "borlänge", "brita", "clara",
    "dalarna", "david", "einar", "elm street", "elsa", "erik", "granite point",
    "gunnar", "hannah", "harbor street", "harold", "henrik", "hilda", "ingrid",
    "japan", "jupiter", "karin", "karl", "leksand", "leo", "lina", "linnea",
    "london", "maja", "malia", "malte", "marta", "martin", "millers crossing",
    "mora", "märta", "maya", "new york", "nils", "nora", "norrvik", "oak lane",
    "olaf", "olle", "olof", "orion", "osaka", "oslo", "per", "peter", "petra",
    "river road", "ruth", "sam", "saturn", "sara", "signe", "siljan", "soot", "tom", "tomas",
    "willow creek", "vermont", "montpelier", "christmas eve", "midsummer eve", "new year's eve",
}

# "named x", "heter x" and similar: the next word is a name.
NAMED_RE = re.compile(
    r"\b(named|name is|heter|hette)\s+(?!her\b|him\b|it\b|them\b)([a-zåäö]+)",
)

def restore_proper_nouns(text: str) -> str:
    """Put back capital letters on names and places after ALL-CAPS sentence casing."""
    names = set(PROPER_NOUNS)
    for name in sorted(names, key=len, reverse=True):
        pattern = r"\b" + r"\s+".join(re.escape(part) for part in name.split()) + r"(?:s)?\b"

        def cap(m: re.Match) -> str:
            return " ".join(
                part[0].upper() + part[1:] if part else part
                for part in m.group(0).split(" ")
            )

        text = re.sub(pattern, cap, text, flags=re.I)

    text = re.sub(r"\b([a-z])(?= och [a-z]\b)", lambda m: m.group(1).upper(), text)
    text = re.sub(r"(?<= och )([a-z])\b(?=,)", lambda m: m.group(1).upper(), text)

    def cap_named(m: re.Match) -> str:
        w = m.group(2)
        return f"{m.group(1)} {w[0].upper()}{w[1:]}"

    return NAMED_RE.sub(cap_named, text)


def sentence_case_if_allcaps(text: str, lang: str | None = None) -> str:
    """Convert ALL-CAPS Morse text to readable sentence case; leave mixed-case as is."""
    letters = re.findall(r"[A-Za-zÅÄÖåäö]", text)
    if not letters:
        return text
    lower_count = sum(1 for c in letters if c.islower())
    if lower_count > len(letters) * 0.1:
        return text

    paragraphs = text.split("\n\n")
    out_paras: list[str] = []
    for para in paragraphs:
        s = para.lower()
        # Capitalize first letter of paragraph and after . ? !
        s = re.sub(
            r"(^|[.!?]\s+)([a-zåäö])",
            lambda m: m.group(1) + m.group(2).upper(),
            s,
        )
        if lang != "sv":
            # Capitalize English I / days / months / Christmas
            def cap_en(m: re.Match) -> str:
                w = m.group(0)
                lw = w.lower()
                if lw in EN_ALWAYS_CAP:
                    return lw[0].upper() + lw[1:]
                return w

            s = re.sub(r"\b[A-Za-z']+\b", cap_en, s)
            s = re.sub(r"\b(in|by|of|every|last|next|this)\s+may\b", lambda m: f"{m.group(1)} May", s, flags=re.I)
        out_paras.append(s)
    return restore_proper_nouns("\n\n".join(out_paras))


def clean_story_text(raw: str, title: str | None = None, lang: str | None = None) -> str:
    """Clean a Morse .txt file for human reading on the web.

    - Strips a redundant leading title line (if it matches the video title).
    - Converts standalone BT lines into paragraph breaks.
    - Removes trailing AR/SK/KN prosigns.
    - Converts ALL-CAPS Morse text to sentence case (preserves mixed-case text).
    - Restores capital letters on names and places (known names and words after "named").
    """
    text = raw.replace("\r\n", "\n").replace("\r", "\n").strip()
    if not text:
        return ""

    lines = [line.strip() for line in text.split("\n")]

    # Strip redundant leading title line if present
    if lines and title:
        clean_title = re.sub(
            r"\s*\((?:\d+\s*WPM|svenska,\s*\d+\s*WPM)\)\s*$",
            "",
            title,
            flags=re.I,
        ).strip()
        first = lines[0]
        if first and first.lower() == clean_title.lower():
            lines = lines[1:]
            while lines and not lines[0]:
                lines = lines[1:]

    # Build paragraphs: standalone BT lines or blank lines separate paragraphs;
    # standalone AR/SK/KN lines are dropped.
    paragraphs: list[str] = []
    buf: list[str] = []
    for line in lines:
        if not line or re.fullmatch(r"<?BT>?", line, re.I):
            if buf:
                paragraphs.append(" ".join(buf))
                buf = []
            continue
        if re.fullmatch(r"<?(?:AR|SK|KN)>?", line, re.I):
            continue
        buf.append(line)
    if buf:
        paragraphs.append(" ".join(buf))

    # Strip trailing AR/SK/KN prosign if tacked onto the end of the last paragraph
    if paragraphs:
        paragraphs[-1] = re.sub(r"\s+<?(?:AR|SK|KN)>?\s*$", "", paragraphs[-1]).strip()
        paragraphs = [p for p in paragraphs if p]

    joined = "\n\n".join(paragraphs)
    return sentence_case_if_allcaps(joined, lang=lang).strip()


def yaml_scalar(value: object) -> str:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, list):
        return "[" + ", ".join(yaml_scalar(item) for item in value) + "]"
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return str(value)
    text = str(value)
    if text == "":
        return '""'
    if re.fullmatch(r"[A-Za-z0-9_./+-]+", text) or re.fullmatch(r"\d{4}-\d{2}-\d{2}", text) or re.fullmatch(r"\d+:[0-5]\d", text):
        return text
    escaped = text.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def unquote(raw: str) -> str:
    raw = raw.strip()
    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in {'"', "'"}:
        inner = raw[1:-1]
        return inner.replace('\\"', '"').replace("\\\\", "\\")
    return raw


def parse_yaml_value(raw: str):
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1].strip()
        if not inner:
            return []
        return [parse_yaml_value(part.strip()) for part in inner.split(",")]
    if raw in {"true", "false"}:
        return raw == "true"
    if re.fullmatch(r"-?\d+", raw):
        return int(raw)
    return unquote(raw)


def load_videos(path: Path) -> list[dict]:
    if not path.exists():
        return []
    text = path.read_text(encoding="utf-8")
    videos: list[dict] = []
    current: dict | None = None
    in_list = False
    block_key: str | None = None
    block_lines: list[str] = []

    def finish_block() -> None:
        nonlocal block_key, block_lines
        if block_key is not None and current is not None:
            while block_lines and block_lines[-1] == "":
                block_lines.pop()
            current[block_key] = "\n".join(block_lines)
        block_key = None
        block_lines = []

    for lineno, line in enumerate(text.splitlines(), 1):
        if block_key is not None:
            if line == "" or line.startswith("      "):
                block_lines.append(line[6:] if line.startswith("      ") else "")
                continue
            finish_block()

        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if re.fullmatch(r"videos:\s*", line):
            in_list = True
            continue
        if not in_list:
            continue
        m = re.match(r"^  - (\w+):\s*(.*)$", line)
        if m:
            if current:
                videos.append(current)
            key, val = m.group(1), m.group(2)
            current = {}
            if val in {"|", "|-", "|+"}:
                block_key = key
                block_lines = []
            else:
                current[key] = parse_yaml_value(val)
            continue
        m = re.match(r"^    (\w+):\s*(.*)$", line)
        if m and current is not None:
            key, val = m.group(1), m.group(2)
            if val in {"|", "|-", "|+"}:
                block_key = key
                block_lines = []
            else:
                current[key] = parse_yaml_value(val)
            continue
        die(f"{path} line {lineno}: could not parse {line!r}")

    finish_block()
    if current:
        videos.append(current)
    return videos


HEADER = """# Videos on the @Leifradio YouTube channel (https://www.youtube.com/@Leifradio).
# Only include IDs that have been verified (oembed 200). The shortcode sorts
# newest first and groups by category: traning, morsenovell, ovrigt.
#
# Add or update an entry with:
#   python3 scripts/add-youtube.py --id ID --date YYYY-MM-DD --title "..." --category morsenovell [--lang sv --wpm 25 --length 4:51 --text-file story.txt]
# lang is sv or en; wpm is a number or a list such as [30, 35, 40, 50] when a
# video steps through several speeds. Both can be inferred from the title.

videos:
"""


def dump_field(prefix: str, key: str, value: object) -> str:
    if key == "text" or (isinstance(value, str) and "\n" in value):
        lines = str(value).replace("\r\n", "\n").strip().split("\n")
        out = [f"{prefix}{key}: |\n"]
        for ln in lines:
            out.append(f"      {ln}\n" if ln else "\n")
        return "".join(out)
    return f"{prefix}{key}: {yaml_scalar(value)}\n"


def dump_videos(path: Path, videos: list[dict]) -> None:
    # Newest first, then title, for a stable readable file.
    def sort_key(v: dict) -> tuple:
        return (v.get("date") or "", v.get("title") or "", v.get("id") or "")

    videos = sorted(videos, key=sort_key, reverse=True)
    order = ("id", "date", "title", "category", "lang", "wpm", "length", "text")
    chunks = [HEADER]
    for v in videos:
        first = True
        for key in order:
            if key not in v or v[key] in (None, ""):
                continue
            prefix = "  - " if first else "    "
            chunks.append(dump_field(prefix, key, v[key]))
            first = False
        extras = [k for k in v if k not in order and v[k] not in (None, "")]
        for key in extras:
            prefix = "  - " if first else "    "
            chunks.append(dump_field(prefix, key, v[key]))
            first = False
    path.write_text("".join(chunks), encoding="utf-8")


def main() -> None:
    args = parse_args()
    video_id = normalize_id(args.id)
    day = parse_date(args.date)
    title = (args.title or "").strip()
    if not title:
        title = fetch_oembed_title(video_id)
    length = (args.length or "").strip() or None
    if length and not LENGTH_RE.match(length) and not re.fullmatch(r"\d+:[0-5]\d", length):
        die(f"invalid length {length!r}; expected M:SS or MM:SS")

    videos = load_videos(DATA_FILE)
    existing = next((v for v in videos if v.get("id") == video_id), None)

    lang = (args.lang or "").strip() or None
    wpm = parse_wpm((args.wpm or "").strip() or None)
    if not lang:
        lang = (existing or {}).get("lang") or infer_lang(title)
    if wpm is None:
        wpm = parse_wpm((existing or {}).get("wpm")) or infer_wpm(title)
    if length is None:
        length = (existing or {}).get("length") or None

    text: str | None = None
    if args.text_file:
        tf = Path(args.text_file)
        if not tf.is_file():
            die(f"text file not found: {tf}")
        text = clean_story_text(tf.read_text(encoding="utf-8"), title=title, lang=lang)
    else:
        text = (existing or {}).get("text") or None

    entry: dict = {
        "id": video_id,
        "date": day,
        "title": title,
        "category": args.category,
    }
    if lang:
        entry["lang"] = lang
    if wpm is not None:
        entry["wpm"] = wpm
    if length is not None:
        entry["length"] = length
    if text:
        entry["text"] = text

    if existing:
        videos = [v for v in videos if v.get("id") != video_id]
        action = "updated"
    else:
        action = "added"
    videos.append(entry)
    dump_videos(DATA_FILE, videos)
    print(f"{action} {video_id} ({args.category}) in {DATA_FILE.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
