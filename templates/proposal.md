<!-- R-SDD · Plantilla: proposal.md · Nivel: 1+ · Obligatoria antes de diseñar -->

# PROPOSAL — [ID: NNN-slug] [Título del cambio]

Autor: [Persona o Agente] | Fecha: [YYYY-MM-DD] | Estado: [DRAFT | CLARIFYING |
APPROVED]

## 1. Por qué (problema u oportunidad)

[Contexto breve y valor esperado vinculado a PROJECT.md o ROADMAP.md].

## 2. Qué cambia

- [Cambio concreto 1].
- [Cambio concreto 2].

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | [0-2] | [Un archivo / un dominio / varios] |
| B. Reversibilidad | [0-2] | [Trivial / esfuerzo / irreversible] |
| C. Incertidumbre | [0-2] | [Qué / cómo] |
| D. Personas | [0-2] | [1 / equipo / varios equipos] |
| E. Exposición | [0-2] | [Interno / usuarios / seguridad-datos-dinero] |
| **Total y nivel** | **[Suma] → Nivel [0-3]** | Override aplicado (B=2 o E=2): [Sí / No] |

## 4. Impacto y riesgo

- Dominios afectados: [`/spec/specs/dominio-a`, `/spec/specs/dominio-b`].
- Padre (opcional): [Ninguno | NNN-slug | EP-XX].
- Contratos públicos afectados: [Ninguno | Lista].
- Riesgo global: [Bajo | Medio | Alto].
- Reversibilidad: [Total | Parcial | Irreversible].
- Rutas permitidas (opcional): [Ninguna restricción | Lista de rutas/globs de escritura].
- Contratos de solo lectura (opcional): [Ninguno | Lista de rutas de solo lectura].
- Red (opcional): [Sin restricción | none | local | restricted].
- Comandos permitidos (opcional): [Sin restricción | Lista de comandos permitidos en sandbox].

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [DOM-RXX] Escenario: [nombre]
  - Given [...]
  - When [...]
  - Then [...]
- RNF del cambio: [métrica o restricción comprobable].

## 6. Fuera de alcance de este cambio

- [Qué queda explícitamente fuera para evitar expansión de alcance].

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

- [ ] [Q01] Contexto: [...] | Pregunta: [...] | Opciones y recomendación: [...]
  - Respuesta humana: [Pendiente]

## 8. Aprobación

- Aprobado por: [Nombre/rol] | Fecha: [YYYY-MM-DD] | Nivel: [N].

> Nota: al cerrar el cambio, el riesgo observado se registra en `evidence.md`
> (Nivel 2+) o en `log.md` (Nivel 1); el nivel nunca baja.
