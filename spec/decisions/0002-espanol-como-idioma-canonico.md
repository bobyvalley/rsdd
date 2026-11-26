# ADR-0002: Español como idioma canónico

Fecha: 2026-11-26

Estado: ACCEPTED

Decisores: Fundación del proyecto

## 1. Contexto

El manual original y la mayor parte de la terminología de R-SDD están en español.
El proyecto necesita una única versión canónica para evitar divergencias entre
traducciones y para que las specs, docs y plantillas usen el mismo lenguaje.

## 2. Decisión

El español es el idioma canónico de R-SDD. Las traducciones son bienvenidas, pero:

- no sustituyen la versión canónica sin una ADR;
- viven en carpetas separadas (por ejemplo, `docs/en/`);
- si contradicen la versión canónica, manda la canónica;
- los identificadores de requisito y los nombres de archivo no se traducen.

## 3. Alternativas consideradas

- **Inglés canónico**: mayor alcance inicial, pero obligaría a traducir todo el
  material fundacional y perdería matices del manual original.
- **Bilingüe desde el día uno**: coste alto y riesgo de deriva antes de validar
  el método.

## 4. Consecuencias

- Positivas: una sola fuente de verdad, menor coste de mantenimiento inicial,
  coherencia terminológica.
- Negativas: menor adopción internacional a corto plazo.
- Mitigación: traducción al inglés planificada tras validar el método con un
  proyecto real.
