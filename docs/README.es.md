<p align="center">
  <img src="logo.png" width="96" alt="Better Redragon logo">
</p>

<h1 align="center">Better Redragon King Pro 4K</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <b>Español</b> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.it.md">Italiano</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.ru.md">Русский</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.zh-Hans.md">简体中文</a>
</p>

<p align="center">
  Una pequeña app de código abierto para Windows que sustituye al software oficial de Redragon para el <b>Redragon K1ng M916 Pro 4K</b>.<br>
  Vive en la bandeja, muestra la batería de un vistazo y abre un panel de control nativo y rápido. Sin relleno, telemetría, servicios ni permisos de administrador.
</p>

<p align="center">
  <a href="https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct"><img src="https://get.microsoft.com/images/es%20dark.svg" width="200" alt="Obtener en Microsoft"></a>
</p>

<p align="center">
  <a href="../../../releases/latest">o descarga el exe de la última versión</a>
</p>

<p align="center">
  <img src="screenshots/i18n/es/overview.png" width="820" alt="Better Redragon">
</p>

## Por qué

El controlador oficial de Redragon es pesado, lento y ralentiza el PC mientras funciona. El ratón guarda todos los ajustes en su **propia memoria**, así que un controlador solo necesita hablar con él de vez en cuando. Eso es justo lo que hace Better Redragon:

| | Software de Redragon | Better Redragon |
|---|---|---|
| Descarga | instalador de más de 100 MB | **un exe de unos 450 KB** |
| Entorno necesario | incluido | ninguno (.NET Framework 4.8 viene con Windows 10/11) |
| Servicios en segundo plano | sí | **ninguno**, un solo proceso en la bandeja |
| Permisos de administrador | sí | **no** |
| CPU en reposo | notable | ~0 % (una lectura HID por minuto) |
| Telemetría / red | ? | **sin telemetría**; la versión de GitHub solo busca actualizaciones en github.com (se puede desactivar) |

## Funciones

- **Indicador de batería en la bandeja.** El nivel se dibuja en vivo en el icono (símbolo o número), con un rayo al cargar y un indicador de suspensión. Un clic abre un panel rápido; doble clic abre la app completa.
- **Se inicia con Windows**, en silencio en la bandeja. Cerrar la ventana (✕) la mantiene activa; *Salir* está en el menú de la bandeja.
- **Avisos de batería baja y carga completa** (umbral configurable).
- **Con cable *y* 2,4 GHz.** Detecta el cable USB-C (`0x3554:0xF54D`) y el receptor 4K (`0x3554:0xF54F`), sigue las conexiones en caliente y prefiere el cable cuando ambos están conectados.
- **Rendimiento:** hasta 8 niveles de DPI (50–26.000 DPI en pasos de 50), nivel activo, tasa de sondeo (125 Hz a 1 kHz con cable, hasta 4 kHz con el receptor) y distancia de lift-off (baja/media/alta).
- **Botones:** reasigna los seis botones (izquierdo, derecho, clic de rueda, dos laterales y el de DPI) a clics, atrás/adelante, ciclo/+/− de DPI o desactivado.
- **Avanzado:** debounce del clic (0–15 ms), Motion Sync, corrección de ángulo, ripple control, modo de alto rendimiento y temporizador de suspensión.
- **Escrituras verificadas.** Cada cambio se vuelve a leer de la memoria del ratón y se avisa si no se aplicó.
- **Recuerda la última lectura de batería**, así la bandeja sigue siendo útil mientras el ratón duerme.
- **10 idiomas.** Sigue el idioma de pantalla de Windows; elige otro arriba en la ventana.
- **Aspecto Fluent de Windows 11, claro y oscuro.** Sigue el modo de Windows por defecto; el interruptor de la parte superior de la ventana cambia entre claro y oscuro.

| Rendimiento | Configuración |
|---|---|
| <img src="screenshots/i18n/es/performance.png" alt="Rendimiento"> | <img src="screenshots/i18n/es/settings.png" alt="Configuración"> |

## Apoyo

Better Redragon es gratis y de código abierto. Si te ha sido útil, puedes [**donar con PayPal**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6). La app también tiene un botón *Donar* en la parte superior de la ventana y en el menú de la bandeja.

## Instalación

**Desde Microsoft Store (recomendado).** [Obtener en Microsoft](https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct). La versión de la Store está firmada por Microsoft, así que Smart App Control y SmartScreen no la bloquean, y se actualiza sola.

**O desde GitHub:**

1. Descarga **`BetterRedragonKing4KPro.exe`** de la [última versión](../../../releases/latest).
2. Ejecútalo. La primera vez se instala **solo para tu usuario** en `%LOCALAPPDATA%\Programs\BetterRedragonKing4KPro`, añade un acceso directo al menú Inicio y una entrada en *Aplicaciones instaladas*, y activa *Iniciar con Windows*.
3. Desinstala el software de Redragon (o al menos quítalo del inicio de Windows) para que no haya dos apps hablando con el ratón a la vez.

**Actualizar:** es automático. Una vez al día la app busca una versión nueva en GitHub, comprueba su SHA-256 y la instala cuando la ventana está cerrada. Se desactiva en *Configuración → Actualizar automáticamente*. Con la versión 1.5.2 o anterior, descarga y ejecuta el exe nuevo una vez.
**Desinstalar:** *Configuración → Aplicaciones → Aplicaciones instaladas → Better Redragon King Pro 4K → Desinstalar*. El ratón conserva todos sus ajustes.

> Windows SmartScreen puede avisar la primera vez porque el exe no está firmado («Más información → Ejecutar de todas formas»).
> El exe lo compila GitHub Actions a partir de este repositorio, y cada versión incluye una suma SHA-256.

## Traducciones

Cada idioma es un archivo de texto en [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang), una línea `clave = texto`, integrado en el exe. Para mejorar una traducción, edita ese archivo y abre un pull request.

Los detalles técnicos (protocolo, estructura del proyecto, compilación) están en el [README en inglés](../README.md#how-it-works).

## Aviso

Proyecto de la comunidad, **sin relación con Redragon ni respaldado por ella**. «Redragon» y «K1ng M916» son marcas de sus propietarios; la imagen del producto solo identifica el dispositivo compatible. Úsalo bajo tu responsabilidad: la app solo escribe los ajustes documentados y verifica cada escritura, pero estás escribiendo en la memoria flash del ratón.

Licencia MIT.
