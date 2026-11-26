# ADR-0006: Adopción de la licencia MIT

Fecha: 2026-11-26

Estado: ACCEPTED

Decisores: Roberto Lavalle

## 1. Contexto

R-SDD nace como una metodología abierta para que cualquier persona o equipo la
utilice, adapte y critique para mejorarla. Sin un archivo `LICENSE` explícito,
los repositorios mantienen por defecto todos los derechos reservados (`P01` en
`STATE.md`), lo que frena la adopción y las contribuciones externas.

## 2. Decisión

- Adoptar la licencia **MIT** para todo el repositorio (especificación, manual,
  plantillas, ejemplos y scripts) con atribución a **Roberto Lavalle**.
- Publicar `LICENSE` en la raíz del repositorio y cerrar `P01` en `STATE.md`.

## 3. Alternativas consideradas

- **Apache-2.0**: igual de permisiva con cláusula de patentes, pero más extensa
  y orientada principalmente a software complejo.
- **CC BY 4.0 / CC BY-SA 4.0**: adecuada para texto, pero encaja peor con los
  scripts en Python/PowerShell/Bash y obligaría a una doble licencia.

## 4. Consecuencias

- Positivas: máxima sencillez, compatibilidad empresarial y adopción sin
  fricción para texto, plantillas y scripts.
- Negativas: no incluye cláusula explícita de patentes ni *copyleft*.
- Impacto en CONSTITUTION.md o contratos: ninguno; refuerza el carácter abierto
  del proyecto.
