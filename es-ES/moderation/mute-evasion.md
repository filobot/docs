# Evasión de silencios

Banea a los miembros que abandonen tu servidor mientras están silenciados para librarse de la sanción.

## Activa el módulo {#enable}

```discord
/anti-evasion enable
```

El módulo actúa cuando alguien se va y su última sanción es un silencio, temporal o no, que sigue activo. No revisa los aislamientos, porque Discord los conserva cuando el miembro vuelve.

## Elige el baneo {#action}

De forma predeterminada, Filo aplica un baneo temporal de 24 horas. Puedes elegir otro tiempo, de 1 minuto a 31 días, o un baneo sin fecha de fin.

```discord
/anti-evasion action action: Temporary ban time: 3d
```

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-evasion action
    embed:
      color: main
      text: ✅ Ha establecido la acción **prohibir temporalmente** para el módulo **anti evasión**.
```

Los dos baneos borran los mensajes del miembro de los últimos 7 días. Filo necesita **Banear miembros**.

## Revisa los ajustes {#review}

Ejecuta `/anti-evasion view` para consultar la acción, `/anti-evasion disable` para pausar el módulo y `/anti-evasion reset` para borrar sus ajustes.

> El baneo aparece en el historial del miembro con la razón «El usuario ha abandonado el gremio para evadir una sanción activa».

[Anti Evasión en la wiki de Filo](https://wiki.filobot.xyz/es/modules/anti-evasion)
