# PROPOSAL — [000-fundacion-rsdd] Fundación de R-SDD

Autor: Fundación del proyecto | Fecha: 2026-11-26 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

Existe un manual operativo y un kit de plantillas para un "Método de
Especificaciones por Niveles para Desarrollo con IA". El material es valioso,
pero está en un único documento: no tiene especificación normativa, no tiene
repositorio estructurado, no tiene ejemplo ejecutable ni verificación
determinista.

La oportunidad es formalizarlo como **R-SDD**, una metodología con:

- especificación normativa versionada;
- manual explicativo;
- kit de plantillas;
- ejemplo completo;
- scripts de inicialización y validador;
- gobernanza para evolucionar sin romper adopciones.

## 2. Qué cambia

- Se crea el repositorio `bobyvalley/rsdd` con la estructura canónica de R-SDD.
- Se redacta la especificación normativa en `/spec/specs/` (metodología,
  artefactos, agentes, verificación).
- Se escribe el manual en `/docs/` y el kit en `/templates/`.
- Se añade un ejemplo mínimo completo en `/examples/minimal/`.
- Se añaden scripts de inicialización y un validador determinista.
- Se registran ADRs de fundación y gobernanza.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación | Justificación |
|---|---:|---|
| A. Alcance | 2 | Varios dominios: metodología, artefactos, agentes, verificación |
| B. Reversibilidad | 1 | Reversible con esfuerzo; no hay datos ni dinero en juego |
| C. Incertidumbre | 2 | Se sabe qué se quiere, pero no exactamente qué forma tendrá |
| D. Personas | 1 | Un equipo pequeño |
| E. Exposición | 2 | Contrato público: la metodología será usada por terceros |
| **Total y nivel** | **8 → Nivel 3** | Override aplicado: no era necesario (E=2 ya implica N2 mínimo) |

## 4. Impacto y riesgo

- Dominios afectados: todos los de la metodología.
- Contratos públicos afectados: la propia metodología y sus plantillas.
- Riesgo global: Medio.
- Reversibilidad: Parcial (se puede reescribir, pero rompería adopciones
  tempranas).

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [MET-R01] Escenario: clasificación fundacional
  - Given el cambio de fundación
  - When se puntúan los ejes A–E
  - Then la suma es 8 y el nivel es 3

- [ART-R01] Escenario: estructura creada
  - Given el repositorio vacío
  - When se aplica la fundación
  - Then existen `/spec`, `/docs`, `/templates`, `/examples` y `/scripts` con los
    artefactos definidos

- [AGT-R01] Escenario: agente puede arrancar
  - Given un agente sin contexto previo
  - When lee `AGENTS.md`, `spec/CONSTITUTION.md` y `spec/STATE.md`
  - Then identifica el estado del proyecto y la siguiente acción

- [VER-R01] Escenario: verificación determinista
  - Given la especificación y el ejemplo
  - When se ejecuta `rsdd_check.py`
  - Then ambas estructuras pasan sin errores

- RNF: el método debe seguir siendo aplicable con Markdown, Git y Python
  estándar, sin dependencias externas.

## 6. Fuera de alcance de este cambio

- Decisión de licencia (queda en `STATE.md` como P01).
- Traducción al inglés (queda como P02).
- CLI `rsdd` y publicación de paquetes.
- Validación con proyectos reales externos.
- Cobertura semántica completa del validador.

## 7. Preguntas abiertas

Ninguna que bloquee este cambio. Las decisiones diferidas (licencia y
traducción) están registradas en `STATE.md` y no impiden la fundación.

## 8. Aprobación

Aprobado por: Fundación del proyecto | Fecha: 2026-11-26 | Nivel: 3
