# Instalación Rápida de Skills - Refactor Management Tools Analysis

Este documento contiene **todos los comandos de instalación necesarios** para ejecutar el refactor mayor del proyecto Management Tools Analysis.

**Última actualización:** 2026-02-04

---

## Pre-requisitos

```bash
# Verificar Python versión (requerido 3.8+)
python --version

# Activar entorno virtual (recomendado)
source .venv/bin/activate  # o
source dashboard_app/.venv/bin/activate
```

---

## Paso 1: Instalar Skills Core (Ejecutar INMEDIATAMENTE)

### 1.1 Antigravity Awesome Skills (626+ skills)

```bash
# Instalar todas las skills de una vez
npx antigravity-awesome-skills --opencode

# Verificar skills instaladas
# Las skills estarán en .agent/skills/
ls -la .agent/skills/
```

### 1.2 Verificar Skills Personalizadas

```bash
# Las siguientes skills ya existen en el proyecto:
# - documentation-manager/
# - feature-tracker/
# - test-manager/
# - code-analyzer/

# Verificar ubicación
ls -la .claude/skills/
```

---

## Paso 2: Configurar Linting Automático (PRIMERA SEMANA)

### 2.1 Instalar Herramientas de Calidad

```bash
# Instalar flake8 (Python linter)
pip install flake8

# Instalar mypy (Static type checker)
pip install mypy

# Instalar pre-commit (Framework de git hooks)
pip install pre-commit
```

### 2.2 Configurar Pre-commit Hooks

```bash
# Crear configuración de pre-commit
cat > .pre-commit-config.yaml << 'EOF'
repos:
  - repo: local
    hooks:
      # Linting de código con flake8
      - id: flake8
        name: Flake8 (Python Linter)
        entry: python -m flake8 . --max-line-length=120 --ignore=E501,W503
        pass_filenames: \.py$
        language: python

      # Type checking con mypy
      - id: mypy
        name: MyPy (Static Type Checker)
        entry: mypy . --no-error-summary --ignore-missing-imports
        pass_filenames: \.py$
        language: python

      # Verificación antes de completar
      - id: verification-before-completion
        name: Verification Before Completion
        entry: python -m pytest tests/ -v --tb=short || exit 1
        pass_filenames: \.py$
        language: python
EOF

# Instalar hooks en el repo
pre-commit install

# Verificar instalación
pre-commit run --all-files
```

---

## Paso 3: Configurar Testing Moderno (PRIMERA SEMANA)

### 3.1 Instalar Pytest y Dependencias

```bash
# Instalar pytest (Framework de testing moderno)
pip install pytest

# Instalar pytest-cov (Coverage)
pip install pytest-cov

# Instalar pytest-mock (Mocking)
pip install pytest-mock

# Instalar pytest-asyncio (Testing asíncrono)
pip install pytest-asyncio

# Instalar pytest-timeout
pip install pytest-timeout
```

### 3.2 Instalar Playwright para Testing del Dashboard

```bash
# Instalar Playwright (Testing de aplicaciones web)
pip install playwright

# Instalar navegadores de Playwright
playwright install

# Verificar instalación
python -m playwright --version
```

### 3.3 Configurar Pytest

```bash
# Crear configuración de pytest
cat > pytest.ini << 'EOF'
[pytest]
# Directorios de tests
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*

# Configuración de coverage
addopts =
    -v
    --tb=short
    --cov=.
    --cov-report=html
    --cov-report=term-missing

# Mínimo de coverage requerido
cov-fail-under = 80

# Configuración de timeouts
timeout = 60

# Opciones para reports
console_output_style = progress
junit_family = xunit2
EOF

# Verificar configuración
pytest --version
```

---

## Paso 4: Crear Directorio de Tests (Si no existe)

