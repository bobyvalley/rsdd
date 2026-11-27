# PROPOSAL — [005-studio-ingles-y-multirepo] Studio local opcional, traducción al inglés y guía multi-repo

Autor: Roberto Lavalle + agente R-SDD | Fecha: 2026-11-27 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

Con `Core`, `Delivery` y `Toolkit` (`v0.4.0`) operativos, quedan tres
capacidades clave de la Fase 4 de `spec/ROADMAP.md` para facilitar la adopción
por perfiles no técnicos, equipos internacionales y organizaciones con varios
repositorios:

1. Una UI local opcional (`packs/studio/`) *local-first* sobre `/spec` que
   permita explorar specs, lanzar el asistente conversacional de cambio (A–E y
   `Given/When/Then`) y comprobar el cierre sin tocar consola ni base de datos.
2. Traducción al inglés (`P02` en `STATE.md`) para abrir R-SDD a la comunidad
   internacional manteniendo el español como idioma canónico (`ADR-0002`).
3. Guía y ejemplo práctico multi-repositorio en `contracts/` para coordinar
   contratos públicos entre servicios.

## 2. Qué cambia

- `ADR-0008`: Studio local sin dependencias y traducción al inglés consolidada.
- Actualización normativa en `artefactos/spec.md` (`ART-R06`: solo lectura de
  `archive/` también en herramientas/UI) y `verificacion/spec.md` (`VER-R10`:
  CI aislado para packs opcionales).
- `packs/studio/`: servidor local Python estándar (`server.py`), frontend
  vanilla (`static/index.html`, `styles.css`, `app.js`), tests (`test_studio.py`)
  y workflow aislado (`.github/workflows/studio.yml`).
- `contracts/multi-repo-guide.md` y `contracts/examples/account-lockout.v1.md`.
- `README.en.md` y `docs/en/` (4 guías consolidadas + índice), cerrando `P02`.
- Publicación de `v0.5.0`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 2 | Añade `packs/studio/`, `docs/en/`, `README.en.md`, `contracts/` y CI aislado |
| B. Reversibilidad | 1 | Reversible retirando el pack opcional y los documentos añadidos |
| C. Incertidumbre | 0 | API, seguridad, estructura de docs y tests definidos en el plan |
| D. Personas | 2 | Usuarios técnicos, perfiles de producto/negocio y comunidad internacional |
| E. Exposición | 1 | Repositorio público; Studio solo enlaza `127.0.0.1` y valida rutas |
| **Total y nivel** | **6 → Nivel 2** | Override aplicado (B=2 o E=2): No |

## 4. Impacto y riesgo

- Dominios afectados: `artefactos`, `verificacion`.
- Contratos públicos afectados: ejemplo ilustrativo en `contracts/examples/`.
- Riesgo global: Medio.
- Reversibilidad: Parcial (reversible sin romper `Core` ni `Toolkit`).

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [STU-R01] Servidor local seguro y solo lectura en `archive/`.
  - Given `packs/studio/server.py` ejecutándose sobre `/spec`
  - When se solicita `GET ../README.md` o `PUT` sobre `archive/...`
  - Then devuelve HTTP `403` sin leer fuera de `/spec` ni modificar `archive/`
- [STU-R02] Creación de cambios y `close-check` desde la API de Studio.
  - Given una petición `POST /api/changes` con clasificación A–E y escenarios
  - When se crea el cambio y luego se consulta `POST /api/close-check`
  - Then el cambio se persiste en `spec/changes/` como Markdown puro y `close-check`
    delega en `rsdd.py`
- [P02-ING] Traducción al inglés y guía multi-repo con enlaces válidos.
  - Given `README.en.md`, `docs/en/*.md` y `contracts/multi-repo-guide.md`
  - When se ejecuta `rsdd_check.py --spec-dir spec --strict --check-links`
  - Then todos los enlaces relativos resuelven sin errores
- RNF: cero dependencias externas (`ADR-0004`); bind por defecto en `127.0.0.1`.

## 6. Fuera de alcance de este cambio

- Base de datos propia o autenticación multiusuario en Studio.
- Empaquetado npm/PyPI.
- Cierre de la Fase 2 (validación en proyectos reales).

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

- [x] [Q01] ¿Stack de `packs/studio/`?
  - Respuesta humana: Python estándar `http.server` + HTML/CSS/JS vanilla (cero dependencias).
- [x] [Q02] ¿Estructura de la traducción al inglés (`P02`)?
  - Respuesta humana: `README.en.md` + `docs/en/` consolidado en 4 guías manteniendo español canónico (`ADR-0002`).
- [x] [Q03] ¿Estado de Fase 2 en `spec/ROADMAP.md`?
  - Respuesta humana: permanece `PENDING` hasta validar en proyectos reales.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-11-27 | Nivel: 2.

> Nota: al cerrar el cambio, el riesgo observado se registra en `evidence.md`
> (Nivel 2+); el nivel nunca baja.
