# Automoderación

Configura niveles de moderación que apliquen una sanción cuando un miembro cumpla las condiciones que elijas.

## Empieza con los niveles predeterminados {#default-levels}

Filo incluye cuatro niveles basados en las advertencias activas. Revísalos antes de activar el módulo.

| Advertencias activas | Sanción |
| --- | --- |
| 3 | Expulsión |
| 6 | Silencio temporal de 1 hora |
| 9 | Silencio |
| 12 | Baneo temporal de 14 días |

Cuentan tanto las advertencias de tu equipo como las de los [filtros de mensajes](message-filters.md).

> [!IMPORTANT]
> Cuando un nivel actúa, las advertencias que ha contado dejan de contar. Con los niveles predeterminados, se expulsa al miembro en la tercera advertencia y vuelve a empezar de cero, así que los niveles siguientes rara vez se aplican. [Crea niveles que vayan a más](#escalate)

```discord-message
channel: general
messages:
  - embed:
      color: warn
      text: ✅ **[Zed](#)** (123456789012345678) ha sido advertido del gremio.
      fields:
        - name: ID del caso
          value: "#18"
        - name: Razón
          value: El mensaje que has enviado es muy similar a los anteriores.
  - embed:
      color: kick
      text: ✅ **[Zed](#)** (123456789012345678) ha sido expulsado del gremio.
      fields:
        - name: ID del caso
          value: "#19"
        - name: Razón
          value: "Cumplir los requisitos del nivel de Auto Moderación #1."
```

## Abre el módulo {#open}

Ejecuta `/setup`. Elige **Módulos de moderación** y después **Auto Moderación**. Abre la configuración para revisar los niveles existentes.

## Configura un nivel {#level}

Crea un nivel y añade una condición. Para una regla basada en advertencias repetidas, selecciona las sanciones totales del miembro por tipo, elige las advertencias e indica la comparación y el umbral. El menú también ofrece condiciones basadas en los roles del miembro. Selecciona la sanción del nivel y su duración, si la necesita.

Puedes tener hasta 5 niveles con hasta 3 condiciones cada uno. Marca una condición como requerida si el nivel no debe aplicarse nunca sin ella.

| Condición | Ejemplo de uso |
| --- | --- |
| Número de sanciones | Tres advertencias en la última semana |
| Rol | Miembros que no tienen el rol **Verificado** |
| Nombre mostrado, nombre de usuario o apodo | Cuentas que imitan a tu equipo |
| Aceptación de las reglas | Miembros que no han aceptado las reglas |
| Insignias del perfil | Cuentas que Discord marca como spam |

Las sanciones son advertir, expulsar, silenciar, silenciar temporalmente, aislar, banear, banear temporalmente y softban. Filo llama «prohibir» a los baneos en este menú. Una sanción temporal dura entre 1 minuto y 31 días, y un aislamiento, hasta 28 días. Los dos silencios aparecen cuando [configuras el rol de silenciados](muted-role.md).

> [!TIP]
> Usa los nombres solo junto a otra condición. Filo también detecta nombres parecidos, así que un nivel basado únicamente en un nombre puede afectar a un miembro inocente.

## Crea niveles que vayan a más {#escalate}

Haz que cada nivel cuente las sanciones del anterior. La sanción anterior sigue contando aunque dejen de contar las advertencias que la provocaron.

| Nivel | Condición | Sanción |
| --- | --- | --- |
| 1 | 3 advertencias | Silencio temporal de 1 hora |
| 2 | 2 silencios temporales | Expulsión |
| 3 | 2 expulsiones | Baneo temporal de 14 días |

## ¿Cuándo comprueba Filo los niveles? {#checks}

Filo comprueba a un miembro cuando entra, envía o edita un mensaje o recibe una advertencia. Lo hace como máximo una vez cada 60 segundos por persona, así que una sanción puede llegar con su siguiente mensaje y no al momento.

> [!TIP]
> Usa la comparación «mayor o igual que» en lugar de «igual a». Si un miembro recibe varias advertencias en un minuto, la cuenta puede saltarse el número exacto.

## Revisa la regla {#review}

Abre los ajustes del módulo para revisar juntas las condiciones y la sanción. Comprueba qué roles deben quedar exentos y activa el módulo cuando esté listo. Puedes eximir hasta 25 roles.

[Automoderación en la wiki de Filo](https://wiki.filobot.xyz/es/modules/auto-moderation)
