# Builds docs/README.<lang>.md from the texts below. Run: python docs/i18n/make_readmes.py
# The English README.md at the repository root is written by hand; the technical sections stay English-only.
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STORE = "https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct"
LANGS = [("en", "English"), ("de", "Deutsch"), ("es", "Español"), ("fr", "Français"), ("it", "Italiano"),
         ("pt-BR", "Português (Brasil)"), ("ru", "Русский"), ("ja", "日本語"), ("ko", "한국어"), ("zh-Hans", "简体中文")]
BADGE = {"de": "de", "es": "es", "fr": "fr", "it": "it", "pt-BR": "pt-br", "ru": "ru", "ja": "ja", "ko": "ko", "zh-Hans": "zh-cn"}

T = {}

T["de"] = dict(
alt="Bei Microsoft herunterladen",
tagline="Eine kleine Open-Source-App für Windows, die die offizielle Redragon-Software für die <b>Redragon K1ng M916 Pro 4K</b> ersetzt.<br>\n  Sie sitzt im Infobereich, zeigt den Akkustand auf einen Blick und öffnet ein schnelles, natives Bedienfeld. Kein Ballast, keine Telemetrie, keine Dienste, keine Adminrechte.",
orexe="oder die exe aus dem neuesten Release herunterladen",
why_h="Warum", why="Der offizielle Redragon-Treiber ist schwer, langsam und bremst den PC spürbar aus, solange er läuft. Die Maus speichert jede Einstellung im **eigenen Speicher**, ein Treiber muss also nur ab und zu mit ihr sprechen. Genau das macht Better Redragon:",
tbl=["| | Redragon-Software | Better Redragon |","|---|---|---|","| Download | Installer mit über 100 MB | **eine exe mit ca. 450 KB** |","| Benötigte Laufzeit | mitgeliefert | keine (.NET Framework 4.8 ist in Windows 10/11 enthalten) |","| Hintergrunddienste | ja | **keine**, ein Prozess im Infobereich |","| Adminrechte | ja | **nein** |","| CPU im Leerlauf | spürbar | ca. 0 % (ein HID-Lesevorgang pro Minute) |","| Telemetrie / Netzwerk | ? | **keine Telemetrie**; die GitHub-Version sucht nur auf github.com nach Updates (abschaltbar) |"],
feat_h="Funktionen",
feat=["**Akkuanzeige im Infobereich.** Der Akkustand wird live ins Symbol gezeichnet (Symbol oder Zahl), mit Blitz beim Laden und Anzeige im Ruhezustand. Ein Klick öffnet ein kleines Fenster, ein Doppelklick die ganze App.",
"**Startet mit Windows**, still im Infobereich. Schließen (✕) lässt sie weiterlaufen; *Beenden* findest du im Menü des Symbols.",
"**Benachrichtigungen bei niedrigem und vollem Akku** (Schwelle einstellbar).",
"**Kabel *und* 2,4 GHz.** Erkennt das USB-C-Kabel (`0x3554:0xF54D`) und den 4K-Empfänger (`0x3554:0xF54F`), folgt dem An- und Abstecken und bevorzugt das Kabel, wenn beides verbunden ist.",
"**Leistung:** bis zu 8 DPI-Stufen (50–26.000 DPI in 50er-Schritten), aktive Stufe, Abfragerate (125 Hz bis 1 kHz per Kabel, bis 4 kHz mit dem Empfänger) und Lift-off-Distanz (niedrig/mittel/hoch).",
"**Tasten:** alle sechs Tasten (links, rechts, Mausrad, zwei Seitentasten, DPI-Taste) neu belegen: Klicks, zurück/vor, DPI-Wechsel/+/− oder deaktivieren.",
"**Erweitert:** Klick-Entprellung (0–15 ms), Motion Sync, Winkelkorrektur, Ripple Control, Hochleistungsmodus und Ruhezustand-Timer.",
"**Geprüftes Schreiben.** Jede Änderung wird aus dem Flash der Maus zurückgelesen und gemeldet, falls sie nicht übernommen wurde.",
"**Merkt sich den letzten Akkustand**, damit das Symbol auch nützlich bleibt, während die Maus schläft.",
"**10 Sprachen.** Folgt der Anzeigesprache von Windows; eine andere wählst du oben im Fenster.",
"**Windows-11-Fluent-Design, hell und dunkel.** Folgt standardmäßig dem Windows-Modus; der Schalter oben im Fenster wechselt zwischen Hell und Dunkel."],
support_h="Unterstützen", support="Better Redragon ist kostenlos und Open Source. Wenn es dir geholfen hat, kannst du [**mit PayPal spenden**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6). In der App gibt es dafür auch einen *Spenden*-Knopf oben im Fenster und im Menü des Symbols.",
install_h="Installation",
store="**Aus dem Microsoft Store (empfohlen).** [Bei Microsoft herunterladen]({store}). Die Store-Version ist von Microsoft signiert, daher blockieren Smart App Control und SmartScreen sie nicht, und sie aktualisiert sich selbst.",
gh="**Oder von GitHub:**",
steps=["**`BetterRedragonKing4KPro.exe`** aus dem [neuesten Release](../../../releases/latest) herunterladen.",
"Ausführen. Beim ersten Start installiert sie sich **nur für dein Konto** nach `%LOCALAPPDATA%\\Programs\\BetterRedragonKing4KPro`, legt eine Verknüpfung im Startmenü und einen Eintrag unter *Apps & Features* an und aktiviert *Mit Windows starten*.",
"Die Redragon-Software deinstallieren (oder zumindest ihren Autostart abschalten), damit nicht zwei Apps gleichzeitig mit der Maus sprechen."],
update="**Aktualisieren:** passiert automatisch. Einmal am Tag sucht die App auf GitHub nach einer neuen Version, prüft deren SHA-256 und installiert sie, sobald das Fenster geschlossen ist. Abschalten lässt sich das unter *Einstellungen → Automatisch aktualisieren*. Version 1.5.2 und älter: die neue exe einmal selbst herunterladen und ausführen.\n**Deinstallieren:** *Einstellungen → Apps → Installierte Apps → Better Redragon King Pro 4K → Deinstallieren*. Die Maus behält alle Einstellungen.",
note="> Windows SmartScreen kann beim ersten Start der unsignierten exe warnen („Weitere Informationen → Trotzdem ausführen“).\n> Die exe wird von GitHub Actions aus diesem Repository gebaut, und jedes Release enthält eine SHA-256-Prüfsumme.",
tr_h="Übersetzungen", tr="Jede Sprache ist eine einfache Textdatei in [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang), eine Zeile `Schlüssel = Text`, eingebaut in die exe. Um eine Übersetzung zu verbessern, bearbeite diese Datei und öffne einen Pull Request.",
tech="Technische Details (Protokoll, Projektaufbau, Build) stehen im [englischen README](../README.md#how-it-works).",
disc_h="Hinweis", disc="Community-Projekt, **nicht mit Redragon verbunden oder von Redragon unterstützt**. „Redragon“ und „K1ng M916“ sind Marken ihrer Inhaber; das Produktbild dient nur zur Kennzeichnung des unterstützten Geräts. Nutzung auf eigene Gefahr: Die App schreibt nur die dokumentierten Einstellungen und prüft jeden Schreibvorgang, aber du schreibst in den Flash-Speicher deiner Maus.\n\nMIT-Lizenz.",
shots=("Leistung", "Einstellungen"))

