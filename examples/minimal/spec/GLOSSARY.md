# GLOSSARY — Turnos

| Término | Definición exacta | Términos a evitar | Dominio |
|---|---|---|---|
| **Cuenta** | Identidad de un empleado o responsable con credenciales propias. | Usuario, perfil | auth |
| **Intento fallido** | Autenticación con credenciales incorrectas registrada para una cuenta. | Error de login | auth |
| **Bloqueo** | Estado temporal que impide autenticarse tras superar el umbral de intentos. | Ban, suspensión | auth |
| **Sesión** | Periodo autenticado con un token válido. | Login | auth |
| **Turno** | Franja de trabajo asignada a una persona en una fecha. | Shift, slot | turnos |
| **Publicación** | Acción de hacer visible un turno al empleado. | Envío | turnos |
| **Notificación** | Aviso entregado a una persona sobre un turno o una cuenta. | Mensaje, alerta | notificaciones |
| **Clave de idempotencia** | Identificador que evita duplicar una notificación al reintentar. | ID de mensaje | notificaciones |
