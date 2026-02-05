# Skills Prioritarias - Proyecto Management Tools Analysis

Este documento lista las **skills críticas** que se necesitan durante TODO el proyecto, priorizadas según la **primera gran tarea: REFACTOR MAYOR** de toda la estructura y scripts del proyecto.

## Contexto del Proyecto

**Proyecto:** Management Tools Analysis
**Tipo:** Dashboard analítico bilingüe con Dash, Python, SQLite, análisis estadísticos
**Prioridad 1:** Refactor completo de estructura de proyecto y scripts
**Objetivo:** Modernizar arquitectura, mejorar calidad de código, establecer patrones sostenibles

---

## Fase 1: Refactor Mayor (PRIORIDAD CRÍTICA - Semanas 1-4)

**Objetivo:** Reestructurar todo el proyecto con arquitectura moderna, patrones sostenibles y documentación actualizada.

 ### 1.1 Arquitectura y Diseño (URGENTE)

| Skill | Propósito | Prioridad | Instalación | Uso |
|--------|-----------|-------------|-------------|-------------|-------------|
| **software-architecture** | Marco para decisiones de arquitectura y trade-offs | 🔴 CRÍTICA | Instalar en Step 1 | Diaria |
| **backend-dev-guidelines** | Patrones layered (routes → controllers → services → repositories) adaptado a Python | 🔴 CRÍTICA | Instalar en Step 1 | Diaria |
| **python-patterns** | Patrones Python: async, type hints, error handling, testing | 🔴 CRÍTICA | Instalar en Step 1 | Diaria |
| **database-design** | Diseño de schemas, indexación, ORM selection (Postgres vs SQLite) | 🔴 CRÍTICA | Instalar en Step 1 | Diaria |
| **architecture-decision-records** | Documentar decisiones técnicas significativas (ADRs) | 🔴 CRÍTICA | Instalar en Step 1 | Semanal |
| **concise-planning** | Checklists claros y atómicos para refactor | 🟠 ALTA | Instalar en Step 1 | Por cada módulo |

 ### 1.2 Calidad de Código (URGENTE)

| Skill | Propósito | Prioridad | Instalación | Uso |
|--------|-----------|-------------|-------------|-------------|
| **clean-code** | Estándares de código conciso, fewer lines is better | 🔴 CRÍTICA | Instalar en Step 1 | Diaria |
| **lint-and-validate** | Control automático de calidad, flake8, mypy, análisis estático | 🔴 CRÍTICA | Configurar en Paso 3 (ver abajo) | Cada cambio |
| **code-analyzer** | Analiza código SOLIDUM para verificar calidad y adherencia estándares | 🔴 CRÍTICA | Ya existe (personalizado) | Semanal |
| **receiving-code-review** | Manejo crítico de feedback antes de implementar sugerencias | 🔴 CRÍTICA | Instalar en Step 1 | Durante reviews |

 ### 1.3 Documentación (DURANTE Refactor)

| Skill | Propósito | Prioridad | Instalación | Uso |
|--------|-----------|-------------|-------------|-------------|
| **documentation-manager** | Sincroniza README.md con main.py, verifica capa de transparencia en código | 🔴 CRÍTICA | Ya existe (personalizado) | Durante cada módulo |
| **architecture** | Documentar diagramas de arquitectura, C4 diagrams | 🟠 ALTA | Instalar en Step 1 | Semanal |
| **documentation-templates** | Plantillas para README, API docs, docstrings | 🟡 MEDIA | Instalar en Step 1 | Como referencia |

---

## Fase 2: Testing Post-Refactor (Semana 5-7)

**Objetivo:** Migrar de unittest a pytest, establecer TDD, testing automatizado del dashboard.

 ### 2.1 Migración a Testing Moderno

| Skill | Propósito | Prioridad | Instalación | Uso |
|--------|-----------|-------------|-------------|-------------|
| **python-testing-patterns** | Migrar unittest → pytest, fixtures, mocking, TDD | 🔴 CRÍTICA | Instalar en Paso 3 (ver abajo) | Diaria |
| **test-driven-development** | Workflow RED-GREEN-REFACTOR antes de implementar | 🔴 CRÍTICA | Instalar en Paso 1 | Por feature |
| **tdd-workflow** | Patrones TDD para features y bugfixes | 🟠 ALTA | Instalar en Paso 1 | Diaria |
| **systematic-debugging** | Metodología para encontrar bugs de forma sistemática | 🔴 CRÍTICA | Instalar en Paso 1 | Cuando hay bugs |

