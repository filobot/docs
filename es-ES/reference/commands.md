# Referencia de comandos

Encuentra el comando que necesitas en Discord y controla qué comandos están disponibles en tu servidor.

## Explora la lista de comandos {#browse}

Escribe `/` en un canal de Discord y selecciona Filo en el selector de aplicaciones. Discord muestra los comandos disponibles en ese contexto. Ejecuta `/core help` para explorar las categorías de Filo.

Discord marca las opciones obligatorias de cada comando y te sugiere las demás mientras escribes. Estas guías escriben cada opción como `nombre: valor`, por ejemplo `reason: Spam`. Si usas Discord en español, puede que veas traducido el nombre de alguna opción, como `acción` en lugar de `action`.

## Comandos habituales {#common}

| Comando | Función |
| --- | --- |
| `/core help` | Abre la ayuda y las categorías de comandos. |
| `/setup` | Abre el menú de configuración del servidor. |
| `/core ping` | Comprueba si Filo responde. |
| `/core support` | Indica cómo conseguir ayuda. |
| `/core status` | Muestra el estado del servicio. |
| `/core invite` | Te da el enlace para invitar a Filo a otro servidor. |

## Configuración {#settings}

Cada módulo tiene una guía con sus opciones.

| Comando | Qué configura |
| --- | --- |
| `/setup` | [Idioma](server-language.md), [reportes](../moderation/reports.md), [automoderación](../moderation/auto-moderation.md) y [acceso a los comandos](#access) |
| `/welcomes` | [Mensaje y rol de bienvenida](../essentials/welcome-messages.md) |
| `/farewells` | [Mensaje de despedida](../community/farewell-messages.md) |
| `/member-counter` | [Contador de miembros](../community/member-counter.md) |
| `/logging` | [Registro de auditoría](../moderation/audit-logging.md) |
| `/anti-scam-links`, `/anti-external-links`, `/anti-invites`, `/anti-bad-words`, `/anti-mass-mentions`, `/anti-repeated-text` y `/anti-spam` | [Filtros de mensajes](../moderation/message-filters.md) |
| `/anti-evasion` | [Evasión de silencios](../moderation/mute-evasion.md) |
| `/core roles` | [Rol de silenciados](../moderation/muted-role.md) y [permisos de Filo](filo-permissions.md) |
| `/core moderation` | [Avisos de sanciones](../moderation/dm-notifications.md) |

> Los comandos anteriores `/language`, `/reports`, `/commands` y `/auto-moderation` ahora remiten a `/setup`.

## Moderación {#moderation}

| Comando | Función |
| --- | --- |
| `/warn` y `/unwarn` | Registra o retira una advertencia. |
| `/mute`, `/tempmute` y `/unmute` | Da o quita el rol de silenciados. |
| `/timeout` y `/untimeout` | Aplica o retira un aislamiento de Discord. |
| `/kick` y `/softban` | Expulsa a un miembro, que puede volver a entrar. |
| `/ban`, `/tempban` y `/unban` | Aplica o retira un baneo. |
| `/history` y `/case` | Muestra sanciones anteriores y corrige una razón. |
| `/report` | Envía un reporte a tu equipo de moderación. |

[Sanciones y casos](../moderation/sanctions.md) explica las opciones y los permisos.

## Gestión del servidor {#management}

| Comando | Función |
| --- | --- |
| `/role add` y `/role remove` | Da un rol a un miembro o se lo quita. |
| `/role info` | Muestra los datos de un rol. |
| `/nickname` | Cambia el apodo de un miembro. |
| `/channel messages` | Fija, desfija o purga mensajes. |
| `/channel cooldown` | Establece o restablece el modo pausado, hasta 6 horas. |
| `/channel invite` | Crea una invitación con los límites que elijas. |
| `/channel nsfw` | Activa o desactiva la restricción por edad. |
| `/channel info` y `/server` | Muestra los datos de un canal o del servidor. |
| `/news` | [Sigue un canal de noticias](../community/news.md). |

Para dar un rol, debe estar por debajo de tu rol más alto y del de Filo.

## Comunidad y diversión {#community}

| Para | Comandos |
| --- | --- |
| Conversar | `/poll`, `/say`, `/8ball`, `/joke`, `/love`, `/meme` y `/owoify` |
| Perfiles | `/profile` y `/avatar` |
| Créditos | `/daily`, `/credits` y `/pay` |
| Azar | `/coinflip`, `/random-number` y `/random-color` |
| Anime | `/anime`, `/manga`, `/interaction` y `/reaction` |
| Animales | `/birds`, `/mammals` y `/reptiles` |
| Estadísticas de juegos | `/csgo`, `/fortnite`, `/lol`, `/osu` y `/r6s` |
| Otros juegos | `/minecraft` y `/fortnite-store` |
| Herramientas | `/weather`, `/lyrics`, `/ascii`, `/binary`, `/morse` y `/shorten` |

`/daily` te da entre 100 y 200 créditos cada 24 horas. Añade a un miembro para regalarle la recompensa. `/poll` admite de 2 a 9 respuestas.

## Usa los menús contextuales {#context-menus}

Abre el menú de un miembro o de un mensaje y elige **Aplicaciones**. Puedes moderarlo o reportarlo, fijar un mensaje o abrir un avatar sin escribir ningún comando.

## Gestiona el acceso a los comandos {#access}

Abre `/setup` y elige **Módulos de comunidad → Comandos**. Selecciona la acción para desactivar comandos o categorías y elige entre las opciones de la lista. El selector excluye los comandos de las categorías Core, Configuraciones, Privado y Desarrollador. Para recuperar el acceso, vuelve al módulo y elige la acción para activarlos.

Cuando alguien usa un comando desactivado, Filo explica por qué no se ejecuta:

```discord-message
channel: general
messages:
  - by: User
    command: /meme
    embed:
      color: error
      text: 🔴 El comando **meme** ha sido desactivado por los Administradores del Gremio.
```

> [!TIP]
> Para permitir un comando solo en algunos canales o a algunos roles, usa los ajustes del propio Discord en **Ajustes del servidor → Integraciones → Filo**.

[Configuración de comandos en la wiki de Filo](https://wiki.filobot.xyz/es/modules/commands/disable)
