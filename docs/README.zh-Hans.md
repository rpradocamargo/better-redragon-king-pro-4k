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
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <b>简体中文</b>
</p>

<p align="center">
  一个小巧的开源 Windows 应用，用来替代 <b>Redragon K1ng M916 Pro 4K</b> 的 Redragon 官方软件。<br>
  它常驻托盘，电量一眼可见，并打开一个快速的原生控制面板。没有冗余功能、遥测、后台服务，也不需要管理员权限。
</p>

<p align="center">
  <a href="https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct"><img src="https://get.microsoft.com/images/zh-cn%20dark.svg" width="200" alt="从 Microsoft 获取"></a>
</p>

<p align="center">
  <a href="../../../releases/latest">或者从最新版本下载 exe</a>
</p>

<p align="center">
  <img src="screenshots/i18n/zh-Hans/overview.png" width="820" alt="Better Redragon">
</p>

## 为什么

Redragon 官方驱动又大又慢，运行时会明显拖慢电脑。鼠标把所有设置都保存在**自己的存储**里，所以驱动只需要偶尔和它通信。Better Redragon 做的正是这件事：

| | Redragon 官方软件 | Better Redragon |
|---|---|---|
| 下载 | 超过 100 MB 的安装包 | **一个约 450 KB 的 exe** |
| 需要的运行库 | 自带 | 无（Windows 10/11 自带 .NET Framework 4.8） |
| 后台服务 | 有 | **没有**，只有一个托盘进程 |
| 管理员权限 | 需要 | **不需要** |
| 空闲 CPU | 明显 | 约 0%（每分钟读取一次 HID） |
| 遥测 / 网络 | ? | **无遥测**；GitHub 版本只会在 github.com 检查更新（可关闭） |

## 功能

- **托盘电量显示。** 电量实时画在托盘图标上（图标或数字），充电时显示闪电，休眠时有专门的标记。单击打开小窗口，双击打开完整应用。
- **随 Windows 启动**，安静地待在托盘里。关闭窗口（✕）后继续运行；*退出*在托盘菜单中。
- **低电量和充满提醒**（阈值可调）。
- **有线和 2.4 GHz 都支持。** 识别 USB-C 数据线（`0x3554:0xF54D`）和 4K 接收器（`0x3554:0xF54F`），跟随热插拔，两者都连接时优先使用数据线。
- **性能：** 最多 8 个 DPI 档位（50–26,000 DPI，步进 50）、当前档位、回报率（有线 125 Hz–1 kHz，接收器最高 4 kHz）和静默高度（低/中/高）。
- **按键：** 六个按键（左键、右键、滚轮按下、两个侧键、DPI 键）都可以重新分配为点击、后退/前进、DPI 循环/+/− 或禁用。
- **高级：** 按键防抖（0–15 毫秒）、Motion Sync、直线修正、波纹控制、高性能模式和休眠时间。
- **写入校验。** 每次修改都会从鼠标闪存读回确认，没有生效时会提示。
- **记住上次的电量**，鼠标休眠时托盘依然有用。
- **支持 10 种语言。** 默认跟随 Windows 显示语言，也可以在窗口顶部选择。
- **Windows 11 Fluent 风格，浅色和深色。** 默认跟随 Windows 模式，窗口顶部的开关可切换浅色和深色。

| 性能 | 设置 |
|---|---|
| <img src="screenshots/i18n/zh-Hans/performance.png" alt="性能"> | <img src="screenshots/i18n/zh-Hans/settings.png" alt="设置"> |

## 支持

Better Redragon 免费且开源。如果它帮到了你，可以[**通过 PayPal 捐赠**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6)。应用窗口顶部和托盘菜单里也有 *捐赠* 按钮。

## 安装

**通过 Microsoft Store（推荐）。** [从 Microsoft 获取](https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct)。Store 版本由 Microsoft 签名，智能应用控制和 SmartScreen 不会拦截，并且会自动更新。

**或者从 GitHub：**

1. 从[最新版本](../../../releases/latest)下载 **`BetterRedragonKing4KPro.exe`**。
2. 运行它。首次启动时会**只为当前用户**安装到 `%LOCALAPPDATA%\Programs\BetterRedragonKing4KPro`，添加开始菜单快捷方式和 *已安装的应用* 条目，并开启 *随 Windows 启动*。
3. 卸载 Redragon 官方软件（至少关闭它的开机启动），避免两个应用同时和鼠标通信。

**更新：** 自动进行。应用每天在 GitHub 检查一次新版本，校验 SHA-256，并在窗口关闭时安装。可在 *设置 → 自动更新* 中关闭。1.5.2 及更早版本需要手动下载并运行一次新的 exe。
**卸载：** *设置 → 应用 → 已安装的应用 → Better Redragon King Pro 4K → 卸载*。鼠标会保留所有设置。

> 第一次运行未签名的 exe 时，Windows SmartScreen 可能会警告（“更多信息 → 仍要运行”）。
> exe 由 GitHub Actions 从本仓库构建，每个版本都附带 SHA-256 校验和。

## 翻译

每种语言都是 [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang) 中的一个文本文件，每行 `键 = 文本`，打包在 exe 里。要改进翻译，请编辑该文件并提交 pull request。

技术细节（协议、项目结构、构建方法）见[英文 README](../README.md#how-it-works)。

## 免责声明

社区项目，**与 Redragon 无关，也未获 Redragon 认可**。“Redragon”和“K1ng M916”是其各自所有者的商标；产品图片仅用于标明支持的设备。使用风险自负：应用只写入有文档记录的设置并校验每次写入，但你写入的是鼠标的闪存。

MIT 许可证。