### 2.2 Testing del Dashboard

| Skill | Propósito | Prioridad | Instalación | Uso |
|--------|-----------|-------------|-------------|-------------|
| **webapp-testing** | Testing del dashboard con Playwright (Dash app) | 🔴 CRÍTICA | Instalar en Paso 3 | Por cada cambio UI |
| **testing-patterns** | Jest con factory functions, mocking strategies (si applicable) | 🟡 MEDIA | Opcional | Para componentes JS |
| **test-manager** | Ejecutar pruebas LLM, unitarias, integración (skill personalizado) | 🔴 CRÍTICA | Ya existe (personalizado) | Diaria (automatizado) |
| **verification-before-completion** | Ejecutar comandos de verificación ANTES de afirmar completo | 🔴 CRÍTICA | Configurar en Paso 3 | Antes de cada commit |

---

## Fase 3: Frontend Mejoras (Semana 8-10)

**Objetivo:** Mejorar UX/UI bilingüe, visualizaciones avanzadas, componentes modernos.

### 3.1 Diseño UI/UX

| Skill | Propósito | Prioridad | Frecuencia de Uso |
|--------|-----------|-------------|-------------------|
| **frontend-design** | Interfaces frontend con alta calidad de diseño | 🟠 ALTA | Por cada nuevo componente |
| **ui-ux-pro-max** | Componentes UI modernos con 50 estilos, 21 paletas, shadcn/ui | 🟠 ALTA | Para refactor UI |
| **frontend-dev-guidelines** | React patterns, Suspense, lazy loading, performance | 🟠 ALTA | Como guía |

### 3.2 Visualizaciones

| Skill | Propósito | Prioridad | Frecuencia de Uso |
|--------|-----------|-------------|-------------------|
| **d3-viz** | Visualizaciones personalizadas con d3.js para gráficos complejos | 🟡 MEDIA | Para análisis avanzado |
| **theme-factory** | Estilizar artefactos con temas profesionales | 🟢 BAJA | Para presentaciones |

---

## Fase 4: Planificación y Ejecución (Continuo)

**Objetivo:** Planificar y ejecutar features nuevas, track features en ToDo.md.

 ### 4.1 Planificación

| Skill | Propósito | Prioridad | Instalación | Uso |
|--------|-----------|-------------|-------------|-------------|
| **plan-writing** | Planificación estructurada con breakdowns y criterios de verificación | 🔴 CRÍTICA | Instalar en Paso 1 | Por cada feature |
| **writing-plans** | Implementar planes escritos antes de touching code | 🔴 CRÍTICA | Instalar en Paso 1 | Para specs y requisitos |
| **planning-with-files** | Sistema tipo Manus: task_plan.md, findings.md, progress.md | 🟡 MEDIA | Instalar en Paso 1 | Para tareas complejas |
| **feature-tracker** | Gestión del ciclo de vida de features en ToDo.md (skill personalizado) | 🔴 CRÍTICA | Ya existe (personalizado) | Diaria |
| **concise-planning** | Checklists claros y atómicos | 🟡 MEDIA | Instalar en Paso 1 | Por cada feature |

### 4.2 Ejecución de Planes

| Skill | Propósito | Prioridad | Instalación | Uso |
|--------|-----------|-------------|-------------|-------------|
| **executing-plans** | Ejecutar planes escritos con checkpoints de review | 🔴 CRÍTICA | Instalar en Paso 1 | Por cada feature |
| **subagent-driven-development** | Ejecutar planes con tareas independientes | 🟠 ALTA | Instalar en Paso 1 | Para features complejas |
| **dispatching-parallel-agents** | Coordinar 2+ tareas independientes sin dependencias | 🟡 MEDIA | Instalar en Paso 1 | Cuando aplique |
| **parallel-agents** | Orquestación multi-agent para perspectivas diferentes | 🟢 BAJA | Opcional | Para reviews |

---

 ## Fase 5: CI/CD y Deployment (Semana 11-13)

**Objetivo:** Automatizar despliegues, changelogs, rollback en fallos.

