# Reportes de miembros y mensajes

Permite que los miembros señalen un mensaje o a otro miembro para que lo revise tu equipo de moderación.

## Elige qué se puede reportar {#types}

En `/setup`, abre **Módulos de comunidad → Reportes**. Los reportes de miembros y los de mensajes tienen ajustes separados. Selecciona el tipo que quieras configurar.

## Elige un destino {#destination}

Elige un canal privado que puedan leer tus moderadores. En ese canal, Filo necesita **Ver canal**, **Enviar mensajes**, **Insertar enlaces** y **Leer el historial de mensajes**. Da a cada tipo de reporte su propio destino, distinto del canal del registro de auditoría.

Activa el tipo de reporte seleccionado. En su configuración también puedes elegir a qué roles avisar y cuántas pruebas debe incluir un reporte.

## Ajusta las reglas {#rules}

| Ajuste | Qué cambia |
| --- | --- |
| Roles de notificación | Hasta 5 roles que Filo menciona en cada reporte |
| Rol ignorado | Un rol cuyos miembros no pueden enviar reportes |
| Evidencias | Cuántos enlaces debe incluir un reporte, de 0 a 5 |
| Longitud de la razón | La razón más corta y la más larga para miembros y revisores |
| Mensajes directos | Si quien ha enviado el reporte recibe el resultado |
| Reportes revisados | Si Filo elimina un reporte cuando alguien lo revisa |
| Excepciones | Hasta 25 canales sin reportes o roles que no se pueden reportar |

> [!TIP]
> Pide al menos un enlace si recibes muchos reportes sin pruebas. Filo admite enlaces a Imgur, Gyazo, YouTube y archivos subidos a Discord.

## Envía un reporte {#submit}

Abre el menú contextual de un miembro o de un mensaje en Discord. En **Aplicaciones**, selecciona la acción de Filo para reportar y sigue las indicaciones. Comprueba que el reporte llega al canal configurado para ese tipo.

También puedes reportar a un miembro con un comando:

```discord
/report member member: @Zed reason: Envía estafas por mensaje directo
```

Los miembros deben esperar 60 segundos entre dos reportes. No pueden reportarse a sí mismos ni reportar a bots, al propietario del servidor o a miembros con **Administrador** o **Gestionar servidor**.

## Revisa un reporte {#review}

Cada reporte llega con sus datos y los botones para gestionarlo.

```discord-message
channel: reportes
messages:
  - text: <@&Moderación>
    embed:
      color: yellow
      title: Registro de reportes
      fields:
        - name: Evento emitido
          value: Miembro reportado.
        - name: Estado
          value: Pendiente.
        - name: Miembro
          value: "**[Zed](#)** (123456789012345678)"
        - name: ID del caso
          value: "#4"
          inline: true
        - name: Fecha
          value: 26/12/2026 @ 10:24 (hace unos segundos)
          inline: true
        - name: Responsable
          value: "**[User](#)** (234567890123456789)"
        - name: Razón
          value: Envía estafas por mensaje directo
      server: Night Owls
      date: hoy a las 10:24
    buttons:
      - label: Aprobar
        style: success
      - label: Denegar
        style: danger
      - label: Ignorar
      - label: Acciones variadas
        style: primary
```

| Botón | Función |
| --- | --- |
| Aprobar | Acepta el reporte y te pide una razón. |
| Denegar | Rechaza el reporte y te pide una razón. |
| Ignorar | Da el rol ignorado a quien ha enviado el reporte para que no pueda enviar más. Púlsalo otra vez para quitar el rol. El reporte sigue abierto. |
| Acciones variadas | Abre el avatar o el perfil del miembro. |
| Gestionar este mensaje | Abre las acciones del mensaje. Aparece en los reportes de mensajes. |

Para usar **Ignorar**, primero [elige un rol ignorado](#rules) para los reportes de miembros. Aprobar un reporte no sanciona a nadie. Decide qué hacer después con un [comando de sanción](sanctions.md).

Para revisar reportes, un moderador necesita **Gestionar roles** en Discord o uno de estos permisos de Filo: **APPROVE_REPORTS**, **DENY_REPORTS** o **MANAGE_REPORTS**. [Asigna permisos de Filo](../reference/filo-permissions.md)

[Reportes en la wiki de Filo](https://wiki.filobot.xyz/es/modules/reports)
