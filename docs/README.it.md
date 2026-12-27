<p align="center">
  <img src="logo.png" width="96" alt="Better Redragon logo">
</p>

<h1 align="center">Better Redragon King Pro 4K</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <b>Italiano</b> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.ru.md">Русский</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.zh-Hans.md">简体中文</a>
</p>

<p align="center">
  Una piccola app open source per Windows che sostituisce il software ufficiale Redragon per il <b>Redragon K1ng M916 Pro 4K</b>.<br>
  Sta nell’area di notifica, mostra la batteria a colpo d’occhio e apre un pannello di controllo nativo e veloce. Niente zavorra, telemetria, servizi o diritti di amministratore.
</p>

<p align="center">
  <a href="https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct"><img src="https://get.microsoft.com/images/it%20dark.svg" width="200" alt="Ottienilo da Microsoft"></a>
</p>

<p align="center">
  <a href="../../../releases/latest">oppure scarica l’exe dall’ultima release</a>
</p>

<p align="center">
  <img src="screenshots/i18n/it/overview.png" width="820" alt="Better Redragon">
</p>

## Perché

Il driver ufficiale Redragon è pesante, lento e rallenta il PC finché è in esecuzione. Il mouse conserva ogni impostazione nella **propria memoria**, quindi un driver deve parlarci solo ogni tanto. È proprio quello che fa Better Redragon:

| | Software Redragon | Better Redragon |
|---|---|---|
| Download | installer da oltre 100 MB | **un exe da circa 450 KB** |
| Runtime richiesto | incluso | nessuno (.NET Framework 4.8 è incluso in Windows 10/11) |
| Servizi in background | sì | **nessuno**, un solo processo nell’area di notifica |
| Diritti di amministratore | sì | **no** |
| CPU a riposo | evidente | ~0% (una lettura HID al minuto) |
| Telemetria / rete | ? | **nessuna telemetria**; la versione GitHub cerca solo aggiornamenti su github.com (disattivabile) |

## Funzioni

- **Indicatore di batteria nell’area di notifica.** Il livello viene disegnato in tempo reale nell’icona (simbolo o numero), con un fulmine in carica e un indicatore di sospensione. Un clic apre un pannello rapido; doppio clic apre l’app completa.
- **Si avvia con Windows**, in silenzio. Chiudere la finestra (✕) la lascia attiva; *Esci* si trova nel menu dell’icona.
- **Notifiche di batteria scarica e carica completa** (soglia regolabile).
- **Cavo *e* 2,4 GHz.** Rileva il cavo USB-C (`0x3554:0xF54D`) e il ricevitore 4K (`0x3554:0xF54F`), segue i collegamenti a caldo e preferisce il cavo quando sono collegati entrambi.
- **Prestazioni:** fino a 8 livelli DPI (50–26.000 DPI a passi di 50), livello attivo, polling rate (da 125 Hz a 1 kHz via cavo, fino a 4 kHz con il ricevitore) e distanza di lift-off (bassa/media/alta).
- **Pulsanti:** riassegna tutti e sei i pulsanti (sinistro, destro, clic rotella, due laterali, pulsante DPI) a clic, indietro/avanti, ciclo/+/− DPI o disattivato.
- **Avanzate:** debounce del clic (0–15 ms), Motion Sync, correzione angolo, ripple control, modalità alte prestazioni e timer di sospensione.
- **Scritture verificate.** Ogni modifica viene riletta dalla memoria del mouse e segnalata se non è stata applicata.
- **Ricorda l’ultima lettura della batteria**, così l’icona resta utile mentre il mouse dorme.
- **10 lingue.** Segue la lingua di visualizzazione di Windows; scegline un’altra in alto nella finestra.
- **Aspetto Fluent di Windows 11, chiaro e scuro.** Segue la modalità di Windows; l’interruttore in alto nella finestra passa da chiaro a scuro.

| Prestazioni | Impostazioni |
|---|---|
| <img src="screenshots/i18n/it/performance.png" alt="Prestazioni"> | <img src="screenshots/i18n/it/settings.png" alt="Impostazioni"> |

## Supporto

Better Redragon è gratuito e open source. Se ti è stato utile, puoi [**donare con PayPal**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6). L’app ha anche un pulsante *Dona* in alto nella finestra e nel menu dell’icona.

## Installazione

**Dal Microsoft Store (consigliato).** [Ottienilo da Microsoft](https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct). La versione dello Store è firmata da Microsoft, quindi Smart App Control e SmartScreen non la bloccano, e si aggiorna da sola.

**Oppure da GitHub:**

1. Scarica **`BetterRedragonKing4KPro.exe`** dall’[ultima release](../../../releases/latest).
2. Avvialo. Al primo avvio si installa **solo per il tuo account** in `%LOCALAPPDATA%\Programs\BetterRedragonKing4KPro`, aggiunge un collegamento al menu Start e una voce in *App installate*, e attiva *Avvia con Windows*.
3. Disinstalla il software Redragon (o almeno toglilo dall’avvio di Windows), così non ci sono due app che parlano con il mouse insieme.

**Aggiornare:** è automatico. Una volta al giorno l’app cerca una nuova versione su GitHub, ne verifica lo SHA-256 e la installa quando la finestra è chiusa. Si disattiva in *Impostazioni → Aggiorna automaticamente*. Con la versione 1.5.2 o precedente, scarica ed esegui il nuovo exe una volta.
**Disinstallare:** *Impostazioni → App → App installate → Better Redragon King Pro 4K → Disinstalla*. Il mouse conserva tutte le impostazioni.

> Al primo avvio Windows SmartScreen può mostrare un avviso perché l’exe non è firmato («Altre informazioni → Esegui comunque»).
> L’exe è compilato da GitHub Actions a partire da questo repository, e ogni release include un checksum SHA-256.

## Traduzioni

Ogni lingua è un file di testo in [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang), una riga `chiave = testo`, incluso nell’exe. Per correggere una traduzione, modifica quel file e apri una pull request.

I dettagli tecnici (protocollo, struttura del progetto, build) sono nel [README in inglese](../README.md#how-it-works).

## Avvertenza

Progetto della community, **non affiliato né approvato da Redragon**. «Redragon» e «K1ng M916» sono marchi dei rispettivi proprietari; l’immagine del prodotto serve solo a identificare il dispositivo supportato. Uso a tuo rischio: l’app scrive solo le impostazioni documentate e verifica ogni scrittura, ma stai scrivendo nella memoria flash del mouse.

Licenza MIT.
