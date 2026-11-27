# Contratos públicos compartidos

Aquí viven las interfaces y contratos públicos que otros servicios, equipos o
herramientas externas consumen.

## Contratos vigentes

| Contrato | Versión | Propósito |
|---|---|---|
| [`runtime-conformance.md`](runtime-conformance.md) | `1.0.0` | Entradas, invariantes y salidas para motores externos (`Runtime-Compliant`) |
| [`change-manifest.v1.md`](change-manifest.v1.md) | `1.3.0` | Esquema JSON determinista para `change export` y `evidence build` |
| [`multi-repo-guide.md`](multi-repo-guide.md) | `1.0.0` | Topología, constitución en dos capas y convivencia *expand-and-contract* |
| [`conformance/README.md`](conformance/README.md) | `1.0.0` | Suite ejecutable de certificación `Runtime-Compliant` |
| [`examples/account-lockout.v1.md`](examples/account-lockout.v1.md) | `1.0.0` | Ejemplo de contrato de evento público (`AccountLocked.v1`) |

## Reglas

- Un cambio en un contrato público es **Nivel 2 mínimo** (`B=2` o `E=2`).
- Requiere aprobación de los consumidores afectados.
- Debe incluir versionado y periodo de convivencia.
- El contrato debe ser agnóstico de implementación: esquema o protocolo, no
  código acoplado.

En un proyecto de un solo repositorio sin consumidores externos puede contener
únicamente los contratos de método aplicables.
