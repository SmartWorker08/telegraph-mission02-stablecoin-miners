#!/usr/bin/env python3
"""Strict V2 schema, canonical-intent, SHA-256, and live upstream reachability validator
for Mission 02 (Stablecoin) Telegraph Protocol declarative miners.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys
import time
from typing import Any

import requests
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
YAML_DIR = ROOT / "yamls"

ALLOWED_TOP_KEYS = {
    "version", "kind", "id", "slug", "protocol", "name", "description", "base_url",
    "auth", "docs", "endpoints", "intent_mapping", "input_schema", "output_schema",
    "semantics", "limitations", "cache_ttl_sec", "rate_limit_per_sec",
    "circuit_threshold", "circuit_cooldown_seconds", "pricing",
}
ALLOWED_ENDPOINT_KEYS = {
    "path", "external_path", "method", "description", "intents", "params",
    "param_map", "headers", "body_template", "response_path", "endpoint_base_url",
}
SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

CANONICAL_INTENTS = {
    "ASSET_RESERVE_ATTESTATION_GENERAL",
    "CROSS_CHAIN_STATE_VERIFY_GENERAL",
    "LIQUIDITY_DEPTH_VERIFY_GENERAL",
    "SANCTIONS_SCREENING_MATCH_GENERAL",
    "TRANSACTION_RISK_GENERAL",
    "FRAUD_RISK_GENERAL",
    "WASH_TRADING_DETECTION_GENERAL",
    "SMART_CONTRACT_AUDIT_GENERAL",
    "SECURITY_REVIEW_GENERAL",
    "FX_NOW_EUR",
    "FX_NOW_CAD",
    "FX_NOW_SEK",
}

LIVE_PROBES: dict[str, tuple[str, list[str]]] = {
    "sw08-ethena-reserves": (
        "https://app.ethena.fi/api/positions/current/collateral",
        ["totalBackingAssetsInUsd", "collateral"],
    ),
    "sw08-lifi-stable-routes": (
        "https://li.quest/v1/token?chain=8453&token=USDC",
        ["address", "priceUSD", "volumeUSD24H", "verificationStatus"],
    ),
    "sw08-goplus-wallet-kyt": (
        "https://api.gopluslabs.io/api/v1/address_security/0x8589427373D6D84E98730D7795D8f6f8731FDA16?chain_id=1",
        ["code", "result.sanctioned", "result.blacklist_doubt", "result.phishing_activities"],
    ),
    "sw08-dexscreener-liquidity": (
        "https://api.dexscreener.com/latest/dex/tokens/0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
        ["pairs"],
    ),
    "sw08-sourcify-contract-verify": (
        "https://sourcify.dev/server/v2/contract/1/0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48",
        ["match", "matchId", "runtimeMatch", "address"],
    ),
    "sw08-fx-erapi": (
        "https://open.er-api.com/v6/latest/USD",
        ["rates.EUR", "rates.CAD", "rates.SEK", "provider"],
    ),
}


def resolve_dot_path(obj: Any, dot_path: str) -> tuple[bool, Any]:
    cur = obj
    for part in dot_path.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            return False, None
    return True, cur


def validate_yaml_file(path: pathlib.Path, live: bool = True) -> dict[str, Any]:
    raw = path.read_bytes()
    sha256 = "0x" + hashlib.sha256(raw).hexdigest()
    doc = yaml.safe_load(raw.decode("utf-8"))
    errors: list[str] = []

    if not isinstance(doc, dict):
        return {"file": path.name, "valid": False, "errors": ["Root is not a mapping"]}

    extra_top = set(doc.keys()) - ALLOWED_TOP_KEYS
    if extra_top:
        errors.append(f"Disallowed top-level keys: {sorted(extra_top)}")

    for req in ("version", "kind", "slug", "name", "base_url", "endpoints", "semantics"):
        if req not in doc:
            errors.append(f"Missing required top-level key: {req}")

    if str(doc.get("version")) != "1":
        errors.append(f"version must be '1', got {doc.get('version')!r}")
    if doc.get("kind") != "miner":
        errors.append(f"kind must be 'miner', got {doc.get('kind')!r}")

    slug = str(doc.get("slug", ""))
    if not SLUG_RE.match(slug) or not any(ch.isalpha() for ch in slug):
        errors.append(f"Invalid slug format: {slug!r}")
    if not str(doc.get("base_url", "")).startswith("https://"):
        errors.append("base_url must start with https://")

    auth = doc.get("auth")
    if auth is not None and auth.get("type") != "none":
        errors.append(f"Expected keyless auth.type == 'none', got {auth!r}")

    supported = list((doc.get("semantics") or {}).get("supported_intents") or [])
    if not supported:
        errors.append("semantics.supported_intents must be non-empty")
    for it in supported:
        if it not in CANONICAL_INTENTS:
            errors.append(f"Non-canonical or unknown intent: {it}")

    ep_paths = set()
    ep_intents = set()
    for ep in doc.get("endpoints") or []:
        extra_ep = set(ep.keys()) - ALLOWED_ENDPOINT_KEYS
        if extra_ep:
            errors.append(f"Disallowed endpoint keys on {ep.get('path')}: {sorted(extra_ep)}")
        if not ep.get("description") or not ep.get("intents"):
            errors.append(f"Endpoint {ep.get('path')} missing description or intents")
        ep_paths.add(ep.get("path"))
        ep_intents.update(ep.get("intents") or [])

    if set(supported) != ep_intents:
        errors.append(f"supported_intents {sorted(supported)} != endpoint intents {sorted(ep_intents)}")

    imap = doc.get("intent_mapping") or {}
    for it in supported:
        if it not in imap:
            errors.append(f"Missing intent_mapping entry for {it}")
        elif imap[it].get("endpoint") not in ep_paths:
            errors.append(f"intent_mapping[{it}].endpoint not in endpoints[]")

    probe_result = None
    if live and slug in LIVE_PROBES:
        url, expected_paths = LIVE_PROBES[slug]
        t0 = time.time()
        resp = requests.get(
            url,
            headers={"User-Agent": "SmartWorker08-Telegraph-Validator/1.0"},
            timeout=15,
        )
        ms = int((time.time() - t0) * 1000)
        if resp.status_code != 200:
            errors.append(f"Live probe {url} returned HTTP {resp.status_code}")
        else:
            payload = resp.json()
            missing_paths = [p for p in expected_paths if not resolve_dot_path(payload, p)[0]]
            if missing_paths:
                errors.append(f"Live probe missing expected JSON paths: {missing_paths}")
            probe_result = {
                "url": url,
                "status": resp.status_code,
                "latency_ms": ms,
                "bytes": len(resp.content),
                "verified_paths": expected_paths,
            }

    return {
        "file": path.name,
        "slug": slug,
        "sha256": sha256,
        "bytes": len(raw),
        "intents": supported,
        "valid": len(errors) == 0,
        "errors": errors,
        "live_probe": probe_result,
    }


def main() -> int:
    live = "--offline" not in sys.argv
    files = sorted(YAML_DIR.glob("*.yaml"))
    results = [validate_yaml_file(p, live=live) for p in files]
    print(json.dumps({"count": len(results), "all_valid": all(r["valid"] for r in results), "miners": results}, indent=2))
    return 0 if all(r["valid"] for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