| Skill | Propósito | Prioridad | Instalación | Uso |
|--------|-----------|-------------|-------------------|-------------|
| **deployment-procedures** | Principios de deployment: safe workflows, rollback, verification | 🟠 ALTA | Opcional | Por cada deploy |
| **changelog-automation** | Automatizar changelogs desde commits y releases | 🟡 MEDIA | Instalar en Step 1 | Por cada release |
| **docker-expert** | Dockerfile optimization, multi-stage builds, container security | 🟢 BAJA | Opcional | Si aplica Docker |
| **verification-before-completion** | Ejecutar comandos de verificación antes de deploy | 🔴 CRÍTICA | Configurar en Paso 3 | Antes de cada deploy |

---

 ## Fase 6: Integración AI y Features Avanzadas (Semana 14+)

**Objetivo:** Mejorar integración con modelos AI, RAG, prompts optimizados.

| Skill | Propósito | Prioridad | Instalación | Uso |
|--------|-----------|-------------|-------------|-------------|-------------|
| **llm-app-patterns** | Patrones de producción para aplicaciones LLM (RAG, agentes, observabilidad) | 🟡 MEDIA | Instalar en Paso 1 | Para integración AI |
| **prompt-engineering** | Patrones de prompt engineering para maximizar performance LLM | 🟠 ALTA | Instalar en Paso 1 | Para mejor calidad |
| **rag-implementation** | Construir sistemas RAG con vector databases | 🟢 BAJA | Opcional | Si aplica búsqueda semántica |
| **ai-product** | Patrones para productos AI: RAG, prompt engineering, AI UX | 🟡 MEDIA | Opcional | Para features AI |

---

## Skills Personalizadas del Proyecto (CRÍTICAS)

| Skill | Descripción | Ubicación | Prioridad | Frecuencia de Uso |
|-------|-------------|-----------|-------------|-------------------|
| **documentation-manager** | Sincroniza README.md con main.py, verifica capa de transparencia en código | `.claude/skills/documentation-manager/` | 🔴 CRÍTICA | Diaria |
| **feature-tracker** | Gestiona el ciclo de vida de features en ToDo.md | `.claude/skills/feature-tracker/` | 🔴 CRÍTICA | Diaria |
| **test-manager** | Gestiona y ejecuta pruebas del sistema SOLIDUM | `.claude/skills/test-manager/` | 🔴 CRÍTICA | Diaria |
| **code-analyzer** | Analiza código SOLIDUM para verificar calidad | `.claude/skills/code-analyzer/` | 🔴 CRÍTICA | Semanal |

---

## Orden de Instalación Recomendado

### Paso 1: Skills Arquitecturales (ANTES de Empezar Refactor)

```bash
# Instalar Antigravity Awesome Skills
npx antigravity-awesome-skills --opencode

# Skills críticas para refactor
# Ya se activarán automáticamente desde .agent/skills/
```

 ### Paso 2: Skills de Calidad (PRIMERA SEMANA)

```bash
# Configurar linting automático
# Instalar herramientas de linting
pip install flake8 mypy

# Configurar pre-commit hooks para flake8, mypy
cat > .pre-commit-config.yaml << 'EOF'
repos:
  - repo: local
    hooks:
      - id: lint-and-validate
        name: Lint and Validate
        entry: python -m flake8 . --max-line-length=120 --ignore=E501,W503 && mypy . --no-error-summary
        pass_filenames: \.py$
        language: python
EOF

# Instalar pre-commit framework
pip install pre-commit
pre-commit install

# Integrar verification-before-completion
# Configurar para ejecutar antes de cada commit
# Esta skill ya está instalada desde Antigravity Awesome Skills
# Se activará automáticamente con: >> verification-before-completion help me set up pre-commit verification
```

 ### Paso 3: Skills de Testing (DURANTE Refactor)

```bash
# Instalar pytest y dependencias para testing moderno
pip install pytest pytest-cov pytest-mock pytest-asyncio pytest-timeout

# Instalar Playwright para testing del dashboard
pip install playwright
playwright install

# Configurar pytest.ini (ver sección "Configuración Inicial" abajo)
# Configurar webapp-testing para Dash
# La skill webapp-testing detectará automáticamente el directorio tests/
# Crear tests/test_dashboard.py con casos de prueba para callbacks y componentes
```

---

## Matriz de Skills por Fase y Prioridad

 ### Fase 1: Refactor (Semana 1-4) - PRIORIDAD MÁXIMA