T["es"] = dict(
alt="Obtener en Microsoft",
tagline="Una pequeña app de código abierto para Windows que sustituye al software oficial de Redragon para el <b>Redragon K1ng M916 Pro 4K</b>.<br>\n  Vive en la bandeja, muestra la batería de un vistazo y abre un panel de control nativo y rápido. Sin relleno, telemetría, servicios ni permisos de administrador.",
orexe="o descarga el exe de la última versión",
why_h="Por qué", why="El controlador oficial de Redragon es pesado, lento y ralentiza el PC mientras funciona. El ratón guarda todos los ajustes en su **propia memoria**, así que un controlador solo necesita hablar con él de vez en cuando. Eso es justo lo que hace Better Redragon:",
tbl=["| | Software de Redragon | Better Redragon |","|---|---|---|","| Descarga | instalador de más de 100 MB | **un exe de unos 450 KB** |","| Entorno necesario | incluido | ninguno (.NET Framework 4.8 viene con Windows 10/11) |","| Servicios en segundo plano | sí | **ninguno**, un solo proceso en la bandeja |","| Permisos de administrador | sí | **no** |","| CPU en reposo | notable | ~0 % (una lectura HID por minuto) |","| Telemetría / red | ? | **sin telemetría**; la versión de GitHub solo busca actualizaciones en github.com (se puede desactivar) |"],
feat_h="Funciones",
feat=["**Indicador de batería en la bandeja.** El nivel se dibuja en vivo en el icono (símbolo o número), con un rayo al cargar y un indicador de suspensión. Un clic abre un panel rápido; doble clic abre la app completa.",
"**Se inicia con Windows**, en silencio en la bandeja. Cerrar la ventana (✕) la mantiene activa; *Salir* está en el menú de la bandeja.",
"**Avisos de batería baja y carga completa** (umbral configurable).",
"**Con cable *y* 2,4 GHz.** Detecta el cable USB-C (`0x3554:0xF54D`) y el receptor 4K (`0x3554:0xF54F`), sigue las conexiones en caliente y prefiere el cable cuando ambos están conectados.",
"**Rendimiento:** hasta 8 niveles de DPI (50–26.000 DPI en pasos de 50), nivel activo, tasa de sondeo (125 Hz a 1 kHz con cable, hasta 4 kHz con el receptor) y distancia de lift-off (baja/media/alta).",
"**Botones:** reasigna los seis botones (izquierdo, derecho, clic de rueda, dos laterales y el de DPI) a clics, atrás/adelante, ciclo/+/− de DPI o desactivado.",
"**Avanzado:** debounce del clic (0–15 ms), Motion Sync, corrección de ángulo, ripple control, modo de alto rendimiento y temporizador de suspensión.",
"**Escrituras verificadas.** Cada cambio se vuelve a leer de la memoria del ratón y se avisa si no se aplicó.",
"**Recuerda la última lectura de batería**, así la bandeja sigue siendo útil mientras el ratón duerme.",
"**10 idiomas.** Sigue el idioma de pantalla de Windows; elige otro arriba en la ventana.",
"**Aspecto Fluent de Windows 11, claro y oscuro.** Sigue el modo de Windows por defecto; el interruptor de la parte superior de la ventana cambia entre claro y oscuro."],
support_h="Apoyo", support="Better Redragon es gratis y de código abierto. Si te ha sido útil, puedes [**donar con PayPal**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6). La app también tiene un botón *Donar* en la parte superior de la ventana y en el menú de la bandeja.",
install_h="Instalación",
store="**Desde Microsoft Store (recomendado).** [Obtener en Microsoft]({store}). La versión de la Store está firmada por Microsoft, así que Smart App Control y SmartScreen no la bloquean, y se actualiza sola.",
gh="**O desde GitHub:**",
steps=["Descarga **`BetterRedragonKing4KPro.exe`** de la [última versión](../../../releases/latest).",
"Ejecútalo. La primera vez se instala **solo para tu usuario** en `%LOCALAPPDATA%\\Programs\\BetterRedragonKing4KPro`, añade un acceso directo al menú Inicio y una entrada en *Aplicaciones instaladas*, y activa *Iniciar con Windows*.",
"Desinstala el software de Redragon (o al menos quítalo del inicio de Windows) para que no haya dos apps hablando con el ratón a la vez."],
update="**Actualizar:** es automático. Una vez al día la app busca una versión nueva en GitHub, comprueba su SHA-256 y la instala cuando la ventana está cerrada. Se desactiva en *Configuración → Actualizar automáticamente*. Con la versión 1.5.2 o anterior, descarga y ejecuta el exe nuevo una vez.\n**Desinstalar:** *Configuración → Aplicaciones → Aplicaciones instaladas → Better Redragon King Pro 4K → Desinstalar*. El ratón conserva todos sus ajustes.",
note="> Windows SmartScreen puede avisar la primera vez porque el exe no está firmado («Más información → Ejecutar de todas formas»).\n> El exe lo compila GitHub Actions a partir de este repositorio, y cada versión incluye una suma SHA-256.",
tr_h="Traducciones", tr="Cada idioma es un archivo de texto en [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang), una línea `clave = texto`, integrado en el exe. Para mejorar una traducción, edita ese archivo y abre un pull request.",
tech="Los detalles técnicos (protocolo, estructura del proyecto, compilación) están en el [README en inglés](../README.md#how-it-works).",
disc_h="Aviso", disc="Proyecto de la comunidad, **sin relación con Redragon ni respaldado por ella**. «Redragon» y «K1ng M916» son marcas de sus propietarios; la imagen del producto solo identifica el dispositivo compatible. Úsalo bajo tu responsabilidad: la app solo escribe los ajustes documentados y verifica cada escritura, pero estás escribiendo en la memoria flash del ratón.\n\nLicencia MIT.",
shots=("Rendimiento", "Configuración"))

