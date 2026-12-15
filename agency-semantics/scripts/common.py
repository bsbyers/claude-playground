"""Shared helpers: cached HTTP GET, paths, tidy-CSV writer.

Every API response is cached under data/raw/<source>/ keyed by a hash of the URL,
so re-running any script reproduces results offline from the cache.
"""
from __future__ import annotations

import hashlib
import json
import os
import time
from pathlib import Path
from urllib.parse import quote, urlencode

import requests

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
CLEAN = ROOT / "data" / "clean"
FIG = ROOT / "figures"
UA = "research-client/0.1 (academic text-trend study)"
MAILTO = "research-client@example.org"  # generic, per privacy guardrail
OFFLINE = os.environ.get("OFFLINE") == "1"  # 1 = never hit the network

_last_call: dict[str, float] = {}


def cache_path(source: str, url: str, ext: str = "json") -> Path:
    h = hashlib.sha1(url.encode()).hexdigest()[:16]
    d = RAW / source
    d.mkdir(parents=True, exist_ok=True)
    return d / f"{h}.{ext}"


def get(source: str, base: str, params: dict | None = None, *, min_interval: float = 0.2,
        retries: int = 5, timeout: int = 120, as_json: bool = True, ok_check=None,
        backoff: float = 10.0, space20: bool = False):
    """GET with on-disk cache, per-source rate limit and retries.

    Returns parsed JSON (as_json) or text. Raises RuntimeError after retries.
    ok_check(text) -> bool lets a caller reject soft errors (e.g. rate-limit pages with 200).
    """
    q = "" if not params else (urlencode(params, doseq=True, safe=":,()\"", quote_via=quote) if space20 else urlencode(params, doseq=True, safe=":,()\""))
    url = base + ("?" + q if params else "")
    p = cache_path(source, url, "json" if as_json else "txt")
    if p.exists():
        txt = p.read_text()
        return json.loads(txt) if as_json else txt
    if OFFLINE:
        raise RuntimeError(f"OFFLINE and not cached: {url}")
    err = None
    for attempt in range(retries):
        wait = min_interval - (time.time() - _last_call.get(source, 0))
        if wait > 0:
            time.sleep(wait)
        _last_call[source] = time.time()
        try:
            r = requests.get(url, headers={"User-Agent": UA}, timeout=timeout)
            txt = r.text
            if r.status_code == 200 and (ok_check is None or ok_check(txt)):
                if as_json:
                    data = json.loads(txt)
                p.write_text(txt)
                (p.with_suffix(".url")).write_text(url)
                return data if as_json else txt
            err = f"HTTP {r.status_code}: {txt[:160]!r}"
        except Exception as e:  # network or JSON error
            err = repr(e)[:200]
        time.sleep(backoff * (attempt + 1))
    raise RuntimeError(f"failed {url}: {err}")


def write_tidy(df, name: str):
    """Write a tidy long CSV with the standard columns first."""
    cols = ["source", "lang", "country", "term", "period", "count", "total", "rate"]
    rest = [c for c in df.columns if c not in cols]
    df = df[[c for c in cols if c in df.columns] + rest]
    CLEAN.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN / name, index=False)
    return df