| Skill | Prioridad | Instalar | Frecuencia de Uso | Acción Inmediata |
|-------|---------|---------|-------------------|-------------------|
| software-architecture | 🔴 CRÍTICA | Paso 1 | Diaria | Documentar arquitectura actual |
| backend-dev-guidelines | 🔴 CRÍTICA | Paso 1 | Diaria | Aplicar patrones a módulos |
| python-patterns | 🔴 CRÍTICA | Paso 1 | Diaria | Refactorizar con type hints |
| clean-code | 🔴 CRÍTICA | Paso 1 | Diaria | Eliminar código redundante |
| lint-and-validate | 🔴 CRÍTICA | Paso 3 (configurar) | Cada cambio | Configurar pre-commit |
| database-design | 🔴 CRÍTICA | Paso 1 | Diaria | Revisar schema SQLite |
| documentation-manager | 🔴 CRÍTICA | Ya existe | Diaria | Sincronizar README |
| code-analyzer | 🔴 CRÍTICA | Ya existe | Semanal | Auditar calidad |
| architecture-decision-records | 🔴 CRÍTICA | Paso 1 | Semanal | Documentar decisiones |

### Fase 2: Testing (Semana 5-7)

| Skill | Prioridad | Instalar | Frecuencia de Uso | Acción Inmediata |
|-------|---------|---------|-------------------|-------------------|
| python-testing-patterns | 🔴 CRÍTICA | Paso 3 (instalar pytest) | Diaria | Migrar tests a pytest |
| test-driven-development | 🔴 CRÍTICA | Paso 1 | Por feature | RED-GREEN-REFACTOR |
| systematic-debugging | 🔴 CRÍTICA | Paso 1 | Cuando bugs | Debug sistemático |
| webapp-testing | 🔴 CRÍTICA | Paso 3 (instalar Playwright) | Por cambio UI | Configurar Playwright |
| test-manager | 🔴 CRÍTICA | Ya existe | Diaria | Ejecutar pruebas |
| verification-before-completion | 🔴 CRÍTICA | Paso 3 (configurar) | Antes commit | Validar cambios |

### Fase 3-6: Otras Mejoras (Semana 8+)

| Skill | Prioridad | Instalar | Frecuencia de Uso | Acción Inmediata |
|-------|---------|---------|-------------------|-------------------|
| plan-writing | 🔴 CRÍTICA | Paso 1 | Por feature | Planificar estructurado |
| frontend-design | 🟠 ALTA | Paso 1 | Por componente | Mejorar UI |
| ui-ux-pro-max | 🟠 ALTA | Paso 1 | Para refactor UI | Componentes modernos |
| d3-viz | 🟡 MEDIA | Opcional | Para análisis avanzado | Visualizaciones |
| deployment-procedures | 🟠 ALTA | Opcional | Por deploy | Safe deployments |
| llm-app-patterns | 🟡 MEDIA | Paso 1 | Si aplica AI | Patrones LLM |

---

## Resumen de Skills por Prioridad

 ### 🔴 CRÍTICA (Instalar de Inmediato - Fase 1)

| Skill | Instalación | Frecuencia de Uso | Acción Inmediata |
|-------|---------|-------------------|-------------------|
| **software-architecture** | Paso 1 | Diaria | Documentar arquitectura actual |
| **backend-dev-guidelines** | Paso 1 | Diaria | Aplicar patrones a módulos |
| **python-patterns** | Paso 1 | Diaria | Refactorizar con type hints |
| **clean-code** | Paso 1 | Diaria | Eliminar código redundante |
| **lint-and-validate** | Paso 3 (configurar) | Cada cambio | Configurar pre-commit |
| **database-design** | Paso 1 | Diaria | Revisar schema SQLite |
| **documentation-manager** | Ya existe | Diaria | Sincronizar README |
| **code-analyzer** | Ya existe | Semanal | Auditar calidad |
| **architecture-decision-records** | Paso 1 | Semanal | Documentar decisiones |
| **python-testing-patterns** | Paso 3 (instalar pytest) | Diaria | Migrar tests |
| **test-driven-development** | Paso 1 | Por feature | RED-GREEN-REFACTOR |
| **systematic-debugging** | Paso 1 | Cuando bugs | Debug sistemático |
| **webapp-testing** | Paso 3 (instalar Playwright) | Por cambio UI | Configurar Playwright |
| **test-manager** | Ya existe | Diaria | Ejecutar pruebas |
| **verification-before-completion** | Paso 3 (configurar) | Antes commit | Validar cambios |
| **plan-writing** | Paso 1 | Por feature | Planificar estructurado |
| **feature-tracker** | Ya existe | Diaria | Track features |