T["fr"] = dict(
alt="Obtenir auprès de Microsoft",
tagline="Une petite app Windows open source qui remplace le logiciel officiel de Redragon pour la <b>Redragon K1ng M916 Pro 4K</b>.<br>\n  Elle se loge dans la zone de notification, affiche la batterie d’un coup d’œil et ouvre un panneau de contrôle natif et rapide. Sans superflu, télémétrie, services ni droits admin.",
orexe="ou téléchargez l’exe de la dernière version",
why_h="Pourquoi", why="Le pilote officiel de Redragon est lourd, lent et ralentit nettement le PC tant qu’il tourne. La souris garde chaque réglage dans sa **propre mémoire**, un pilote n’a donc besoin de lui parler que de temps en temps. C’est exactement ce que fait Better Redragon :",
tbl=["| | Logiciel Redragon | Better Redragon |","|---|---|---|","| Téléchargement | installeur de plus de 100 Mo | **un exe d’environ 450 Ko** |","| Environnement requis | fourni | aucun (.NET Framework 4.8 est inclus dans Windows 10/11) |","| Services en arrière-plan | oui | **aucun**, un seul processus dans la zone de notification |","| Droits admin | oui | **non** |","| CPU au repos | notable | ~0 % (une lecture HID par minute) |","| Télémétrie / réseau | ? | **aucune télémétrie** ; la version GitHub cherche seulement les mises à jour sur github.com (désactivable) |"],
feat_h="Fonctions",
feat=["**Indicateur de batterie dans la zone de notification.** Le niveau est dessiné en direct dans l’icône (symbole ou nombre), avec un éclair en charge et un indicateur de veille. Un clic ouvre un petit panneau ; un double-clic ouvre l’app complète.",
"**Se lance avec Windows**, discrètement. Fermer la fenêtre (✕) la laisse tourner ; *Quitter* se trouve dans le menu de l’icône.",
"**Notifications de batterie faible et de charge complète** (seuil réglable).",
"**Filaire *et* 2,4 GHz.** Détecte le câble USB-C (`0x3554:0xF54D`) et le récepteur 4K (`0x3554:0xF54F`), suit les branchements à chaud et privilégie le câble quand les deux sont connectés.",
"**Performances :** jusqu’à 8 paliers DPI (50–26 000 DPI par pas de 50), palier actif, taux de polling (125 Hz à 1 kHz en filaire, jusqu’à 4 kHz avec le récepteur) et distance de lift-off (basse/moyenne/haute).",
"**Boutons :** réassignez les six boutons (gauche, droit, clic molette, deux latéraux, bouton DPI) à des clics, précédent/suivant, cycle/+/− DPI ou désactivé.",
"**Avancé :** anti-rebond des clics (0–15 ms), Motion Sync, correction d’angle, ripple control, mode haute performance et délai de mise en veille.",
"**Écritures vérifiées.** Chaque modification est relue depuis la mémoire de la souris, avec un message si elle n’a pas été prise en compte.",
"**Mémorise la dernière valeur de batterie**, pour que l’icône reste utile pendant que la souris dort.",
"**10 langues.** Suit la langue d’affichage de Windows ; choisissez-en une autre en haut de la fenêtre.",
"**Style Fluent de Windows 11, clair et sombre.** Suit le mode de Windows par défaut ; l’interrupteur en haut de la fenêtre passe de clair à sombre."],
support_h="Soutien", support="Better Redragon est gratuit et open source. S’il vous a été utile, vous pouvez [**faire un don via PayPal**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6). L’app propose aussi un bouton *Faire un don* en haut de la fenêtre et dans le menu de l’icône.",
install_h="Installation",
store="**Depuis le Microsoft Store (recommandé).** [Obtenir auprès de Microsoft]({store}). La version du Store est signée par Microsoft : Smart App Control et SmartScreen ne la bloquent pas, et elle se met à jour toute seule.",
gh="**Ou depuis GitHub :**",
steps=["Téléchargez **`BetterRedragonKing4KPro.exe`** depuis la [dernière version](../../../releases/latest).",
"Lancez-le. Au premier lancement, il s’installe **pour votre compte uniquement** dans `%LOCALAPPDATA%\\Programs\\BetterRedragonKing4KPro`, ajoute un raccourci au menu Démarrer et une entrée dans *Applications installées*, et active *Lancer avec Windows*.",
"Désinstallez le logiciel Redragon (ou retirez-le au moins du démarrage) pour éviter que deux apps parlent à la souris en même temps."],
update="**Mettre à jour :** c’est automatique. Une fois par jour, l’app cherche une nouvelle version sur GitHub, vérifie son SHA-256 et l’installe quand la fenêtre est fermée. Pour désactiver : *Paramètres → Mettre à jour automatiquement*. Avec la version 1.5.2 ou antérieure, téléchargez et lancez le nouvel exe une fois.\n**Désinstaller :** *Paramètres → Applications → Applications installées → Better Redragon King Pro 4K → Désinstaller*. La souris conserve tous ses réglages.",
note="> Windows SmartScreen peut afficher un avertissement au premier lancement de l’exe non signé (« Informations complémentaires → Exécuter quand même »).\n> L’exe est compilé par GitHub Actions à partir de ce dépôt, et chaque version fournit une somme SHA-256.",
tr_h="Traductions", tr="Chaque langue est un fichier texte dans [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang), une ligne `clé = texte`, intégré à l’exe. Pour corriger une traduction, modifiez ce fichier et ouvrez une pull request.",
tech="Les détails techniques (protocole, structure du projet, compilation) se trouvent dans le [README en anglais](../README.md#how-it-works).",
disc_h="Avertissement", disc="Projet communautaire, **non affilié à Redragon ni approuvé par Redragon**. « Redragon » et « K1ng M916 » sont des marques de leurs propriétaires ; l’image du produit sert uniquement à identifier l’appareil pris en charge. Utilisation à vos risques : l’app n’écrit que les réglages documentés et vérifie chaque écriture, mais vous écrivez dans la mémoire flash de votre souris.\n\nLicence MIT.",
shots=("Performances", "Paramètres"))

