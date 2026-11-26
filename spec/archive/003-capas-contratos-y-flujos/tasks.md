# TASKS — [003-capas-contratos-y-flujos] Capas opcionales, contratos y flujos conversacionales

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación.

- [x] T01  Crear carpeta y artefactos base de `003-capas-contratos-y-flujos`
      Cubre: [MET-R05, ART-R01]
      Verificación: artefactos creados según plantillas
      Dependencias: [Ninguna]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T02  Actualizar specs vivas, asignar owners, crear `ADR-0007` y `spec/ROADMAP.md`
      Cubre: [MET-R09, VER-R10, ART-R07, ART-R10]
      Verificación: `python scripts/rsdd_check.py --spec-dir spec --strict`
      Dependencias: [T01]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T03  Crear contrato público `contracts/runtime-conformance.md` y actualizar `contracts/README.md`
      Cubre: [MET-R09, VER-R10]
      Verificación: enlace relativo válido y coherencia con specs vivas
      Dependencias: [T02]
      Asignable a: [agente-arquitectura]
      Estado: DONE

- [x] T04  Crear pack opcional `packs/delivery/` en Markdown puro
      Cubre: [MET-R09, ART-R08]
      Verificación: enlaces internos válidos y cero marcas de terceros
      Dependencias: [T02]
      Asignable a: [agente-producto]
      Estado: DONE

- [x] T05  Crear pack opcional `packs/toolkit/prompts/` con 4 flujos conversacionales
      Cubre: [MET-R09, AGT-R06]
      Verificación: enlaces internos válidos y flujos agnósticos
      Dependencias: [T02]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T06  Añadir `--check-links` en `scripts/rsdd_check.py`, tests `unittest` y CI
      Cubre: [VER-R02, VER-R10]
      Verificación: `python -m unittest discover -s scripts -p "test_*.py" -v` y `--check-links`
      Dependencias: [T02]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T07  Crear `docs/13-capas-y-extensiones.md` y actualizar `README.md`
      Cubre: [MET-R09, VER-R10]
      Verificación: `python scripts/rsdd_check.py --spec-dir spec --strict --check-links`
      Dependencias: [T03, T04, T05, T06]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T08  Ejecutar puertas completas, completar `evidence.md`, publicar `0.3.0` y archivar
      Cubre: [MET-R05, ART-R06, ART-R09, ART-R10, VER-R05]
      Verificación: todas las puertas Capa 1, 2 y 3 en verde tras archivar
      Dependencias: [T02, T03, T04, T05, T06, T07]
      Asignable a: [agente-orquestador]
      Estado: DONE

## Checklist de cierre del cambio (Pasos 8 y 9)

- [x] Capa 1 (puertas deterministas) en verde
- [x] Capa 2 (todos los escenarios Given/When/Then y RNF verificados)
- [x] Capa 3 (revisión independiente completada)
- [x] `evidence.md` completo (Nivel 2+)
- [x] Desviaciones registradas en `log.md`
- [x] Deltas fusionados en `/spec/specs/`
- [x] Carpeta movida a `/spec/archive/003-capas-contratos-y-flujos`
- [x] `STATE.md` actualizado