### 🟠 ALTA (Instalar Fase 2-3)

| Skill | Instalación | Frecuencia de Uso | Acción Inmediata |
|-------|---------|-------------------|-------------------|
| **frontend-design** | Paso 1 | Por componente | Mejorar UI |
| **ui-ux-pro-max** | Paso 1 | Para refactor UI | Componentes modernos |
| **concise-planning** | Paso 1 | Por cada feature | Checklists atómicos |
| **executing-plans** | Paso 1 | Por cada feature | Ejecutar con checkpoints |
| **subagent-driven-development** | Paso 1 | Para features complejas | Desarrollo con sub-agentes |
| **deployment-procedures** | Opcional | Por deploy | Safe deployments |
| **prompt-engineering** | Paso 1 | Para mejor calidad | Mejorar prompts |
| **llm-app-patterns** | Paso 1 | Si aplica AI | Patrones LLM |

### 🟡 MEDIA (Instalar Cuando Aplique)

| Skill | Instalación | Frecuencia de Uso | Acción Inmediata |
|-------|---------|-------------------|-------------------|
| **architecture** | Paso 1 | Semanal | Diagramas de arquitectura |
| **documentation-templates** | Paso 1 | Como referencia | Plantillas de documentación |
| **d3-viz** | Opcional | Para análisis avanzado | Visualizaciones |
| **testing-patterns** | Opcional | Para componentes JS | Jest con factories |
| **planning-with-files** | Paso 1 | Para tareas complejas | Sistema tipo Manus |
| **dispatching-parallel-agents** | Paso 1 | Cuando aplique | Coordinar tareas paralelas |
| **parallel-agents** | Opcional | Para reviews | Multi-agent orquestación |
| **changelog-automation** | Paso 1 | Por cada release | Changelogs automáticos |
| **rag-implementation** | Opcional | Si aplica búsqueda semántica | Búsqueda semántica |

### 🟢 BAJA (Instalar Opcionalmente)

| Skill | Instalación | Frecuencia de Uso | Acción Inmediata |
|-------|---------|-------------------|-------------------|
| **theme-factory** | Opcional | Para presentaciones | Temas profesionales |
| **threejs-materials** | Opcional | Si aplica 3D | Materiales 3D |
| **ai-product** | Opcional | Para features AI | Patrones de productos AI |
| **docker-expert** | Opcional | Si aplica Docker | Docker optimization |

---

## Configuración Inicial Recomendada

### Paso 1: Instalar Skills Core

```bash
# Instalar Antigravity Awesome Skills (626+ skills)
npx antigravity-awesome-skills --opencode

# Ver skills instaladas
# Claude/Opencode detectará automáticamente .agent/skills/
```

### Paso 2: Crear Estructura del Proyecto

```bash
# Crear directorio para skills personalizadas
mkdir -p .claude/skills/

# Skills personalizadas ya existen:
# - documentation-manager/
# - feature-tracker/
# - test-manager/
# - code-analyzer/
```

### Paso 3: Configurar Linting Automático

```bash
# Crear .pre-commit-config.yaml
cat > .pre-commit-config.yaml << 'EOF'
repos:
  - repo: local
    hooks:
      - id: lint-and-validate
        name: Lint and Validate
        entry: python -m flake8 . --max-line-length=120 --ignore=E501,W503
        files: \.py$
EOF

# Instalar pre-commit
pip install pre-commit
pre-commit install
```

### Paso 4: Configurar Testing

```bash
# Instalar pytest y dependencias
pip install pytest pytest-cov pytest-mock pytest-asyncio

# Crear pytest.ini (configuración)
cat > pytest.ini << 'EOF'
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short --cov=. --cov-report=html
EOF
```

---

## Checklist de Preparación para Refactor

Antes de iniciar el refactor mayor, verificar que todas las skills críticas estén listas:

### ✅ Arquitectura y Patrones

- [ ] **software-architecture** instalado y activo
- [ ] **backend-dev-guidelines** revisado y entendido
- [ ] **python-patterns** revisado (async, type hints, error handling)
- [ ] **database-design** revisado para schema actual
- [ ] **architecture-decision-records** listo para documentar decisiones