```bash
# Crear directorio para tests de Playwright
mkdir -p tests/test_dashboard

# Crear archivo de prueba inicial
cat > tests/test_dashboard/test_main.py << 'EOF'
import pytest
from dash import Dash

@pytest.fixture
def app():
    """Fixture para la aplicación Dash"""
    from dashboard import app
    return app

def test_dashboard_loads(app):
    """Test que el dashboard carga correctamente"""
    import server
    server = server.Threaded(app)
    with server.Threaded(app).server:
        response = requests.get('http://localhost:8050/')
        assert response.status_code == 200
EOF
```

---

## Paso 5: Configurar Skills Adicionales (Fases 2-6)

Estas skills son Opcionales pero recomendas para mejorar el proyecto:

### 5.1 Skills de Planificación

```bash
# Las siguientes skills están disponibles desde Antigravity Awesome Skills:
# - plan-writing
# - concise-planning
# - planning-with-files
# - feature-tracker (ya existe en el proyecto)
# - executing-plans
# - subagent-driven-development
# - dispatching-parallel-agents

# Usar cuando sea necesario:
# >> plan-writing help me create a plan for [feature]
# >> concise-planning create atomic checklist for [task]
```

### 5.2 Skills de Frontend

```bash
# Skills disponibles:
# - frontend-design
# - ui-ux-pro-max (50 estilos, 21 paletas, shadcn/ui)
# - frontend-dev-guidelines
# - d3-viz
# - theme-factory

# Usar cuando mejore UI:
# >> ui-ux-pro-max help me design a bilingual dashboard with modern components
```

### 5.3 Skills de Deployment

```bash
# Skills disponibles:
# - deployment-procedures
# - changelog-automation
# - docker-expert
# - vercel-deployment

# Usar cuando configure deployment:
# >> deployment-procedures help me set up safe deployment workflows
```

### 5.4 Skills de Integración AI

```bash
# Skills disponibles:
# - llm-app-patterns
# - prompt-engineering
# - rag-implementation
# - ai-product

# Usar cuando integre AI:
# >> llm-app-patterns help me design LLM integration for analysis features
# >> prompt-engineering help me optimize prompts for Gemini API
```

---

## Paso 6: Verificar Instalación Completa

```bash
# Ejecutar checklist de verificación

# 1. Verificar Antigravity Awesome Skills instalado
ls -la .agent/skills/ | head -20

# 2. Verificar pre-commit configurado
pre-commit run --all-files

# 3. Verificar pytest instalado y configurado
pytest --version
pytest --collect-only

# 4. Verificar Playwright instalado
playwright --version

# 5. Verificar coverage funciona
pytest tests/ --cov=. --cov-report=term-missing
```

---

## Resumen de Comandos Principales

```bash
# Instalar todas las skills de Antigravity
npx antigravity-awesome-skills --opencode

# Configurar linting y pre-commit
pip install flake8 mypy pre-commit
cat > .pre-commit-config.yaml [ver arriba]
pre-commit install

# Configurar testing moderno
pip install pytest pytest-cov pytest-mock pytest-asyncio pytest-timeout
pip install playwright
playwright install
cat > pytest.ini [ver arriba]

# Ejecutar linting completo
pre-commit run --all-files

# Ejecutar tests con coverage
pytest tests/ -v --cov=. --cov-report=html

# Ejecutar pruebas de dashboard con Playwright
pytest tests/test_dashboard/ -v

# Usar skills de planificación
>> plan-writing help me [descripción del plan]
>> concise-planning create atomic checklist for [tarea]
```

---

## Troubleshooting

### Si Antigravity Awesome Skills no instala

```bash
# Opción A: Clonar manualmente
git clone https://github.com/sickn33/antigravity-awesome-skills.git .agent/skills

# Opción B: Usar npm directo
npm install -g @sickn33/antigravity-awesome-skills

# Opción C: Verificar node versión
node --version  # requiere 20.6+
```

### Si Pre-commit no funciona

```bash
# Desinstalar y reinstalar
pip uninstall pre-commit
pip install pre-commit

# Limpiar cache
pre-commit clean

# Reinstalar
pre-commit install
```