T["it"] = dict(
alt="Ottienilo da Microsoft",
tagline="Una piccola app open source per Windows che sostituisce il software ufficiale Redragon per il <b>Redragon K1ng M916 Pro 4K</b>.<br>\n  Sta nell’area di notifica, mostra la batteria a colpo d’occhio e apre un pannello di controllo nativo e veloce. Niente zavorra, telemetria, servizi o diritti di amministratore.",
orexe="oppure scarica l’exe dall’ultima release",
why_h="Perché", why="Il driver ufficiale Redragon è pesante, lento e rallenta il PC finché è in esecuzione. Il mouse conserva ogni impostazione nella **propria memoria**, quindi un driver deve parlarci solo ogni tanto. È proprio quello che fa Better Redragon:",
tbl=["| | Software Redragon | Better Redragon |","|---|---|---|","| Download | installer da oltre 100 MB | **un exe da circa 450 KB** |","| Runtime richiesto | incluso | nessuno (.NET Framework 4.8 è incluso in Windows 10/11) |","| Servizi in background | sì | **nessuno**, un solo processo nell’area di notifica |","| Diritti di amministratore | sì | **no** |","| CPU a riposo | evidente | ~0% (una lettura HID al minuto) |","| Telemetria / rete | ? | **nessuna telemetria**; la versione GitHub cerca solo aggiornamenti su github.com (disattivabile) |"],
feat_h="Funzioni",
feat=["**Indicatore di batteria nell’area di notifica.** Il livello viene disegnato in tempo reale nell’icona (simbolo o numero), con un fulmine in carica e un indicatore di sospensione. Un clic apre un pannello rapido; doppio clic apre l’app completa.",
"**Si avvia con Windows**, in silenzio. Chiudere la finestra (✕) la lascia attiva; *Esci* si trova nel menu dell’icona.",
"**Notifiche di batteria scarica e carica completa** (soglia regolabile).",
"**Cavo *e* 2,4 GHz.** Rileva il cavo USB-C (`0x3554:0xF54D`) e il ricevitore 4K (`0x3554:0xF54F`), segue i collegamenti a caldo e preferisce il cavo quando sono collegati entrambi.",
"**Prestazioni:** fino a 8 livelli DPI (50–26.000 DPI a passi di 50), livello attivo, polling rate (da 125 Hz a 1 kHz via cavo, fino a 4 kHz con il ricevitore) e distanza di lift-off (bassa/media/alta).",
"**Pulsanti:** riassegna tutti e sei i pulsanti (sinistro, destro, clic rotella, due laterali, pulsante DPI) a clic, indietro/avanti, ciclo/+/− DPI o disattivato.",
"**Avanzate:** debounce del clic (0–15 ms), Motion Sync, correzione angolo, ripple control, modalità alte prestazioni e timer di sospensione.",
"**Scritture verificate.** Ogni modifica viene riletta dalla memoria del mouse e segnalata se non è stata applicata.",
"**Ricorda l’ultima lettura della batteria**, così l’icona resta utile mentre il mouse dorme.",
"**10 lingue.** Segue la lingua di visualizzazione di Windows; scegline un’altra in alto nella finestra.",
"**Aspetto Fluent di Windows 11, chiaro e scuro.** Segue la modalità di Windows; l’interruttore in alto nella finestra passa da chiaro a scuro."],
support_h="Supporto", support="Better Redragon è gratuito e open source. Se ti è stato utile, puoi [**donare con PayPal**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6). L’app ha anche un pulsante *Dona* in alto nella finestra e nel menu dell’icona.",
install_h="Installazione",
store="**Dal Microsoft Store (consigliato).** [Ottienilo da Microsoft]({store}). La versione dello Store è firmata da Microsoft, quindi Smart App Control e SmartScreen non la bloccano, e si aggiorna da sola.",
gh="**Oppure da GitHub:**",
steps=["Scarica **`BetterRedragonKing4KPro.exe`** dall’[ultima release](../../../releases/latest).",
"Avvialo. Al primo avvio si installa **solo per il tuo account** in `%LOCALAPPDATA%\\Programs\\BetterRedragonKing4KPro`, aggiunge un collegamento al menu Start e una voce in *App installate*, e attiva *Avvia con Windows*.",
"Disinstalla il software Redragon (o almeno toglilo dall’avvio di Windows), così non ci sono due app che parlano con il mouse insieme."],
update="**Aggiornare:** è automatico. Una volta al giorno l’app cerca una nuova versione su GitHub, ne verifica lo SHA-256 e la installa quando la finestra è chiusa. Si disattiva in *Impostazioni → Aggiorna automaticamente*. Con la versione 1.5.2 o precedente, scarica ed esegui il nuovo exe una volta.\n**Disinstallare:** *Impostazioni → App → App installate → Better Redragon King Pro 4K → Disinstalla*. Il mouse conserva tutte le impostazioni.",
note="> Al primo avvio Windows SmartScreen può mostrare un avviso perché l’exe non è firmato («Altre informazioni → Esegui comunque»).\n> L’exe è compilato da GitHub Actions a partire da questo repository, e ogni release include un checksum SHA-256.",
tr_h="Traduzioni", tr="Ogni lingua è un file di testo in [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang), una riga `chiave = testo`, incluso nell’exe. Per correggere una traduzione, modifica quel file e apri una pull request.",
tech="I dettagli tecnici (protocollo, struttura del progetto, build) sono nel [README in inglese](../README.md#how-it-works).",
disc_h="Avvertenza", disc="Progetto della community, **non affiliato né approvato da Redragon**. «Redragon» e «K1ng M916» sono marchi dei rispettivi proprietari; l’immagine del prodotto serve solo a identificare il dispositivo supportato. Uso a tuo rischio: l’app scrive solo le impostazioni documentate e verifica ogni scrittura, ma stai scrivendo nella memoria flash del mouse.\n\nLicenza MIT.",
shots=("Prestazioni", "Impostazioni"))

T["pt-BR"] = dict(
alt="Baixe na Microsoft",
tagline="Um app pequeno e de código aberto para Windows que substitui o software oficial da Redragon para o <b>Redragon K1ng M916 Pro 4K</b>.<br>\n  Ele fica na bandeja, mostra a bateria num relance e abre um painel de controle nativo e rápido. Sem peso extra, telemetria, serviços ou permissão de administrador.",
orexe="ou baixe o exe da versão mais recente",
why_h="Por quê", why="O driver oficial da Redragon é pesado, lento e deixa o PC visivelmente mais lento enquanto roda. O mouse guarda cada configuração na **própria memória**, então um driver só precisa conversar com ele de vez em quando. É exatamente isso que o Better Redragon faz:",
tbl=["| | Software da Redragon | Better Redragon |","|---|---|---|","| Download | instalador de mais de 100 MB | **um exe de cerca de 450 KB** |","| Runtime necessário | incluso | nenhum (.NET Framework 4.8 já vem no Windows 10/11) |","| Serviços em segundo plano | sim | **nenhum**, um único processo na bandeja |","| Permissão de administrador | sim | **não** |","| CPU ocioso | perceptível | ~0% (uma leitura HID por minuto) |","| Telemetria / rede | ? | **sem telemetria**; a versão do GitHub só procura atualizações no github.com (dá para desligar) |"],
feat_h="Recursos",
feat=["**Bateria na bandeja.** O nível é desenhado ao vivo no ícone (símbolo ou número), com um raio quando carrega e um indicador de suspensão. Um clique abre um painel rápido; dois cliques abrem o app completo.",
"**Inicia com o Windows**, discretamente na bandeja. Fechar a janela (✕) mantém o app rodando; *Sair* fica no menu da bandeja.",
"**Avisos de bateria fraca e carga completa** (limite configurável).",
"**Com fio *e* 2,4 GHz.** Detecta o cabo USB-C (`0x3554:0xF54D`) e o receptor 4K (`0x3554:0xF54F`), acompanha quando você conecta ou desconecta e prefere o cabo quando os dois estão ligados.",
"**Desempenho:** até 8 estágios de DPI (50–26.000 DPI em passos de 50), estágio ativo, taxa de polling (125 Hz a 1 kHz no cabo, até 4 kHz no receptor) e distância de lift-off (baixa/média/alta).",
"**Botões:** remapeie os seis botões (esquerdo, direito, clique da roda, dois laterais e o de DPI) para cliques, voltar/avançar, ciclo/+/− de DPI ou desativado.",
"**Avançado:** debounce do clique (0–15 ms), Motion Sync, correção de ângulo, ripple control, modo de alto desempenho e tempo de suspensão.",
"**Gravações verificadas.** Cada mudança é lida de volta da memória do mouse e você é avisado se ela não pegou.",
"**Lembra a última leitura da bateria**, então a bandeja continua útil enquanto o mouse dorme.",
"**10 idiomas.** Segue o idioma de exibição do Windows; escolha outro no topo da janela.",
"**Visual Fluent do Windows 11, claro e escuro.** Segue o modo do Windows por padrão; o botão no topo da janela alterna entre claro e escuro."],
support_h="Apoio", support="O Better Redragon é gratuito e de código aberto. Se ele te ajudou, você pode [**doar pelo PayPal**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6). O app também tem um botão *Doar* no topo da janela e no menu da bandeja.",
install_h="Instalação",
store="**Pela Microsoft Store (recomendado).** [Baixe na Microsoft]({store}). A versão da Store é assinada pela Microsoft, então o Controle Inteligente de Aplicativos e o SmartScreen não bloqueiam, e ela se atualiza sozinha.",
gh="**Ou pelo GitHub:**",
steps=["Baixe o **`BetterRedragonKing4KPro.exe`** da [versão mais recente](../../../releases/latest).",
"Execute. Na primeira vez ele se instala **só para o seu usuário** em `%LOCALAPPDATA%\\Programs\\BetterRedragonKing4KPro`, cria um atalho no menu Iniciar e uma entrada em *Aplicativos instalados*, e liga *Iniciar com o Windows*.",
"Desinstale o software da Redragon (ou pelo menos tire ele da inicialização), para que dois apps não falem com o mouse ao mesmo tempo."],
update="**Atualizar:** é automático. Uma vez por dia o app procura uma versão nova no GitHub, confere o SHA-256 e instala quando a janela está fechada. Para desligar: *Configurações → Atualizar automaticamente*. Na versão 1.5.2 ou anterior, baixe e execute o exe novo uma vez.\n**Desinstalar:** *Configurações → Aplicativos → Aplicativos instalados → Better Redragon King Pro 4K → Desinstalar*. O mouse mantém todas as configurações.",
note="> Na primeira vez o Windows SmartScreen pode avisar porque o exe não é assinado (\"Mais informações → Executar assim mesmo\").\n> O exe é compilado pelo GitHub Actions a partir deste repositório, e cada versão traz um checksum SHA-256.",
tr_h="Traduções", tr="Cada idioma é um arquivo de texto em [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang), uma linha `chave = texto`, embutido no exe. Para corrigir uma tradução, edite esse arquivo e abra um pull request.",
tech="Os detalhes técnicos (protocolo, estrutura do projeto, compilação) estão no [README em inglês](../README.md#how-it-works).",
disc_h="Aviso", disc="Projeto da comunidade, **sem vínculo nem endosso da Redragon**. \"Redragon\" e \"K1ng M916\" são marcas dos seus donos; a imagem do produto só identifica o aparelho suportado. Use por sua conta e risco: o app só grava as configurações documentadas e confere cada gravação, mas você está gravando na memória flash do seu mouse.\n\nLicença MIT.",
shots=("Desempenho", "Configurações"))

