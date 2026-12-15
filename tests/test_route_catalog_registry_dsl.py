from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC_PATH = ROOT / "src" / "registry" / "route-catalog.registry.policy"
PROJECTION_PATH = ROOT / "src" / "registry" / "generated" / "route-catalog.projection.json"
META_PATH = ROOT / "src" / "registry" / "generated" / "route-catalog.projection.json.meta.json"
TOON_PATH = ROOT / "src" / "registry" / "generated" / "route-catalog.toon"
CATALOG_PATH = ROOT / "docs" / "llm" / "route_catalog.yaml"


def _sha256_prefixed(path: Path) -> str:
    return "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()


def _extract_route_uris(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    try:
        import yaml  # type: ignore
    except ImportError:
        uris = re.findall(r"^\s*-\s+uri:\s*([^\s#]+)", text, flags=re.MULTILINE)
        return sorted(uris)
    doc = yaml.safe_load(text)
    uris: list[str] = []
    for items in (doc.get("routes") or {}).values():
        if isinstance(items, list):
            for entry in items:
                if isinstance(entry, dict) and isinstance(entry.get("uri"), str):
                    uris.append(entry["uri"])
    return sorted(uris)


def test_route_catalog_registry_dsl_artifacts_and_digests() -> None:
    for artifact in (SPEC_PATH, PROJECTION_PATH, META_PATH, TOON_PATH, CATALOG_PATH):
        assert artifact.is_file(), f"Missing artifact: {artifact}"
        assert artifact.stat().st_size > 0, f"Empty artifact: {artifact}"

    expected_uris = _extract_route_uris(CATALOG_PATH)
    assert len(expected_uris) == 14

    projection = json.loads(PROJECTION_PATH.read_text(encoding="utf-8"))
    meta = json.loads(META_PATH.read_text(encoding="utf-8"))

    entries = projection["entries"]
    assert projection["entry_count"] == 14
    assert [entry["uri"] for entry in entries] == expected_uris
    assert projection["grants_execution_authority"] is False

    source_digest = _sha256_prefixed(CATALOG_PATH)
    for entry in entries:
        assert entry["source_kind"] == "uri-function"
        assert entry["source_path"] == "docs/llm/route_catalog.yaml"
        assert entry["content_sha256"] == source_digest

    assert meta["projectionId"] == "ROUTE_CATALOG_V1"
    assert meta["entryCount"] == 14
    assert meta["specSha256"] == _sha256_prefixed(SPEC_PATH)
    assert meta["artifactSha256"] == _sha256_prefixed(PROJECTION_PATH)

    toon_meta = [item for item in meta["extraArtifacts"] if item["format"] == "toon@1"]
    assert len(toon_meta) == 1
    assert toon_meta[0]["path"] == "src/registry/generated/route-catalog.toon"
    assert toon_meta[0]["artifactSha256"] == _sha256_prefixed(TOON_PATH)

    toon_text = TOON_PATH.read_text(encoding="utf-8")
    for uri in expected_uris:
        assert uri in toon_text
