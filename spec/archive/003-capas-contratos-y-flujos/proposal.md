# PROPOSAL — [003-capas-contratos-y-flujos] Capas opcionales, contratos y flujos conversacionales

Autor: Roberto Lavalle + agente R-SDD | Fecha: 2026-11-26 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

R-SDD `v0.2.1` define un núcleo sólido (`Core`) con evidencia ejecutable y
licencia MIT, pero presenta tres retos para su adopción y evolución:

1. En proyectos grandes (Nivel 3), `Core` menciona `brief`, `prd`, `architecture`
   y `ROADMAP.md` pero no ofrece plantillas ligeras ni un flujo de troceado a
   cambios Nivel 1–2.
2. Quien adopta R-SDD desde cero sufre el síndrome de la página en blanco al
   redactar `PROJECT.md`, `CONSTITUTION.md`, `proposal.md` o `evidence.md`.
3. Motores externos de ejecución de agentes necesitan un contrato público claro
   (`Runtime-Compliant`) sin acoplar `Core` a ningún runtime ni herramienta.
4. `rsdd_check.py` aún no valida enlaces relativos rotos entre documentos `.md`.

## 2. Qué cambia

- Matriz de capacidades en `Core`: `MET-R09` (packs opcionales sin contradecir
  ni acoplar `Core`) y `VER-R10` (conformidad por capa y `--check-links`).
- `ADR-0007` documentando la arquitectura de capas y packs opcionales en monorepo.
- Activación de `spec/ROADMAP.md` para gobernar las fases `v0.3.0` → `v1.0.0`.
- Contrato público `contracts/runtime-conformance.md`.
- Pack opcional `packs/delivery/` en Markdown puro (`brief`, `prd`,
  `architecture`, `epic`, `discovery-a-cambios.md`).
- Pack opcional `packs/toolkit/prompts/` con 4 flujos conversacionales para
  entrevistar y redactar artefactos R-SDD de forma fluida.
- Flag `--check-links` en `scripts/rsdd_check.py`, tests en
  `scripts/test_rsdd_check.py` y ejecución en CI.
- Manual `docs/13-capas-y-extensiones.md`, actualización de `README.md` y
  asignación de `Roberto Lavalle` como owner de los 4 dominios.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 2 | Toca specs vivas, contracts, packs, scripts, CI, docs y README |
| B. Reversibilidad | 2 | Introduce contrato público `contracts/runtime-conformance.md` |
| C. Incertidumbre | 0 | Arquitectura y alcance definidos en el plan maestro |
| D. Personas | 1 | Usuarios, contribuidores y creadores de runtimes externos |
| E. Exposición | 1 | Repositorio público, sin credenciales ni datos personales |
| **Total y nivel** | **6 → Nivel 2** | Override aplicado (B=2 o E=2): Sí (B=2) |

## 4. Impacto y riesgo

- Dominios afectados: `metodologia`, `verificacion` (más actualización de
  owners en `artefactos` y `agentes`).
- Contratos públicos afectados: nuevo `contracts/runtime-conformance.md`.
- Riesgo global: Medio.
- Reversibilidad: Irreversible en contrato público publicado; reversible con
  esfuerzo en packs opcionales y scripts.

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [MET-R09] Independencia de `Core` y matriz de capacidades.
  - Given un repositorio con solo `/spec` y `AGENTS.md` (sin `packs/`)
  - When se ejecuta un cambio Nivel 2 manualmente
  - Then `rsdd_check.py --strict` pasa con 0 errores y 0 avisos
- [VER-R10] Comprobación automática de enlaces relativos.
  - Given un archivo `.md` con un enlace relativo a una ruta inexistente
  - When se ejecuta `rsdd_check.py --check-links`
  - Then reporta error indicando archivo y enlace roto
- [RUN-CONF-01] Contrato agnóstico de Runtime.
  - Given `contracts/runtime-conformance.md`
  - When un runtime externo implementa sus entradas, invariantes y salidas
  - Then genera artefactos que superan `rsdd_check.py --strict` sin acoplar `Core`
- RNF: cero dependencias externas en `scripts/`; redacción y plantillas 100%
  propias de R-SDD sin marcas de terceros.

## 6. Fuera de alcance de este cambio

- CLI interactiva empaquetada (`v0.4.0`).
- GitHub Action reutilizable (`v0.4.0`).
- UI local `packs/studio/` (`v0.5.0`).
- Traducción al inglés (`P02`, `v0.5.0`).

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

- [x] [Q01] ¿Se activa `spec/ROADMAP.md` en monorepo con `/packs/`?
  - Respuesta humana: Sí, monorepo aislado en `/packs/` y `spec/ROADMAP.md` activado.
- [x] [Q02] ¿Identidad de packs y flujos?
  - Respuesta humana: 100% propios de R-SDD, sin marcas ni textos de terceros.
- [x] [Q03] ¿Owners de dominio en `spec/specs/*/spec.md`?
  - Respuesta humana: asignar `Roberto Lavalle`.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-11-26 | Nivel: 2.

> Nota: al cerrar el cambio, el riesgo observado se registra en `evidence.md`
> (Nivel 2+); el nivel nunca baja.
