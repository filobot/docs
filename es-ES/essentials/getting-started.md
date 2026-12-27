# Primeros pasos

Invita a Filo a tu servidor de Discord, elige el idioma en el que habla y activa tu primer módulo.

## Invita a Filo {#invite}

1. Abre la [invitación de Filo](https://filo.gg/invite) con la cuenta de Discord que usas para gestionar tu servidor.
2. Selecciona el servidor y continúa.
3. Revisa los permisos que solicita Filo. Conserva los de los módulos que vayas a usar.
4. Autoriza a Filo y completa el captcha si Discord te lo muestra.

Discord crea un rol llamado **Filo** con los permisos que hayas conservado. Si quitas alguno ahora, puedes concederlo más tarde en **Ajustes del servidor → Roles**.

> Para invitar a Filo, usa la cuenta propietaria del servidor o una que tenga el permiso **Gestionar servidor** o **Administrador**. En la lista solo aparecen los servidores donde puedes añadirlo.

## Abre el menú de configuración {#setup}

Envía este comando en un canal donde Filo pueda responder. Necesitas el permiso **Administrador** de Discord o [el permiso de administrador del propio Filo](../reference/filo-permissions.md).

```discord
/setup
```

El menú agrupa los módulos en dos categorías:

| Categoría | Módulos |
| --- | --- |
| Comunidad | Comandos, Idioma y Reportes |
| Moderación | Auto Moderación |

El menú permanece activo durante 14 minutos. Si abres uno nuevo, el anterior deja de funcionar.

> [!TIP]
> Los mensajes de bienvenida, los registros y los filtros de mensajes tienen sus propios comandos, como `/welcomes` y `/anti-spam`. Cada guía muestra los que necesita.

## Elige el idioma del servidor {#language}

1. Selecciona **Módulos de comunidad** y después **Idioma**.
2. Abre la configuración y selecciona el idioma de tu comunidad.
3. Consulta los ajustes del módulo para confirmar el nombre y el código del idioma.

[Cambia o restablece el idioma del servidor](../reference/server-language.md)

## Prueba tu primer comando {#first-command}

Envía `/core help` para explorar las categorías de comandos. Después, activa un módulo. Así responde Filo cuando activas el mensaje de bienvenida:

```discord-message
channel: staff
messages:
  - by: User
    command: /welcomes enable
    embed:
      color: main
      text: |
        ✅ El módulo **bienvenidas** se ha activado correctamente.

        **CONSEJO**: Establece el canal de bienvenidas ejecutando este comando: **/welcomes channel**.
```

## Qué hacer después {#next-steps}

- [Comprueba los roles y permisos](permissions.md) para que tu equipo y Filo puedan hacer su trabajo.
- [Saluda a los nuevos miembros](welcome-messages.md) con un mensaje y un rol.
- [Filtra los mensajes](../moderation/message-filters.md) para frenar el spam, las estafas y los enlaces no deseados.
- [Registra los eventos del servidor](../moderation/audit-logging.md) en un canal privado.