### Si Playwright tiene problemas

```bash
# Verificar navegadores instalados
playwright install --with-deps

# Instalar dependencias de sistema
# Ubuntu/Debian:
sudo apt-get install -y libnss3
# macOS:
brew install nss
```

### Si Pytest falla

```bash
# Verificar tests existentes
pytest --collect-only

# Ejecutar tests individualmente
pytest tests/test_dashboard/test_main.py -v

# Ver errores de imports
python -c "import sys; sys.path.insert(0, '.'); import dashboard"
```

---

## Checklist de Instalación Completa

Antes de iniciar el refactor, verificar:

- [ ] Antigravity Awesome Skills instalado en `.agent/skills/`
- [ ] Skills personalizadas del proyecto verificadas:
  - [ ] documentation-manager/
  - [ ] feature-tracker/
  - [ ] test-manager/
  - [ ] code-analyzer/
- [ ] Pre-commit configurado e instalado
- [ ] Flake8 instalado y configurado
- [ ] MyPy instalado y configurado
- [ ] Pytest instalado y configurado (pytest.ini creado)
- [ ] Pytest-cov instalado
- [ ] Pytest-mock instalado
- [ ] Playwright instalado y navegadores descargados
- [ ] Directorio `tests/test_dashboard/` creado
- [ ] Archivo de prueba inicial creado para dashboard
- [ ] `verification-before-completion` hook configurado
- [ ] Ejecutar `pytest --collect-only` exitoso
- [ ] Ejecutar `pre-commit run --all-files` sin errores

---

## Próximos Pasos Después de Instalación

1. **Ejecutar Auditoría de Arquitectura** (Semana 1, Día 1)
   ```bash
   >> software-architecture help me audit current architecture and identify refactoring opportunities
   >> architecture create a C4 diagram showing current system architecture
   ```

2. **Aplicar Patrones Backend** a Primer Módulo
   ```bash
   >> backend-dev-guidelines help me understand layered architecture patterns
   >> clean-code help me refactor the data retrieval module following layered patterns
   ```

3. **Refactorizar con Linting Activo**
   ```bash
   # Cada cambio pasará por pre-commit
   git add .
   git commit -m "refactor: aplicar linting y type checking"
   ```

4. **Planificar Refactor Completo**
   ```bash
   >> plan-writing help me create a comprehensive refactoring plan with:
      - Module breakdown
      - Dependency analysis
      - Testing strategy
      - Documentation updates
   ```

---

## Recursos de Referencia

- [Antigravity Awesome Skills - GitHub](https://github.com/sickn33/antigravity-awesome-skills)
- [Antigravity Skills Marketplace](https://antigravity.codes/agent-skills)
- [VoltAgent Awesome Claude Skills](https://github.com/VoltAgent/awesome-claude-skills)
- [Pytest Documentation](https://docs.pytest.org/)
- [Flake8 Documentation](https://flake8.pycqa.org/)
- [MyPy Documentation](https://mypy.readthedocs.io/)
- [Playwright Documentation](https://playwright.dev/python/)
- [Pre-commit Documentation](https://pre-commit.com/)

---

## Notas Importantes

1. **Entorno Virtual:** Asegurarse de activar el entorno virtual antes de ejecutar comandos pip
2. **Compatibilidad:** Este documento está diseñado para Python 3.8+ y Node.js 20.6+
3. **Skills Universales:** Los skills de Antigravity funcionan con Claude Code, Cursor, OpenCode, Windsurf, y más
4. **Prioridades:** Las skills están priorizadas según la primera gran tarea del proyecto: REFACTOR MAYOR
5. **Ejecución:** Seguir el orden de pasos para evitar problemas de dependencias

---

**Fecha de actualización:** 2026-02-04
**Versión:** 1.0
**Estado:** ✅ LISTO PARA EJECUCIÓN