### ✅ Calidad de Código

- [ ] **lint-and-validate** configurado (flake8, mypy)
- [ ] **clean-code** principios entendidos
- [ ] Pre-commit hooks configurados
- [ ] **code-analyzer** personalizado configurado

### ✅ Testing

- [ ] **python-testing-patterns** instalado (pytest)
- [ ] **test-driven-development** workflow entendido
- [ ] **systematic-debugging** disponible
- [ ] **webapp-testing** configurado (Playwright)
- [ ] **test-manager** personalizado listo

### ✅ Documentación

- [ ] **documentation-manager** verificando sincronización README ↔ main.py
- [ ] **architecture** disponible para diagramas
- [ ] **documentation-templates** revisado

### ✅ Planificación

- [ ] **plan-writing** listo para planificar features
- [ ] **concise-planning** disponible para checklists
- [ ] **feature-tracker** verificando sincronización con ToDo.md
- [ ] **executing-plans** listo para ejecutar planes
- [ ] **verification-before-completion** configurado para pre-commit

---

## Primeras Acciones con Skills (Semana 1, Día 1)

### 1. Auditoría de Arquitectura

```bash
# Usar software-architecture skill
>> software-architecture help me audit the current architecture and identify major refactoring opportunities

# Documentar hallazgos
>> architecture create a C4 diagram showing current system architecture
```

### 2. Definir Patrones Backend

```bash
# Usar backend-dev-guidelines
>> backend-dev-guidelines help me understand layered architecture patterns for Python

# Aplicar a primer módulo
>> clean-code help me refactor the data retrieval module following layered architecture
```

### 3. Configurar Linting

```bash
# Usar lint-and-validate
>> lint-and-validate help me set up automated quality control for Python with flake8 and mypy

# Aplicar a todo el código
>> lint-and-validate help me fix all flake8 and mypy issues in the codebase
```

### 4. Planificar Refactor

```bash
# Usar plan-writing
>> plan-writing help me create a structured plan for the major refactoring with:
   1. Module breakdown
   2. Dependencies between modules
   3. Migration strategy
   4. Testing strategy
   5. Documentation updates

# Usar concise-planning
>> concise-planning create atomic checklist for refactoring tasks
```

---

## Métricas de Progreso durante Refactor

### Métricas de Calidad

| Métrica | Herramienta | Objetivo Semanal | Medir |
|----------|------------|-----------------|-------|
| Code coverage | pytest + coverage | 80%+ | pytest --cov=. --cov-report=term |
| Lint issues | flake8, mypy | <10 issues | flake8 .; mypy . |
| Test failures | pytest | 0 | pytest |
| Documentation sync | documentation-manager | 100% | Verificar manualmente |

### Métricas de Performance

| Métrica | Herramienta | Objetivo | Medir |
|----------|------------|---------|-------|
| Query time | python-performance-optimization | <100ms | cProfile |
| Memory usage | python-performance-optimization | <100MB | memory_profiler |
| Visualization render time | performance-profiling | <1s | timeit |

---

## Skills No Priorizadas (Para Futuro)

Estas skills pueden ser útiles pero NO son críticas para el refactor mayor actual:

- **threejs-materials** - Visualizaciones 3D (probablemente no aplicable)
- **canvas-design** - Crear arte visual PNG/PDF (útil para docs, no para refactor)
- **algorithmic-art** - Generar arte con p5.js (no aplica al refactor)
- **pptx** - Presentaciones PowerPoint (útil para demos, no para refactor)
- **slack-gif-creator** - GIFs animados (útil para marketing)
- **theme-factory** - Temas profesionales (futuro cuando mejore UI)
- **email-systems** - Email infrastructure (no aplica actualmente)
- **email-sequence** - Campañas de email (no aplica actualmente)
- **copywriting** - Marketing copy (no aplica actualmente)
- **pricing-strategy** - Pricing strategy (no aplica actualmente)
- **browser-automation** - Scraping avanzado (futuro si aplica)
- **agent-browser** - Browser automation (futuro si aplica)
- **signup-flow-cro** - Optimización de signup (no aplica actualmente)
- **onboarding-cro** - Onboarding post-signup (no aplica actualmente)
- **social-content** - Social media content (no aplica actualmente)

---

## Notas de Implementación

### Sobre Skills Personalizadas

