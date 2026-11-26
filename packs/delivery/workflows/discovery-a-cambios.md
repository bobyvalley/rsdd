# Flujo Discovery → Cambios (`packs/delivery`)

Este flujo conecta la definición de producto (Nivel 3) con la ejecución atómica
de `R-SDD Core` (cambios Nivel 1–2) usando **únicamente Markdown y Git**.

## Secuencia

1. **Brief (`spec/product/brief.md`)**: define problema, perfiles y objetivos
   medibles (`OUT-nn`). No avances si los objetivos son funcionalidades en lugar
   de resultados.
2. **PRD (`spec/product/prd.md`)**: traduce `OUT-nn` en épicas priorizadas
   (`EP-nn`), requisitos clave y RNF transversales.
3. **Arquitectura (`spec/architecture/vision.md`)**: delimita dominios (una
   carpeta en `spec/specs/<dominio>/`), contratos en `/contracts` y ADRs
   iniciales en `spec/decisions/`.
4. **Roadmap (`spec/ROADMAP.md`)**: organiza fases con objetivo verificable.
5. **Troceado por épica (`epic.md`)**: convierte cada épica en cambios de
   **Nivel 1 o Nivel 2** (máximo 15–20 tareas por cambio).
6. **Ejecución en `Core`**: cada cambio sigue los 9 pasos de `Core`, incluyendo
   `evidence.md` (Nivel 2+) y Paso 9 (fusión + archivo + sincronización).

## Cierre de fase

Una fase del `ROADMAP.md` solo se cierra cuando:

- todos sus cambios Nivel 1–2 están en `spec/archive/` como `MERGED`;
- no quedan hotfixes sin reconciliar en `spec/STATE.md`;
- se revisan `brief.md`, `prd.md` y `vision.md` con lo aprendido antes de abrir
  la fase siguiente.