T["ru"] = dict(
alt="Скачать в Microsoft Store",
tagline="Маленькое приложение для Windows с открытым кодом, которое заменяет официальную программу Redragon для мыши <b>Redragon K1ng M916 Pro 4K</b>.<br>\n  Оно живёт в трее, показывает заряд с одного взгляда и открывает быструю нативную панель управления. Без лишнего, без телеметрии, служб и прав администратора.",
orexe="или скачайте exe из последнего релиза",
why_h="Зачем", why="Официальный драйвер Redragon тяжёлый, медленный и заметно тормозит ПК, пока работает. Мышь хранит все настройки в **собственной памяти**, поэтому драйверу нужно общаться с ней лишь изредка. Именно так и работает Better Redragon:",
tbl=["| | Программа Redragon | Better Redragon |","|---|---|---|","| Загрузка | установщик больше 100 МБ | **один exe около 450 КБ** |","| Нужная среда | в комплекте | не нужна (.NET Framework 4.8 есть в Windows 10/11) |","| Фоновые службы | да | **нет**, один процесс в трее |","| Права администратора | да | **нет** |","| Нагрузка в простое | заметная | ~0% (одно чтение HID в минуту) |","| Телеметрия / сеть | ? | **без телеметрии**; версия с GitHub только проверяет обновления на github.com (можно отключить) |"],
feat_h="Возможности",
feat=["**Заряд в трее.** Уровень заряда рисуется прямо на значке (символ или число), с молнией при зарядке и индикатором сна. Щелчок открывает небольшое окно, двойной щелчок открывает приложение целиком.",
"**Запуск вместе с Windows**, тихо в трее. Закрытие окна (✕) оставляет приложение работать; *Выйти* есть в меню значка.",
"**Уведомления о низком и полном заряде** (порог настраивается).",
"**Кабель *и* 2,4 ГГц.** Находит кабель USB-C (`0x3554:0xF54D`) и приёмник 4K (`0x3554:0xF54F`), следит за подключением и отключением и выбирает кабель, если подключено и то и другое.",
"**Производительность:** до 8 уровней DPI (50–26 000 DPI с шагом 50), активный уровень, частота опроса (125 Гц – 1 кГц по кабелю, до 4 кГц через приёмник) и дистанция отрыва (низкая/средняя/высокая).",
"**Кнопки:** переназначение всех шести кнопок (левая, правая, нажатие колеса, две боковые, кнопка DPI) на клики, назад/вперёд, цикл/+/− DPI или отключение.",
"**Дополнительно:** подавление дребезга (0–15 мс), Motion Sync, выравнивание углов, ripple control, режим высокой производительности и таймер сна.",
"**Проверка записи.** Каждое изменение считывается обратно из памяти мыши, и вы узнаете, если оно не применилось.",
"**Помнит последнее значение заряда**, поэтому значок в трее полезен, даже пока мышь спит.",
"**10 языков.** Следует языку интерфейса Windows; другой можно выбрать вверху окна.",
"**Оформление Fluent из Windows 11, светлое и тёмное.** По умолчанию следует режиму Windows; переключатель вверху окна меняет светлую и тёмную тему."],
support_h="Поддержка", support="Better Redragon бесплатный и с открытым кодом. Если он вам помог, можно [**пожертвовать через PayPal**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6). В приложении есть кнопка *Поддержать* вверху окна и в меню значка.",
install_h="Установка",
store="**Из Microsoft Store (рекомендуется).** [Скачать в Microsoft Store]({store}). Версия из Store подписана Microsoft, поэтому Smart App Control и SmartScreen её не блокируют, и она обновляется сама.",
gh="**Или с GitHub:**",
steps=["Скачайте **`BetterRedragonKing4KPro.exe`** из [последнего релиза](../../../releases/latest).",
"Запустите. При первом запуске он устанавливается **только для вашей учётной записи** в `%LOCALAPPDATA%\\Programs\\BetterRedragonKing4KPro`, добавляет ярлык в меню «Пуск» и запись в *Установленные приложения* и включает *Запускать вместе с Windows*.",
"Удалите программу Redragon (или хотя бы уберите её из автозагрузки), чтобы с мышью не общались два приложения сразу."],
update="**Обновление:** происходит автоматически. Раз в день программа ищет новую версию на GitHub, проверяет её SHA-256 и устанавливает, когда окно закрыто. Отключить: *Настройки → Обновлять автоматически*. Если у вас версия 1.5.2 или старше, один раз скачайте и запустите новый exe.\n**Удаление:** *Параметры → Приложения → Установленные приложения → Better Redragon King Pro 4K → Удалить*. Все настройки остаются в мыши.",
note="> При первом запуске неподписанного exe Windows SmartScreen может показать предупреждение («Подробнее → Выполнить в любом случае»).\n> exe собирается GitHub Actions из этого репозитория, и к каждому релизу прилагается контрольная сумма SHA-256.",
tr_h="Переводы", tr="Каждый язык — это текстовый файл в [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang), по строке `ключ = текст`, встроенный в exe. Чтобы исправить перевод, отредактируйте файл и откройте pull request.",
tech="Технические подробности (протокол, структура проекта, сборка) — в [README на английском](../README.md#how-it-works).",
disc_h="Отказ от ответственности", disc="Проект сообщества, **не связан с Redragon и не одобрен ею**. «Redragon» и «K1ng M916» — товарные знаки их владельцев; изображение продукта нужно только для обозначения поддерживаемого устройства. Используйте на свой риск: приложение записывает только документированные настройки и проверяет каждую запись, но вы пишете во флеш-память мыши.\n\nЛицензия MIT.",
shots=("Производительность", "Настройки"))

