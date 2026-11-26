# PROJECT — R-SDD

Tipo de proyecto: Producto metodológico (especificación + manual + kit)
Autor y responsable de producto: Roberto Lavalle
Repositorio: `bobyvalley/rsdd`

## 1. Problema y usuarios

### Problema

Los equipos que desarrollan software con agentes de IA carecen de un método
ligero, verificable y agnóstico para:

- convertir intención en especificaciones verificables;
- graduar la ceremonia según el riesgo real;
- mantener el estado entre sesiones y entre personas;
- impedir que los agentes inventen requisitos o debiliten tests;
- separar lo objetivo (puertas deterministas) de lo subjetivo (revisión).

Los frameworks existentes aportan piezas valiosas, pero no un modelo completo
que las integre sin imponer una herramienta ni una ceremonia uniforme.

### Usuarios principales

- **Tech leads y arquitectos**: necesitan gobierno sin burocracia.
- **Equipos pequeños con IA**: necesitan continuidad y criterios claros.
- **Equipos de plataforma**: necesitan contratos, niveles y puertas.
- **Agentes de IA**: necesitan un protocolo explícito de arranque, permisos y
  escalado.
- **Formadores y consultores**: necesitan un método explicable y plantillas
  listas.

## 2. Objetivos medibles (outcomes)

- [OUT-01] Un equipo nuevo puede inicializar R-SDD y ejecutar su primer cambio
  Nivel 2 en menos de un día de trabajo efectivo.
- [OUT-02] Al menos el 80% de los cambios cerrados dejan la spec viva
  actualizada y el cambio archivado.
- [OUT-03] La clasificación de riesgo de un cambio típico lleva menos de 5
  minutos.
- [OUT-04] El método se aplica sin instalar dependencias externas: Markdown,
  Git y, opcionalmente, Python estándar.
- [OUT-05] Un agente puede retomar el trabajo leyendo `STATE.md`, `tasks.md` y
  la spec del dominio, sin conversación previa.

## 3. Fuera de alcance

- Implementar una herramienta comercial o un servicio SaaS.
- Imponer un lenguaje, framework o arquitectura de software.
- Sustituir a Scrum, Kanban, Jira, Notion o el CI del equipo.
- Generar código automáticamente.
- Certificar equipos o empresas.

## 4. Restricciones

- Plazo: sin fecha límite; la calidad de la especificación prevalece.
- Presupuesto: proyecto abierto, sin infraestructura dedicada.
- Normativa: ninguna específica; se aplican buenas prácticas de privacidad y
  seguridad.
- Idioma canónico: español.
- Licencia: MIT (`LICENSE`, `ADR-0006`).

## 5. Mapa inicial de dominios

- `spec/specs/metodologia/spec.md`: principios, riesgo, niveles y ciclo.
- `spec/specs/artefactos/spec.md`: estructura, specs vivas, deltas y estados.
- `spec/specs/agentes/spec.md`: protocolo, roles, permisos y comunicación.
- `spec/specs/verificacion/spec.md`: capas, puertas, trazabilidad y cierre.

## 6. Riesgos iniciales

| Riesgo | Impacto | Mitigación |
|---|---|---|
| Sobredocumentación | Abandono del método | Niveles y ejemplos de proporcionalidad |
| Deriva entre spec y docs | Pérdida de confianza | Constitución + validador + revisión |
| Dependencia de una herramienta | Lock-in | Markdown puro y scripts estándar |
| Complejidad para equipos pequeños | Baja adopción | Perfil `minimal` y guías de adopción |
| Ambigüedad en el nombre | Mala comunicación | Nombre y tagline canónicos en README |