Las 4 skills personalizadas del proyecto SON CRÍTICAS y deben mantenerse actualizadas:

1. **documentation-manager** - Sincroniza README.md con main.py automáticamente
2. **feature-tracker** - Gestiona features en ToDo.md
3. **test-manager** - Ejecuta pruebas del sistema
4. **code-analyzer** - Analiza calidad de código

**IMPORTANTE:** Antes de cada cambio mayor, usar `verification-before-completion` y `lint-and-validate`.

### Sobre Migración de unittest → pytest

La migración de `unittest` a `pytest` es prioridad ALTA:

```bash
# Pasos de migración:
1. Renombrar test files: test_*.py (convention pytest)
2. Reemplazar unittest.TestCase → pytest fixtures
3. Usar assertions directas (assert x == y) en lugar de self.assert*
4. Configurar pytest.ini
5. Migrar mock unittest.mock → pytest-mock
```

### Sobre Arquitectura Layered

Aplicar patrón:

```
dashboard_app/
├── routes/           # Dash routes, callbacks
├── controllers/       # Lógica de negocio, orquestación
├── services/          # Lógica de dominio, validación
├── repositories/      # Acceso a datos (SQLite, APIs externas)
├── models/            # Modelos de datos, DTOs
└── utils/            # Utilidades compartidas
```

---

## Última Actualización

**Fecha:** 2026-02-04
**Skills críticas identificadas:** 17
**Skills personalizadas del proyecto:** 4
**Fase actual:** Preparación para Refactor Mayor
**Próximo paso:** Auditoría de arquitectura con `software-architecture`

---

 ## Log de Cambios

### 2026-02-04 (Última actualización)
- **MEJORA:** Añadidas instrucciones detalladas de instalación para TODAS las skills
- **CAMBIOS:**
  - Añadida columna "Instalación" en todas las tablas de skills
  - Instrucciones específicas para cada fase:
    - Fase 1 (Arquitectura): Paso 1 = Instalar Antigravity Awesome Skills
    - Fase 2 (Calidad): Paso 3 = Configurar pre-commit hooks con lint-and-validate + verification-before-completion
    - Fase 2 (Testing): Paso 3 = Instalar pytest + Playwright + Configurar pytest.ini
    - Fases 3-6 (Meoras): Paso 1 = Instalar skills desde Antigravity Awesome Skills
  - Detalles de comandos para cada paso de instalación
  - Scripts de configuración para .pre-commit-config.yaml y pytest.ini
- **ESTRUCTURA MEJORADA:**
  - Todas las 38 skills ahora incluyen instrucciones de instalación claras
  - Matrices organizadas por fase con pasos específicos
  - Resumen de skills por prioridad con acciones inmediatas
- **CONTENIDO COMPLETO:**
  - Fase 1: Refactor Mayor (17 skills críticas) + instrucciones
  - Fase 2: Testing Post-Refactor (8 skills) + instrucciones
  - Fase 3-6: Mejoras continuas (13 skills) + instrucciones
  - Skills personalizadas del proyecto (4 críticas)
  - Guía paso a paso completa para configuración inicial
- **USO RECOMENDADO:** Seguir este documento como GUÍA de implementación durante refactor

### 2026-02-04 (Creación inicial)
- **CREACIÓN:** Nuevo documento enfocado en skills críticas para refactor mayor
- **ENFOQUE:** Priorización según primera gran tarea del proyecto
- **ESTRUCTURA:**
  - 6 fases temporales (refactor → testing → deployment)
  - Matriz de 38 skills con prioridades
  - Checklist de preparación
  - Acciones inmediatas para Semana 1, Día 1
- **CONTENIDO:**
  - Fase 1: Refactor Mayor (17 skills críticas)
  - Fase 2: Testing Post-Refactor
  - Fase 3-6: Mejoras continuas
  - Skills personalizadas del proyecto (4 críticas)
  - Orden de instalación recomendado
  - Configuración inicial
  - Primeras acciones específicas
  - Métricas de progreso
  - Skills NO priorizadas (para evitar distracción)
- **DIFERENCIA vs SKILLS_FOR_PROJECT.md:**
  - Este documento está ENFOCADO en skills críticas para la primera tarea
  - SKILLS_FOR_PROJECT.md es un inventario completo de alternativas a SkillBoss
  - Usar este documento para GUÍA de implementación durante refactor