T["ja"] = dict(
alt="Microsoft から入手",
tagline="<b>Redragon K1ng M916 Pro 4K</b> 用の公式 Redragon ソフトウェアを置き換える、小さなオープンソースの Windows アプリです。<br>\n  通知領域に常駐してバッテリー残量をひと目で表示し、高速なネイティブのコントロールパネルを開きます。余計な機能、テレメトリ、サービス、管理者権限はありません。",
orexe="または最新リリースから exe をダウンロード",
why_h="なぜ作ったか", why="公式の Redragon ドライバーは重くて遅く、動いている間は PC が目に見えて重くなります。マウスはすべての設定を**本体のメモリ**に保存しているので、ドライバーはときどき通信するだけで十分です。Better Redragon はまさにそれだけを行います。",
tbl=["| | Redragon ソフトウェア | Better Redragon |","|---|---|---|","| ダウンロード | 100 MB 超のインストーラー | **約 450 KB の exe 1 つ** |","| 必要なランタイム | 同梱 | 不要（.NET Framework 4.8 は Windows 10/11 に標準搭載） |","| バックグラウンドサービス | あり | **なし**、通知領域のプロセス 1 つだけ |","| 管理者権限 | 必要 | **不要** |","| アイドル時の CPU | 目立つ | 約 0%（1 分に 1 回の HID 読み取り） |","| テレメトリ / 通信 | ? | **テレメトリなし**。GitHub 版は github.com で更新を確認するだけです（オフにできます） |"],
feat_h="機能",
feat=["**通知領域のバッテリー表示。** 残量をアイコンにリアルタイムで描画し（記号または数値）、充電中は稲妻、スリープ中は専用の表示になります。クリックで小さなパネル、ダブルクリックでアプリ全体が開きます。",
"**Windows と同時に起動**し、通知領域で静かに動きます。ウィンドウを閉じても（✕）実行は続き、*終了*は通知領域のメニューにあります。",
"**バッテリー低下と充電完了の通知**（しきい値は変更可能）。",
"**有線と 2.4 GHz の両方に対応。** USB-C ケーブル（`0x3554:0xF54D`）と 4K レシーバー（`0x3554:0xF54F`）を検出し、抜き差しに追従します。両方つながっているときはケーブルを優先します。",
"**パフォーマンス:** 最大 8 段階の DPI ステージ（50–26,000 DPI、50 刻み）、使用中のステージ、ポーリングレート（有線で 125 Hz–1 kHz、レシーバーで最大 4 kHz）、リフトオフ距離（低/中/高）。",
"**ボタン:** 6 つのボタン（左、右、ホイールクリック、サイド 2 つ、DPI ボタン）すべてを、クリック、戻る/進む、DPI 切り替え/+/−、無効に割り当てられます。",
"**詳細設定:** クリックのデバウンス（0–15 ms）、Motion Sync、直線補正、リップルコントロール、高性能モード、スリープタイマー。",
"**書き込みを確認。** 変更のたびにマウスのフラッシュから読み戻し、反映されなかった場合は知らせます。",
"**前回のバッテリー残量を記憶**するので、マウスがスリープ中でも通知領域の表示が役に立ちます。",
"**10 言語に対応。** Windows の表示言語に従います。ウィンドウ上部で別の言語も選べます。",
"**Windows 11 の Fluent デザイン、ライトとダーク。** 既定では Windows のモードに従い、ウィンドウ上部のスイッチでライトとダークを切り替えられます。"],
support_h="支援", support="Better Redragon は無料のオープンソースです。役に立ったら [**PayPal で寄付**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6) できます。アプリのウィンドウ上部と通知領域のメニューにも *寄付* ボタンがあります。",
install_h="インストール",
store="**Microsoft Store から（おすすめ）。** [Microsoft から入手]({store})。Store 版は Microsoft が署名しているため、スマート アプリ コントロールや SmartScreen にブロックされず、自動で更新されます。",
gh="**または GitHub から:**",
steps=["[最新リリース](../../../releases/latest) から **`BetterRedragonKing4KPro.exe`** をダウンロードします。",
"実行します。初回起動時に **自分のアカウントだけに** `%LOCALAPPDATA%\\Programs\\BetterRedragonKing4KPro` へインストールされ、スタートメニューのショートカットと *インストールされているアプリ* の項目を追加し、*Windows と同時に起動* をオンにします。",
"2 つのアプリが同時にマウスと通信しないよう、Redragon のソフトウェアはアンインストールしてください（少なくともスタートアップから外してください）。"],
update="**更新：** 自動です。1 日 1 回 GitHub で新しいバージョンを確認し、SHA-256 を検証して、ウィンドウが閉じているときにインストールします。*設定 → 自動的に更新* でオフにできます。1.5.2 以前の場合は、新しい exe を一度ダウンロードして実行してください。\n**アンインストール:** *設定 → アプリ → インストールされているアプリ → Better Redragon King Pro 4K → アンインストール*。マウスの設定はすべて残ります。",
note="> 署名のない exe を初めて実行すると、Windows SmartScreen が警告することがあります（「詳細情報 → 実行」）。\n> exe はこのリポジトリから GitHub Actions でビルドされ、各リリースには SHA-256 チェックサムが付いています。",
tr_h="翻訳", tr="各言語は [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang) にあるテキストファイルで、1 行に `キー = テキスト` を書き、exe に組み込まれます。翻訳を直すには、そのファイルを編集して pull request を送ってください。",
tech="技術的な詳細（プロトコル、プロジェクト構成、ビルド方法）は [英語の README](../README.md#how-it-works) にあります。",
disc_h="免責事項", disc="コミュニティによるプロジェクトで、**Redragon とは無関係であり、Redragon の承認も受けていません**。「Redragon」と「K1ng M916」は各権利者の商標です。製品画像は対応機種を示すためだけに使っています。自己責任でお使いください。アプリは文書化された設定だけを書き込み、毎回確認しますが、マウスのフラッシュメモリへの書き込みであることに変わりはありません。\n\nMIT ライセンス。",
shots=("パフォーマンス", "設定"))

