# Permisos de Filo

Permite que un rol use ciertos comandos de Filo sin darle permisos de Discord que vayan más allá del bot.

## ¿Por qué usarlos? {#why}

Un ayudante con el permiso **Gestionar roles** de Discord puede editar roles a mano. Un ayudante con el permiso **WARN_MEMBERS** de Filo solo puede advertir a miembros a través de Filo, y cada advertencia queda en el historial.

Un miembro puede ejecutar un comando con el permiso de Discord o con el de Filo. Los permisos de Filo añaden acceso y nunca lo quitan.

## Parte de un conjunto preparado {#presets}

Cada conjunto tiene un número que resume sus permisos. Ábrelo en la calculadora para ver o cambiar lo que incluye.

| Rol | Número | Qué permite |
| --- | --- | --- |
| [Ayudante](https://filo.gg/calculator#138753) | `138753` | Advertir, silenciar y quitar el silencio a miembros, borrar mensajes y consultar casos |
| [Moderador en pruebas](https://filo.gg/calculator#163681) | `163681` | Lo anterior y, además, retirar advertencias, expulsar, usar softban y banear durante un tiempo |
| [Moderador](https://filo.gg/calculator#7503859) | `7503859` | Lo anterior y, además, banear sin límite de tiempo, retirar baneos, fijar mensajes, ver el historial y editar sus propios casos |
| [Moderador sénior](https://filo.gg/calculator#16678903) | `16678903` | Lo anterior y, además, apodos, canales, cualquier caso y protección frente a sanciones |
| [Administrador](https://filo.gg/calculator#8) | `8` | Todos los comandos de Filo, incluida la configuración |

> [!WARN]
> El conjunto **Administrador** permite que un rol cambie todos los ajustes de Filo. Dáselo solo a personas a las que confiarías el servidor entero.

## Asigna permisos a un rol {#assign}

Necesitas el permiso **Administrador** de Discord o el permiso **ADMINISTRATOR** de Filo.

1. Abre la [calculadora de permisos](https://filo.gg/calculator) y selecciona lo que debe poder hacer el rol.
2. Copia el número.
3. Ejecuta el comando con el rol y el número.

```discord
/core roles permissions role: @Ayudante permission: 138753
```

```discord-message
channel: staff
messages:
  - by: User
    command: /core roles permissions
    embed:
      color: main
      text: ✅ Has establecido los **[permisos](#)** para el rol **<@&Ayudante>** (345678901234567890).
```

Un número nuevo sustituye al anterior, así que incluye todos los permisos que deba conservar el rol. Puedes configurar hasta 100 roles. El [rol de silenciados](../moderation/muted-role.md) no puede tener permisos.

| Comando | Función |
| --- | --- |
| `/core roles view` | Muestra los roles y sus permisos. |
| `/core roles remove` | Quita a un rol todos sus permisos de Filo. |
| `/core roles reset` | Borra los ajustes de todos los roles, incluido el rol de silenciados. |

## Moderación {#moderation}

| Permiso | Número | Qué permite |
| --- | --- | --- |
| `WARN_MEMBERS` | `4096` | `/warn` |
| `UNWARN_MEMBERS` | `8192` | `/unwarn` |
| `MUTE_MEMBERS` | `512` | `/mute` |
| `TEMPMUTE_MEMBERS` | `1024` | `/tempmute` |
| `UNMUTE_MEMBERS` | `2048` | `/unmute` |
| `TIMEOUT_MEMBERS` | `1073741824` | `/timeout` |
| `KICK_MEMBERS` | `256` | `/kick` |
| `SOFTBAN_MEMBERS` | `64` | `/softban` |
| `TEMPBAN_MEMBERS` | `32` | `/tempban` |
| `BAN_MEMBERS` | `16` | `/ban` |
| `UNBAN_MEMBERS` | `128` | `/unban` |
| `EVADE_SANCTIONS` | `8388608` | Protege de los filtros, la automoderación y los comandos de sanción |

## Casos e historial {#cases}

| Permiso | Número | Qué permite |
| --- | --- | --- |
| `VIEW_HISTORY` | `4194304` | `/history` |
| `VIEW_CASES` | `1` | `/case info` |
| `EDIT_CASES` | `2` | `/case set` en sus propios casos |
| `MANAGE_CASES` | `4` | Consultar y corregir cualquier caso |

## Reportes {#reports}

| Permiso | Número | Qué permite |
| --- | --- | --- |
| `REPORT_MEMBERS` | `16777216` | Reportar miembros |
| `REPORT_MESSAGES` | `33554432` | Reportar mensajes |
| `BYPASS_REPORTS_COOLDOWN` | `67108864` | Enviar reportes sin esperar |
| `APPROVE_REPORTS` | `134217728` | Aprobar reportes |
| `DENY_REPORTS` | `268435456` | Denegar reportes |
| `MANAGE_REPORTS` | `536870912` | Revisar reportes de cualquier forma |

## Gestión del servidor {#management}

| Permiso | Número | Qué permite |
| --- | --- | --- |
| `ADD_ROLES` | `32768` | `/role add` |
| `REMOVE_ROLES` | `65536` | `/role remove` |
| `MANAGE_NICKNAMES` | `262144` | `/nickname` |
| `MANAGE_CHANNELS` | `524288` | `/channel nsfw` |
| `PURGE_MESSAGES` | `131072` | `/channel messages purge` y `/channel cooldown` |
| `PIN_MESSAGES` | `1048576` | `/channel messages pin` |
| `UNPIN_MESSAGES` | `2097152` | `/channel messages unpin` |
| `ADMINISTRATOR` | `8` | Todo lo anterior, el menú de configuración y los ajustes de los módulos |

> Para combinar permisos a mano, suma sus números. Por ejemplo, `4096` y `8192` dan `12288`, que permite a un rol advertir a miembros y retirar advertencias.

[Roles en la wiki de Filo](https://wiki.filobot.xyz/es/modules/guild/role)
