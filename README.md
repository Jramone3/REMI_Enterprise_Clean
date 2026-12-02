# REMI Enterprise Clean: Sovereign Multi-Agent Architecture

*[Read in English](README_EN.md)*

**REMI Enterprise Clean** es la edición optimizada, saneada y modular del núcleo de Inteligencia Artificial Soberano **REMI**. Diseñado para entornos empresariales seguros, despliegues autónomos locales (o mediante contenedores) y orquestación determinista de agentes sin binarios pesados ni artefactos residuales.

Dentro del ecosistema de repositorios, **REMI Enterprise Clean** ofrece una base ligera y auditable, complementando al núcleo modular y de percepción (`Jramone3/REMI_IA_Core`) y a la suite empresarial completa (`Jramone3/REMI_Enterprise_Suite`).

---

## Arquitectura del Repositorio

* **`core/`**: Núcleo de inferencia, orquestación de comandos REPL, motores de contexto y componentes lógicos principales.
* **`modules/`**: Módulos de percepción y pasarelas especializadas.
* **`reports_analytics/`**: Motor de reportes, manifiestos comerciales y utilidades analíticas.
* **`tests/`**: Suite de pruebas automatizadas verificada mediante integración continua (`ci-clean.yml`).
* **`Dockerfile` / `docker-compose.yml`**: Configuración lista para despliegue aislado en contenedores.

---

## Instalación, Ejecución y Pruebas

### 1. Preparar el entorno virtual e instalar dependencias

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

```
### 2. Iniciar el orquestador y ejecutar las pruebas

# Iniciar la API HTTP del orquestador en http://127.0.0.1:8000
```bash
uvicorn core.api_server:app --host 127.0.0.1 --port 8000
```
# Ejecutar la suite de pruebas unitarias
```bash
PYTHONPATH=. pytest -q

```
### 3. Despliegue con Docker (opcional)
```bash
docker compose up -d --build

```
---

## Gobernanza, Seguridad y Licencia

- Huella limpia: Control estricto de dependencias y código fuente auditable sin binarios pesados.

- Soberanía local: Diseñado para ejecución en nodos locales aislados bajo estándares de privacidad corporativa.

- Licencia: Distribuido bajo los términos del archivo LICENSE incluido en la raíz del repositorio.

Arquitecto y mantenedor: Jramonrivasg (Jramone3) · Nodo: ramon-desktop (Aragua, Venezuela)


