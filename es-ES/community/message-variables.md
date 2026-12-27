# Variables de los mensajes

Consulta las variables que Filo sustituye por los datos del miembro y del servidor en los mensajes de bienvenida y despedida.

## Cómo funcionan las variables {#how-they-work}

Escribe la variable con sus llaves dobles en cualquier parte del mensaje. Filo la sustituye cuando un miembro entra o sale.

```text
{{@user}}, tienes el número {{server.members}} entre los miembros de {{server.name}}.
```

```discord-message
channel: bienvenida
messages:
  - text: "<@Zed>, tienes el número 1284 entre los miembros de Night Owls."
```

Si el servidor no tiene ese dato, como un banner o una dirección personalizada, Filo deja el hueco vacío. Una variable mal escrita se queda en el mensaje tal como la has puesto.

## Miembro {#member}

| Variable | Qué muestra | Ejemplo |
| --- | --- | --- |
| `{{@user}}` | Mención | `@Zed` |
| `{{user.name}}` | Nombre de usuario | `zed` |
| `{{user.tag}}` | Nombre de usuario con su discriminador, si lo tiene | `zed` |
| `{{user.discriminator}}` | Discriminador | `0` |
| `{{user.id}}` | ID del usuario | `123456789012345678` |
| `{{user.registrationDate}}` | Fecha de creación de la cuenta | `13/05/2021 @ 0:00 (hace 5 años)` |
| `{{user.url}}` | Enlace al perfil | `https://discord.com/users/…` |
| `{{user.avatar}}` | ID del avatar | `a_1b2c3d` |
| `{{user.avatarURL}}` | Enlace al avatar | `https://cdn.discordapp.com/avatars/…` |

> La mayoría de las cuentas de Discord ya no tienen discriminador. En ellas, `{{user.name}}` y `{{user.tag}}` pueden mostrar lo mismo.

## Servidor {#server}

| Variable | Qué muestra | Ejemplo |
| --- | --- | --- |
| `{{server.name}}` o `{{server}}` | Nombre del servidor | `Night Owls` |
| `{{server.id}}` | ID del servidor | `123456789012345678` |
| `{{server.description}}` | Descripción del servidor | `Un lugar para quienes juegan de noche` |
| `{{server.members}}` | Número de miembros con separadores | `12.845` |
| `{{server.memberCount}}` | Número de miembros sin separadores | `12845` |
| `{{@server.owner}}` | Mención del propietario | `@User` |
| `{{server.ownerID}}` | ID de usuario del propietario | `123456789012345678` |
| `{{server.creationDate}}` | Fecha de creación del servidor | `13/05/2021 @ 0:00 (hace 5 años)` |
| `{{server.language}}` | Idioma preferido en Discord | `es-ES` |
| `{{server.vanityURL}}` | Invitación personalizada | `https://discord.gg/…` |
| `{{server.vanityCode}}` | Código de la invitación personalizada | `night-owls` |

> En los servidores con 1000 miembros o más, las dos variables del propietario muestran un aviso de dato protegido en su lugar.

Las fechas usan el formato propio de Discord, así que cada persona las ve en su zona horaria y en su idioma.

## Mejoras y seguridad {#boosts-and-safety}

| Variable | Qué muestra | Ejemplo |
| --- | --- | --- |
| `{{server.premiumTier}}` | Nivel de mejora | `Nivel 1` |
| `{{server.premiumSubscriptions}}` | Mejoras con separadores | `10.240` |
| `{{server.premiumSubscriptionCount}}` | Mejoras sin separadores | `10240` |
| `{{server.verificationLevel}}` | Nivel de verificación | `Medio` |
| `{{server.explicitContentFilter}}` | Filtro de contenido delicado | `Todos los miembros` |
| `{{server.nsfwLevel}}` | Nivel de restricción por edad | `Ninguno` |

## Canales {#channels}

Cada canal tiene una variable que lo menciona y otra que muestra su ID.

| Canal | Mención | ID |
| --- | --- | --- |
| Reglas | `{{server.rulesChannel}}` | `{{server.rulesChannelID}}` |
| Mensajes del sistema | `{{server.systemChannel}}` | `{{server.systemChannelID}}` |
| Novedades de la comunidad | `{{server.publicUpdatesChannel}}` | `{{server.publicUpdatesChannelID}}` |
| Canal de voz inactivo | `{{server.afkChannel}}` | `{{server.afkChannelID}}` |

`{{server.afkTimeout}}` muestra cuántos segundos pasan antes de que Discord mueva a un miembro inactivo.

## Imágenes {#images}

| Imagen | Enlace | ID |
| --- | --- | --- |
| Icono | `{{server.iconURL}}` | `{{server.icon}}` |
| Banner | `{{server.bannerURL}}` | `{{server.banner}}` |
| Fondo de la invitación | `{{server.inviteSplashURL}}` | `{{server.inviteSplash}}` |
| Imagen de Descubrimiento | `{{server.discoverySplashURL}}` | `{{server.discoverySplash}}` |

[Variables en la wiki de Filo](https://wiki.filobot.xyz/es/modules/welcomes/variables)
