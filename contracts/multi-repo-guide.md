# Guía multi-repositorio y contratos públicos (`/contracts`)

Cuando varios servicios o equipos evolucionan en repositorios separados, R-SDD
evita dependencias implícitas separando las specs internas de cada servicio de
los **contratos públicos compartidos**.

## 1. Topología recomendada

```text
servicio-auth/
  └── spec/          Specs vivas internas de auth + cambios propios
servicio-notificaciones/
  └── spec/          Specs vivas internas de notificaciones
contracts/           Repositorio o carpeta compartida de contratos públicos
  ├── README.md
  └── <evento-o-api>.v1.md
```

- Cada servicio mantiene su propio `/spec` y sus propias puertas deterministas.
- Las interfaces públicas (APIs REST/gRPC, eventos de dominio, esquemas) viven
  en `/contracts` como fuente de verdad compartida.

## 2. Constitución en dos capas

1. **Constitución global de organización**: reglas no negociables de seguridad,
   observabilidad (`correlation_id`), formato de contratos y prohibición de PII.
2. **Constitución local por servicio**: extiende la global con su stack y
   comandos de Capa 1, sin contradecirla nunca.

## 3. Protocolo obligatorio para cambios de contrato

Todo cambio en un contrato público es **Nivel 2 mínimo** (`B=2` o `E=2`):

1. **Propuesta y aprobación de consumidores**: `proposal.md` lista todos los
   servicios consumidores; requiere aprobación explícita de los equipos
   consumidores en el Paso 6.
2. **Versionado y convivencia (*expand-and-contract*)**: no rompas consumidores
   en el acto; publica `v2` manteniendo `v1` durante un periodo de convivencia
   acordado, o añade campos opcionales retrocompatibles.
3. **Coordinación en `STATE.md`**: si un cambio de producto toca varios
   repositorios, registra en el `STATE.md` de cada servicio la dependencia y el
   orden de fusión.
4. **Evidencia (`evidence.md`)**: incluye las pruebas de contrato ejecutadas en
   productor y consumidores antes de cerrar.

Ejemplo de contrato público: [`examples/account-lockout.v1.md`](examples/account-lockout.v1.md).
