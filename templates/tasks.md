<!-- R-SDD · Plantilla: tasks.md · Nivel: 1+ · Máximo 15–20 tareas -->

# TASKS — [NNN-slug] [Título del cambio]

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación. Si superas 15–20 tareas, divide el cambio.

- [ ] T01  [Descripción concreta de la tarea]
      Cubre: [DOM-R01]
      Verificación: [Test de dominio / integración / comprobación manual]
      Dependencias: [Ninguna]
      Asignable a: [agente-testing | agente-backend | persona]
      Perfil modelo (opcional): [architect | executor]
      Estado: PENDING

- [ ] T02  [Descripción concreta de la tarea]
      Cubre: [DOM-R01, RNF-01]
      Verificación: [Puertas Capa 1 + test de escenario X]
      Dependencias: [T01]
      Asignable a: [agente-backend]
      Perfil modelo (opcional): [architect | executor]
      Estado: PENDING

## Checklist de cierre del cambio (Pasos 8 y 9)

- [ ] Capa 1 (puertas deterministas) en verde
- [ ] Capa 2 (todos los escenarios Given/When/Then y RNF verificados)
- [ ] Capa 3 (revisión independiente completada)
- [ ] `evidence.md` completo (Nivel 2+)
- [ ] Desviaciones registradas en `log.md`
- [ ] Deltas fusionados en `/spec/specs/`
- [ ] Carpeta movida a `/spec/archive/[NNN-slug]`
- [ ] `STATE.md` actualizado
