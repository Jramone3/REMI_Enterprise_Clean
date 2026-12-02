# REMI Enterprise Clean: Sovereign Multi-Agent Architecture

*[Leer en Español](README.md)*

**REMI Enterprise Clean** is the optimized, sanitized, and modular edition of the **REMI** Sovereign AI Agent Framework. Purpose-built for secure enterprise environments, it enables autonomous local (or containerized) deployment and deterministic multi-agent orchestration without legacy binaries or development artifacts.

Within the repository ecosystem, **REMI Enterprise Clean** provides a lightweight, auditable footprint alongside the core perception engine (`Jramone3/REMI_IA_Core`) and the full enterprise suite (`Jramone3/REMI_Enterprise_Suite`).

---

## Repository Architecture

* **`core/`**: Inference core, REPL command orchestrator, context engines, and primary runtime logic.
* **`modules/`**: Specialized perception engines and gateway integrations.
* **`reports_analytics/`**: Reporting engine, commercial manifests, and analytical utilities.
* **`tests/`**: Automated test suite verified continuously via GitHub Actions (`ci-clean.yml`).
* **`Dockerfile` / `docker-compose.yml`**: Containerized setup for isolated deployments.

---

## Deployment & Quick Start

### 1. Set up the virtual environment and install dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt

```

### 2. Launch the orchestrator and run tests

# Launch the interactive REPL orchestrator
```bash
python3 core/remi_orchestrator.py

```
# Run the automated test suite
```bash
PYTHONPATH=. pytest -q

```
### 3. Container deployment (optional)
```bash
docker compose up -d --build

```
---

## Security, Governance & License

- Clean Repository Footprint: Strict dependency isolation without bloated binaries.

- Local Sovereignty: Engineered for execution on isolated local nodes meeting enterprise data privacy standards.

- License: Distributed under the terms of the LICENSE file in the repository root.


Architect & Maintainer: Jramonrivasg (Jramone3) · Node: ramon-desktop (Aragua, Venezuela).
