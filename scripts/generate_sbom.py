#!/usr/bin/env python3
"""
Deterministic CycloneDX v1.5 SBOM generator for REMI Enterprise Clean.
Zero external dependencies (Python standard library only) for air-gapped reproducibility.
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_SBOM = ROOT / "sbom" / "remi-enterprise-clean-sbom.cdx.json"

REQ_FILES = [
    ROOT / "requirements.txt",
    ROOT / "requirements-dev.txt",
]
PYPROJECT = ROOT / "pyproject.toml"


def parse_req_line(line: str, source: str, scope: str = "required") -> dict | None:
    line = line.strip().strip(",").strip('"').strip("'")
    if not line or line.startswith("#") or line.startswith("-r"):
        return None
    match = re.match(r"^([A-Za-z0-9_.\-]+)(?:\[[^\]]+\])?(.*)$", line)
    if not match:
        return None
    name, spec = match.group(1), match.group(2).strip()
    if not re.match(r"^[A-Za-z0-9][A-Za-z0-9_.\-]*$", name):
        return None
    version = spec.lstrip("=<>!~") if spec else "unspecified"
    purl_ver = f"@{version}" if re.match(r"^[0-9]", version) else ""
    return {
        "type": "library",
        "scope": scope,
        "bom-ref": f"pypi:{name.lower()}:{version}",
        "name": name,
        "version": version,
        "purl": f"pkg:pypi/{name.lower()}{purl_ver}",
        "properties": [
            {"name": "remi:source-manifest", "value": source},
            {"name": "remi:constraint", "value": spec or "*"},
        ],
    }


def parse_requirements(path: Path) -> list[dict]:
    if not path.exists():
        return []
    scope = "optional" if "dev" in path.name else "required"
    items = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        comp = parse_req_line(raw, path.name, scope=scope)
        if comp:
            items.append(comp)
    return items


def parse_pyproject(path: Path) -> list[dict]:
    if not path.exists():
        return []
    items = []
    in_deps = False
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if s.startswith("[") and not s.startswith("dependencies"):
            in_deps = False
        if re.match(r"^dependencies\s*=\s*\[", s):
            in_deps = True
            continue
        if in_deps and s.startswith("]"):
            in_deps = False
            continue
        if in_deps:
            comp = parse_req_line(s, "pyproject.toml", scope="required")
            if comp:
                items.append(comp)
    return items


def build_sbom() -> dict:
    seen = set()
    components = []
    for req in REQ_FILES:
        for comp in parse_requirements(req):
            if comp["bom-ref"] not in seen:
                seen.add(comp["bom-ref"])
                components.append(comp)
    for comp in parse_pyproject(PYPROJECT):
        if comp["bom-ref"] not in seen:
            seen.add(comp["bom-ref"])
            components.append(comp)

    components.sort(key=lambda c: c["bom-ref"])

    return {
        "$schema": "http://cyclonedx.org/schema/bom-1.5.schema.json",
        "bomFormat": "CycloneDX",
        "specVersion": "1.5",
        "serialNumber": "urn:uuid:7a477c19-9278-47f9-8a36-1e6e1aca4078",
        "version": 1,
        "metadata": {
            "component": {
                "type": "application",
                "bom-ref": "remi-enterprise-clean@1.0.0",
                "name": "remi-enterprise-clean",
                "version": "1.0.0",
                "licenses": [{"license": {"id": "MIT"}}],
                "purl": "pkg:github/Jramone3/REMI_Enterprise_Clean@v1.0.0",
            },
            "properties": [
                {"name": "nlnet:grant-application", "value": "2026-11-0db (CodeSupply_Fund)"},
                {"name": "security:gpg-key-id", "value": "7A477C199278F7F9"},
                {"name": "security:gpg-fingerprint", "value": "8A361E6E1ACA4077898B9B5A7A477C199278F7F9"},
                {"name": "architecture:mode", "value": "sovereign-local-first-airgapped"},
            ],
        },
        "components": components,
    }


def main() -> None:
    OUT_SBOM.parent.mkdir(parents=True, exist_ok=True)
    sbom = build_sbom()
    payload = json.dumps(sbom, indent=2, ensure_ascii=False) + "\n"
    OUT_SBOM.write_text(payload, encoding="utf-8")
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"[OK] Generated {OUT_SBOM.relative_to(ROOT)} ({len(sbom['components'])} components)")
    print(f"[OK] SHA256: {digest}")


if __name__ == "__main__":
    main()
