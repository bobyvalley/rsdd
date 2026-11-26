# TASKS — 001-bloqueo-de-cuenta

- [x] T01  Escribir tests de dominio para el contador y el bloqueo
      Cubre: [AUTH-R03, AUTH-NF03]
      Verificación: `npm test -- auth/attempts`
      Dependencias: Ninguna
      Asignable a: agente-testing
      Estado: DONE

- [x] T02  Implementar `RegisterFailedAttempt` y la consulta de bloqueo
      Cubre: [AUTH-R03]
      Verificación: tests de dominio + `npm run test:int`
      Dependencias: T01
      Asignable a: agente-backend
      Estado: DONE

- [x] T03  Añadir migración `auth_attempts` y repositorio PostgreSQL
      Cubre: [AUTH-R03, AUTH-NF01]
      Verificación: migración aplicada en entorno de test + test de integración
      Dependencias: T02
      Asignable a: agente-backend
      Estado: DONE

- [x] T04  Enviar notificación idempotente de bloqueo
      Cubre: [AUTH-R03, AUTH-NF03]
      Verificación: test de integración con outbox y reintento
      Dependencias: T02
      Asignable a: agente-backend
      Estado: DONE

- [x] T05  Añadir evento de auditoría y métrica de bloqueos
      Cubre: [AUTH-NF04]
      Verificación: revisión de log de auditoría + test de observabilidad
      Dependencias: T02
      Asignable a: agente-backend
      Estado: DONE

- [x] T06  Actualizar contrato `AuthPort` y documentación de errores
      Cubre: [AUTH-R03]
      Verificación: revisión de contrato + test de contrato
      Dependencias: T02
      Asignable a: persona
      Estado: DONE

## Checklist de cierre del cambio (Pasos 8 y 9)

- [x] Capa 1 (puertas deterministas) en verde
- [x] Capa 2 (todos los escenarios Given/When/Then y RNF verificados)
- [x] Capa 3 (revisión independiente completada)
- [x] `evidence.md` completo (Nivel 2+)
- [x] Desviaciones registradas en `log.md`
- [x] Deltas fusionados en `/spec/specs/`
- [x] Carpeta movida a `/spec/archive/001-bloqueo-de-cuenta`
- [x] `STATE.md` actualizado