T["ko"] = dict(
alt="Microsoft에서 다운로드",
tagline="<b>Redragon K1ng M916 Pro 4K</b>용 공식 Redragon 소프트웨어를 대신하는 작은 오픈 소스 Windows 앱입니다.<br>\n  트레이에 머물며 배터리를 한눈에 보여 주고, 빠른 네이티브 제어판을 엽니다. 군더더기, 원격 분석, 서비스, 관리자 권한이 없습니다.",
orexe="또는 최신 릴리스에서 exe 다운로드",
why_h="만든 이유", why="공식 Redragon 드라이버는 무겁고 느리며, 실행되는 동안 PC를 눈에 띄게 느리게 만듭니다. 마우스는 모든 설정을 **자체 메모리**에 저장하므로 드라이버는 가끔씩만 통신하면 됩니다. Better Redragon이 하는 일이 바로 그것입니다.",
tbl=["| | Redragon 소프트웨어 | Better Redragon |","|---|---|---|","| 다운로드 | 100 MB 이상의 설치 프로그램 | **약 450 KB exe 하나** |","| 필요한 런타임 | 포함 | 없음 (.NET Framework 4.8은 Windows 10/11에 기본 포함) |","| 백그라운드 서비스 | 있음 | **없음**, 트레이 프로세스 하나 |","| 관리자 권한 | 필요 | **불필요** |","| 유휴 시 CPU | 눈에 띔 | 약 0% (1분에 한 번 HID 읽기) |","| 원격 분석 / 네트워크 | ? | **원격 분석 없음**. GitHub 버전은 github.com에서 업데이트만 확인합니다(끌 수 있음) |"],
feat_h="기능",
feat=["**트레이 배터리 표시.** 배터리 잔량을 아이콘에 실시간으로 그립니다(기호 또는 숫자). 충전 중에는 번개, 절전 중에는 별도 표시가 나옵니다. 클릭하면 작은 창, 두 번 클릭하면 전체 앱이 열립니다.",
"**Windows 시작 시 실행**되어 트레이에서 조용히 동작합니다. 창을 닫아도(✕) 계속 실행되며, *종료*는 트레이 메뉴에 있습니다.",
"**배터리 부족 및 충전 완료 알림** (기준값 설정 가능).",
"**유선과 2.4 GHz 모두 지원.** USB-C 케이블(`0x3554:0xF54D`)과 4K 리시버(`0x3554:0xF54F`)를 감지하고, 연결과 분리를 따라가며, 둘 다 연결되면 케이블을 우선합니다.",
"**성능:** 최대 8단계 DPI(50–26,000 DPI, 50 단위), 사용 중인 단계, 폴링 레이트(유선 125 Hz–1 kHz, 리시버 최대 4 kHz), 리프트오프 거리(낮음/중간/높음).",
"**버튼:** 여섯 개 버튼(왼쪽, 오른쪽, 휠 클릭, 측면 두 개, DPI 버튼)을 클릭, 뒤로/앞으로, DPI 순환/+/−, 사용 안 함으로 재지정합니다.",
"**고급:** 클릭 디바운스(0–15 ms), Motion Sync, 직선 보정, 리플 컨트롤, 고성능 모드, 절전 타이머.",
"**쓰기 확인.** 변경할 때마다 마우스 플래시에서 다시 읽어 확인하고, 적용되지 않으면 알려 줍니다.",
"**마지막 배터리 값을 기억**하므로 마우스가 절전 중일 때도 트레이 표시가 쓸모 있습니다.",
"**10개 언어 지원.** Windows 표시 언어를 따르며, 창 위쪽에서 다른 언어를 고를 수 있습니다.",
"**Windows 11 Fluent 디자인, 라이트와 다크.** 기본으로 Windows 모드를 따르며, 창 위쪽의 스위치로 라이트와 다크를 전환합니다."],
support_h="후원", support="Better Redragon은 무료 오픈 소스입니다. 도움이 되었다면 [**PayPal로 후원**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6)할 수 있습니다. 앱 창 위쪽과 트레이 메뉴에도 *후원* 버튼이 있습니다.",
install_h="설치",
store="**Microsoft Store에서 (권장).** [Microsoft에서 다운로드]({store}). Store 버전은 Microsoft가 서명하므로 스마트 앱 컨트롤과 SmartScreen이 차단하지 않으며, 자동으로 업데이트됩니다.",
gh="**또는 GitHub에서:**",
steps=["[최신 릴리스](../../../releases/latest)에서 **`BetterRedragonKing4KPro.exe`**를 다운로드합니다.",
"실행합니다. 처음 실행하면 **내 계정에만** `%LOCALAPPDATA%\\Programs\\BetterRedragonKing4KPro`에 설치되고, 시작 메뉴 바로 가기와 *설치된 앱* 항목을 추가하며, *Windows 시작 시 실행*을 켭니다.",
"두 앱이 동시에 마우스와 통신하지 않도록 Redragon 소프트웨어를 제거하세요(적어도 시작 프로그램에서는 빼세요)."],
update="**업데이트:** 자동입니다. 하루에 한 번 GitHub에서 새 버전을 확인하고 SHA-256을 검증한 뒤 창이 닫혀 있을 때 설치합니다. *설정 → 자동 업데이트*에서 끌 수 있습니다. 1.5.2 이하 버전은 새 exe를 한 번 직접 내려받아 실행하세요.\n**제거:** *설정 → 앱 → 설치된 앱 → Better Redragon King Pro 4K → 제거*. 마우스는 모든 설정을 유지합니다.",
note="> 서명되지 않은 exe를 처음 실행하면 Windows SmartScreen이 경고할 수 있습니다(\"추가 정보 → 실행\").\n> exe는 이 저장소에서 GitHub Actions로 빌드되며, 각 릴리스에는 SHA-256 체크섬이 함께 제공됩니다.",
tr_h="번역", tr="각 언어는 [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang)에 있는 텍스트 파일로, 한 줄에 `키 = 텍스트`를 적고 exe에 포함됩니다. 번역을 고치려면 해당 파일을 수정하고 pull request를 열어 주세요.",
tech="기술적인 내용(프로토콜, 프로젝트 구조, 빌드)은 [영문 README](../README.md#how-it-works)에 있습니다.",
disc_h="면책 조항", disc="커뮤니티 프로젝트이며 **Redragon과 관련이 없고 Redragon의 승인을 받지 않았습니다**. \"Redragon\"과 \"K1ng M916\"은 해당 소유자의 상표이며, 제품 이미지는 지원 기기를 나타내기 위해서만 사용합니다. 사용에 따른 책임은 본인에게 있습니다. 앱은 문서화된 설정만 쓰고 매번 확인하지만, 마우스의 플래시 메모리에 쓰는 것입니다.\n\nMIT 라이선스.",
shots=("성능", "설정"))

