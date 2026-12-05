# Roles y permisos

Da acceso al menú de configuración a tu equipo y comprueba a qué miembros puede moderar Filo.

## ¿Quién puede abrir la configuración? {#setup-access}

El comando `/setup` admite a los miembros que tienen el permiso **Administrador** de Discord o el permiso **ADMINISTRATOR** asignado mediante el sistema de roles de Filo.

## Comprueba el orden de los roles {#role-order}

Abre **Ajustes del servidor → Roles** en Discord. Coloca el rol más alto de Filo por encima de los roles que debe gestionar o moderar. Los miembros cuyos roles estén por encima quedan fuera de su alcance.

## Comprueba el canal de destino {#channel-access}

Revisa los permisos de Filo en el canal donde vaya a trabajar. Una bienvenida de texto necesita **Ver canal** y **Enviar mensajes**. Una bienvenida con embed necesita además **Insertar enlaces**. Para el registro de auditoría, concede **Gestionar webhooks** en el canal de registro.

Para asignar un rol de bienvenida, concede a Filo **Gestionar roles** y elige uno por debajo de su rol más alto. Los roles que gestionan otras integraciones y el rol predeterminado `@everyone` quedan fuera de la selección.

[Permisos del rol de bienvenida en la wiki de Filo](https://wiki.filobot.xyz/es/modules/welcomes/role)
