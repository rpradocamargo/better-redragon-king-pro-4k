<p align="center">
  <img src="logo.png" width="96" alt="Better Redragon logo">
</p>

<h1 align="center">Better Redragon King Pro 4K</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.it.md">Italiano</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.ru.md">Русский</a> ·
  <b>日本語</b> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.zh-Hans.md">简体中文</a>
</p>

<p align="center">
  <b>Redragon K1ng M916 Pro 4K</b> 用の公式 Redragon ソフトウェアを置き換える、小さなオープンソースの Windows アプリです。<br>
  通知領域に常駐してバッテリー残量をひと目で表示し、高速なネイティブのコントロールパネルを開きます。余計な機能、テレメトリ、サービス、管理者権限はありません。
</p>

<p align="center">
  <a href="https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct"><img src="https://get.microsoft.com/images/ja%20dark.svg" width="200" alt="Microsoft から入手"></a>
</p>

<p align="center">
  <a href="../../../releases/latest">または最新リリースから exe をダウンロード</a>
</p>

<p align="center">
  <img src="screenshots/i18n/ja/overview.png" width="820" alt="Better Redragon">
</p>

## なぜ作ったか

公式の Redragon ドライバーは重くて遅く、動いている間は PC が目に見えて重くなります。マウスはすべての設定を**本体のメモリ**に保存しているので、ドライバーはときどき通信するだけで十分です。Better Redragon はまさにそれだけを行います。

| | Redragon ソフトウェア | Better Redragon |
|---|---|---|
| ダウンロード | 100 MB 超のインストーラー | **約 450 KB の exe 1 つ** |
| 必要なランタイム | 同梱 | 不要（.NET Framework 4.8 は Windows 10/11 に標準搭載） |
| バックグラウンドサービス | あり | **なし**、通知領域のプロセス 1 つだけ |
| 管理者権限 | 必要 | **不要** |
| アイドル時の CPU | 目立つ | 約 0%（1 分に 1 回の HID 読み取り） |
| テレメトリ / 通信 | ? | **テレメトリなし**。GitHub 版は github.com で更新を確認するだけです（オフにできます） |

## 機能

- **通知領域のバッテリー表示。** 残量をアイコンにリアルタイムで描画し（記号または数値）、充電中は稲妻、スリープ中は専用の表示になります。クリックで小さなパネル、ダブルクリックでアプリ全体が開きます。
- **Windows と同時に起動**し、通知領域で静かに動きます。ウィンドウを閉じても（✕）実行は続き、*終了*は通知領域のメニューにあります。
- **バッテリー低下と充電完了の通知**（しきい値は変更可能）。
- **有線と 2.4 GHz の両方に対応。** USB-C ケーブル（`0x3554:0xF54D`）と 4K レシーバー（`0x3554:0xF54F`）を検出し、抜き差しに追従します。両方つながっているときはケーブルを優先します。
- **パフォーマンス:** 最大 8 段階の DPI ステージ（50–26,000 DPI、50 刻み）、使用中のステージ、ポーリングレート（有線で 125 Hz–1 kHz、レシーバーで最大 4 kHz）、リフトオフ距離（低/中/高）。
- **ボタン:** 6 つのボタン（左、右、ホイールクリック、サイド 2 つ、DPI ボタン）すべてを、クリック、戻る/進む、DPI 切り替え/+/−、無効に割り当てられます。
- **詳細設定:** クリックのデバウンス（0–15 ms）、Motion Sync、直線補正、リップルコントロール、高性能モード、スリープタイマー。
- **書き込みを確認。** 変更のたびにマウスのフラッシュから読み戻し、反映されなかった場合は知らせます。
- **前回のバッテリー残量を記憶**するので、マウスがスリープ中でも通知領域の表示が役に立ちます。
- **10 言語に対応。** Windows の表示言語に従います。ウィンドウ上部で別の言語も選べます。
- **Windows 11 の Fluent デザイン、ライトとダーク。** 既定では Windows のモードに従い、ウィンドウ上部のスイッチでライトとダークを切り替えられます。

| パフォーマンス | 設定 |
|---|---|
| <img src="screenshots/i18n/ja/performance.png" alt="パフォーマンス"> | <img src="screenshots/i18n/ja/settings.png" alt="設定"> |

## 支援

Better Redragon は無料のオープンソースです。役に立ったら [**PayPal で寄付**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6) できます。アプリのウィンドウ上部と通知領域のメニューにも *寄付* ボタンがあります。

## インストール

**Microsoft Store から（おすすめ）。** [Microsoft から入手](https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct)。Store 版は Microsoft が署名しているため、スマート アプリ コントロールや SmartScreen にブロックされず、自動で更新されます。

**または GitHub から:**

1. [最新リリース](../../../releases/latest) から **`BetterRedragonKing4KPro.exe`** をダウンロードします。
2. 実行します。初回起動時に **自分のアカウントだけに** `%LOCALAPPDATA%\Programs\BetterRedragonKing4KPro` へインストールされ、スタートメニューのショートカットと *インストールされているアプリ* の項目を追加し、*Windows と同時に起動* をオンにします。
3. 2 つのアプリが同時にマウスと通信しないよう、Redragon のソフトウェアはアンインストールしてください（少なくともスタートアップから外してください）。

**更新：** 自動です。1 日 1 回 GitHub で新しいバージョンを確認し、SHA-256 を検証して、ウィンドウが閉じているときにインストールします。*設定 → 自動的に更新* でオフにできます。1.5.2 以前の場合は、新しい exe を一度ダウンロードして実行してください。
**アンインストール:** *設定 → アプリ → インストールされているアプリ → Better Redragon King Pro 4K → アンインストール*。マウスの設定はすべて残ります。

> 署名のない exe を初めて実行すると、Windows SmartScreen が警告することがあります（「詳細情報 → 実行」）。
> exe はこのリポジトリから GitHub Actions でビルドされ、各リリースには SHA-256 チェックサムが付いています。

## 翻訳

各言語は [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang) にあるテキストファイルで、1 行に `キー = テキスト` を書き、exe に組み込まれます。翻訳を直すには、そのファイルを編集して pull request を送ってください。

技術的な詳細（プロトコル、プロジェクト構成、ビルド方法）は [英語の README](../README.md#how-it-works) にあります。

## 免責事項

コミュニティによるプロジェクトで、**Redragon とは無関係であり、Redragon の承認も受けていません**。「Redragon」と「K1ng M916」は各権利者の商標です。製品画像は対応機種を示すためだけに使っています。自己責任でお使いください。アプリは文書化された設定だけを書き込み、毎回確認しますが、マウスのフラッシュメモリへの書き込みであることに変わりはありません。

MIT ライセンス。