T["zh-Hans"] = dict(
alt="从 Microsoft 获取",
tagline="一个小巧的开源 Windows 应用，用来替代 <b>Redragon K1ng M916 Pro 4K</b> 的 Redragon 官方软件。<br>\n  它常驻托盘，电量一眼可见，并打开一个快速的原生控制面板。没有冗余功能、遥测、后台服务，也不需要管理员权限。",
orexe="或者从最新版本下载 exe",
why_h="为什么", why="Redragon 官方驱动又大又慢，运行时会明显拖慢电脑。鼠标把所有设置都保存在**自己的存储**里，所以驱动只需要偶尔和它通信。Better Redragon 做的正是这件事：",
tbl=["| | Redragon 官方软件 | Better Redragon |","|---|---|---|","| 下载 | 超过 100 MB 的安装包 | **一个约 450 KB 的 exe** |","| 需要的运行库 | 自带 | 无（Windows 10/11 自带 .NET Framework 4.8） |","| 后台服务 | 有 | **没有**，只有一个托盘进程 |","| 管理员权限 | 需要 | **不需要** |","| 空闲 CPU | 明显 | 约 0%（每分钟读取一次 HID） |","| 遥测 / 网络 | ? | **无遥测**；GitHub 版本只会在 github.com 检查更新（可关闭） |"],
feat_h="功能",
feat=["**托盘电量显示。** 电量实时画在托盘图标上（图标或数字），充电时显示闪电，休眠时有专门的标记。单击打开小窗口，双击打开完整应用。",
"**随 Windows 启动**，安静地待在托盘里。关闭窗口（✕）后继续运行；*退出*在托盘菜单中。",
"**低电量和充满提醒**（阈值可调）。",
"**有线和 2.4 GHz 都支持。** 识别 USB-C 数据线（`0x3554:0xF54D`）和 4K 接收器（`0x3554:0xF54F`），跟随热插拔，两者都连接时优先使用数据线。",
"**性能：** 最多 8 个 DPI 档位（50–26,000 DPI，步进 50）、当前档位、回报率（有线 125 Hz–1 kHz，接收器最高 4 kHz）和静默高度（低/中/高）。",
"**按键：** 六个按键（左键、右键、滚轮按下、两个侧键、DPI 键）都可以重新分配为点击、后退/前进、DPI 循环/+/− 或禁用。",
"**高级：** 按键防抖（0–15 毫秒）、Motion Sync、直线修正、波纹控制、高性能模式和休眠时间。",
"**写入校验。** 每次修改都会从鼠标闪存读回确认，没有生效时会提示。",
"**记住上次的电量**，鼠标休眠时托盘依然有用。",
"**支持 10 种语言。** 默认跟随 Windows 显示语言，也可以在窗口顶部选择。",
"**Windows 11 Fluent 风格，浅色和深色。** 默认跟随 Windows 模式，窗口顶部的开关可切换浅色和深色。"],
support_h="支持", support="Better Redragon 免费且开源。如果它帮到了你，可以[**通过 PayPal 捐赠**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6)。应用窗口顶部和托盘菜单里也有 *捐赠* 按钮。",
install_h="安装",
store="**通过 Microsoft Store（推荐）。** [从 Microsoft 获取]({store})。Store 版本由 Microsoft 签名，智能应用控制和 SmartScreen 不会拦截，并且会自动更新。",
gh="**或者从 GitHub：**",
steps=["从[最新版本](../../../releases/latest)下载 **`BetterRedragonKing4KPro.exe`**。",
"运行它。首次启动时会**只为当前用户**安装到 `%LOCALAPPDATA%\\Programs\\BetterRedragonKing4KPro`，添加开始菜单快捷方式和 *已安装的应用* 条目，并开启 *随 Windows 启动*。",
"卸载 Redragon 官方软件（至少关闭它的开机启动），避免两个应用同时和鼠标通信。"],
update="**更新：** 自动进行。应用每天在 GitHub 检查一次新版本，校验 SHA-256，并在窗口关闭时安装。可在 *设置 → 自动更新* 中关闭。1.5.2 及更早版本需要手动下载并运行一次新的 exe。\n**卸载：** *设置 → 应用 → 已安装的应用 → Better Redragon King Pro 4K → 卸载*。鼠标会保留所有设置。",
note="> 第一次运行未签名的 exe 时，Windows SmartScreen 可能会警告（“更多信息 → 仍要运行”）。\n> exe 由 GitHub Actions 从本仓库构建，每个版本都附带 SHA-256 校验和。",
tr_h="翻译", tr="每种语言都是 [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang) 中的一个文本文件，每行 `键 = 文本`，打包在 exe 里。要改进翻译，请编辑该文件并提交 pull request。",
tech="技术细节（协议、项目结构、构建方法）见[英文 README](../README.md#how-it-works)。",
disc_h="免责声明", disc="社区项目，**与 Redragon 无关，也未获 Redragon 认可**。“Redragon”和“K1ng M916”是其各自所有者的商标；产品图片仅用于标明支持的设备。使用风险自负：应用只写入有文档记录的设置并校验每次写入，但你写入的是鼠标的闪存。\n\nMIT 许可证。",
shots=("性能", "设置"))


def switcher(cur):
    parts = []
    for code, name in LANGS:
        if code == cur: parts.append(f"<b>{name}</b>")
        elif code == "en": parts.append(f'<a href="../README.md">{name}</a>')
        else: parts.append(f'<a href="README.{code}.md">{name}</a>')
    return " ·\n  ".join(parts)


def build(code, t):
    shots = f"screenshots/i18n/{code}"
    out = f"""<p align="center">
  <img src="logo.png" width="96" alt="Better Redragon logo">
</p>

<h1 align="center">Better Redragon King Pro 4K</h1>

<p align="center">
  {switcher(code)}
</p>

<p align="center">
  {t['tagline']}
</p>

<p align="center">
  <a href="{STORE}"><img src="https://get.microsoft.com/images/{BADGE[code]}%20dark.svg" width="200" alt="{t['alt']}"></a>
</p>

<p align="center">
  <a href="../../../releases/latest">{t['orexe']}</a>
</p>

<p align="center">
  <img src="{shots}/overview.png" width="820" alt="Better Redragon">
</p>

## {t['why_h']}

{t['why']}

""" + "\n".join(t['tbl']) + f"""

## {t['feat_h']}

""" + "\n".join("- " + f for f in t['feat']) + f"""

| {t['shots'][0]} | {t['shots'][1]} |
|---|---|
| <img src="{shots}/performance.png" alt="{t['shots'][0]}"> | <img src="{shots}/settings.png" alt="{t['shots'][1]}"> |

## {t['support_h']}

{t['support']}

## {t['install_h']}

{t['store'].format(store=STORE)}

{t['gh']}

""" + "\n".join(f"{i+1}. {s}" for i, s in enumerate(t['steps'])) + f"""

{t['update']}

{t['note']}

## {t['tr_h']}

{t['tr']}

{t['tech']}

## {t['disc_h']}

{t['disc']}
"""
    return out


for code, t in T.items():
    with open(os.path.join(ROOT, "docs", f"README.{code}.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(build(code, t))
print("written:", ", ".join(T))
