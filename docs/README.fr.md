<p align="center">
  <img src="logo.png" width="96" alt="Better Redragon logo">
</p>

<h1 align="center">Better Redragon King Pro 4K</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.es.md">Español</a> ·
  <b>Français</b> ·
  <a href="README.it.md">Italiano</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.ru.md">Русский</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.zh-Hans.md">简体中文</a>
</p>

<p align="center">
  Une petite app Windows open source qui remplace le logiciel officiel de Redragon pour la <b>Redragon K1ng M916 Pro 4K</b>.<br>
  Elle se loge dans la zone de notification, affiche la batterie d’un coup d’œil et ouvre un panneau de contrôle natif et rapide. Sans superflu, télémétrie, services ni droits admin.
</p>

<p align="center">
  <a href="https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct"><img src="https://get.microsoft.com/images/fr%20dark.svg" width="200" alt="Obtenir auprès de Microsoft"></a>
</p>

<p align="center">
  <a href="../../../releases/latest">ou téléchargez l’exe de la dernière version</a>
</p>

<p align="center">
  <img src="screenshots/i18n/fr/overview.png" width="820" alt="Better Redragon">
</p>

## Pourquoi

Le pilote officiel de Redragon est lourd, lent et ralentit nettement le PC tant qu’il tourne. La souris garde chaque réglage dans sa **propre mémoire**, un pilote n’a donc besoin de lui parler que de temps en temps. C’est exactement ce que fait Better Redragon :

| | Logiciel Redragon | Better Redragon |
|---|---|---|
| Téléchargement | installeur de plus de 100 Mo | **un exe d’environ 450 Ko** |
| Environnement requis | fourni | aucun (.NET Framework 4.8 est inclus dans Windows 10/11) |
| Services en arrière-plan | oui | **aucun**, un seul processus dans la zone de notification |
| Droits admin | oui | **non** |
| CPU au repos | notable | ~0 % (une lecture HID par minute) |
| Télémétrie / réseau | ? | **aucune télémétrie** ; la version GitHub cherche seulement les mises à jour sur github.com (désactivable) |

## Fonctions

- **Indicateur de batterie dans la zone de notification.** Le niveau est dessiné en direct dans l’icône (symbole ou nombre), avec un éclair en charge et un indicateur de veille. Un clic ouvre un petit panneau ; un double-clic ouvre l’app complète.
- **Se lance avec Windows**, discrètement. Fermer la fenêtre (✕) la laisse tourner ; *Quitter* se trouve dans le menu de l’icône.
- **Notifications de batterie faible et de charge complète** (seuil réglable).
- **Filaire *et* 2,4 GHz.** Détecte le câble USB-C (`0x3554:0xF54D`) et le récepteur 4K (`0x3554:0xF54F`), suit les branchements à chaud et privilégie le câble quand les deux sont connectés.
- **Performances :** jusqu’à 8 paliers DPI (50–26 000 DPI par pas de 50), palier actif, taux de polling (125 Hz à 1 kHz en filaire, jusqu’à 4 kHz avec le récepteur) et distance de lift-off (basse/moyenne/haute).
- **Boutons :** réassignez les six boutons (gauche, droit, clic molette, deux latéraux, bouton DPI) à des clics, précédent/suivant, cycle/+/− DPI ou désactivé.
- **Avancé :** anti-rebond des clics (0–15 ms), Motion Sync, correction d’angle, ripple control, mode haute performance et délai de mise en veille.
- **Écritures vérifiées.** Chaque modification est relue depuis la mémoire de la souris, avec un message si elle n’a pas été prise en compte.
- **Mémorise la dernière valeur de batterie**, pour que l’icône reste utile pendant que la souris dort.
- **10 langues.** Suit la langue d’affichage de Windows ; choisissez-en une autre en haut de la fenêtre.
- **Style Fluent de Windows 11, clair et sombre.** Suit le mode de Windows par défaut ; l’interrupteur en haut de la fenêtre passe de clair à sombre.

| Performances | Paramètres |
|---|---|
| <img src="screenshots/i18n/fr/performance.png" alt="Performances"> | <img src="screenshots/i18n/fr/settings.png" alt="Paramètres"> |

## Soutien

Better Redragon est gratuit et open source. S’il vous a été utile, vous pouvez [**faire un don via PayPal**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6). L’app propose aussi un bouton *Faire un don* en haut de la fenêtre et dans le menu de l’icône.

## Installation

**Depuis le Microsoft Store (recommandé).** [Obtenir auprès de Microsoft](https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct). La version du Store est signée par Microsoft : Smart App Control et SmartScreen ne la bloquent pas, et elle se met à jour toute seule.

**Ou depuis GitHub :**

1. Téléchargez **`BetterRedragonKing4KPro.exe`** depuis la [dernière version](../../../releases/latest).
2. Lancez-le. Au premier lancement, il s’installe **pour votre compte uniquement** dans `%LOCALAPPDATA%\Programs\BetterRedragonKing4KPro`, ajoute un raccourci au menu Démarrer et une entrée dans *Applications installées*, et active *Lancer avec Windows*.
3. Désinstallez le logiciel Redragon (ou retirez-le au moins du démarrage) pour éviter que deux apps parlent à la souris en même temps.

**Mettre à jour :** c’est automatique. Une fois par jour, l’app cherche une nouvelle version sur GitHub, vérifie son SHA-256 et l’installe quand la fenêtre est fermée. Pour désactiver : *Paramètres → Mettre à jour automatiquement*. Avec la version 1.5.2 ou antérieure, téléchargez et lancez le nouvel exe une fois.
**Désinstaller :** *Paramètres → Applications → Applications installées → Better Redragon King Pro 4K → Désinstaller*. La souris conserve tous ses réglages.

> Windows SmartScreen peut afficher un avertissement au premier lancement de l’exe non signé (« Informations complémentaires → Exécuter quand même »).
> L’exe est compilé par GitHub Actions à partir de ce dépôt, et chaque version fournit une somme SHA-256.

## Traductions

Chaque langue est un fichier texte dans [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang), une ligne `clé = texte`, intégré à l’exe. Pour corriger une traduction, modifiez ce fichier et ouvrez une pull request.

Les détails techniques (protocole, structure du projet, compilation) se trouvent dans le [README en anglais](../README.md#how-it-works).

## Avertissement

Projet communautaire, **non affilié à Redragon ni approuvé par Redragon**. « Redragon » et « K1ng M916 » sont des marques de leurs propriétaires ; l’image du produit sert uniquement à identifier l’appareil pris en charge. Utilisation à vos risques : l’app n’écrit que les réglages documentés et vérifie chaque écriture, mais vous écrivez dans la mémoire flash de votre souris.

Licence MIT.
