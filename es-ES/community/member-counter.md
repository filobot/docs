# Contador de miembros

Muestra cuántos miembros tiene tu servidor en el nombre de un canal de voz o en el apodo de Filo.

## Muestra el número en un canal {#channel}

1. Crea un canal de voz para el contador. Deniega **Conectar** a `@everyone` si no quieres que los miembros entren en él.
2. Concede a Filo **Ver canal**, **Conectar** y **Gestionar canales** en ese canal.
3. Ejecuta `/member-counter enable` y selecciona **Member counter channel** (canal del contador de miembros).
4. Usa `/member-counter channel` para elegir el canal de voz.

El nombre predeterminado es `👥 Members: {{members}}`.

## Cambia el nombre {#name}

Ejecuta `/member-counter name` e incluye `{{members}}` donde deba aparecer el número.

```discord
/member-counter name name: 🦉 Búhos: {{members}}
```

> [!WARN]
> El nombre final no puede superar los 32 caracteres, contando el número. Si es más largo, el módulo se desactiva solo.

## Muestra el número en el apodo de Filo {#nickname}

Ejecuta `/member-counter enable` y selecciona **Member counter nickname** (apodo con el contador de miembros). Después, usa `/member-counter nickname` para escribirlo con `{{members}}`. Discord también limita los apodos a 32 caracteres. Filo necesita **Cambiar apodo**.

## ¿Cuándo cambia el número? {#updates}

Filo actualiza el número cuando un miembro entra o sale, como máximo una vez cada 15 minutos. En un servidor con mucho movimiento, el número puede ir unos minutos por detrás.

Si el canal desaparece o Filo pierde un permiso que necesita, el módulo se desactiva solo. Corrige la causa y vuelve a activarlo. Ejecuta `/member-counter view` para consultar su estado o `/member-counter reset` para borrar los ajustes.

[Contador de miembros en la wiki de Filo](https://wiki.filobot.xyz/es/modules/member-counter)
