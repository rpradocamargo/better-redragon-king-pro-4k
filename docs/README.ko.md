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
  <b>한국어</b> ·
  <a href="README.zh-Hans.md">简体中文</a>
</p>

<p align="center">
  <b>Redragon K1ng M916 Pro 4K</b>용 공식 Redragon 소프트웨어를 대신하는 작은 오픈 소스 Windows 앱입니다.<br>
  트레이에 머물며 배터리를 한눈에 보여 주고, 빠른 네이티브 제어판을 엽니다. 군더더기, 원격 분석, 서비스, 관리자 권한이 없습니다.
</p>

<p align="center">
  <a href="https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct"><img src="https://get.microsoft.com/images/ko%20dark.svg" width="200" alt="Microsoft에서 다운로드"></a>
</p>

<p align="center">
  <a href="../../../releases/latest">또는 최신 릴리스에서 exe 다운로드</a>
</p>

<p align="center">
  <img src="screenshots/i18n/ko/overview.png" width="820" alt="Better Redragon">
</p>

## 만든 이유

공식 Redragon 드라이버는 무겁고 느리며, 실행되는 동안 PC를 눈에 띄게 느리게 만듭니다. 마우스는 모든 설정을 **자체 메모리**에 저장하므로 드라이버는 가끔씩만 통신하면 됩니다. Better Redragon이 하는 일이 바로 그것입니다.

| | Redragon 소프트웨어 | Better Redragon |
|---|---|---|
| 다운로드 | 100 MB 이상의 설치 프로그램 | **약 450 KB exe 하나** |
| 필요한 런타임 | 포함 | 없음 (.NET Framework 4.8은 Windows 10/11에 기본 포함) |
| 백그라운드 서비스 | 있음 | **없음**, 트레이 프로세스 하나 |
| 관리자 권한 | 필요 | **불필요** |
| 유휴 시 CPU | 눈에 띔 | 약 0% (1분에 한 번 HID 읽기) |
| 원격 분석 / 네트워크 | ? | **원격 분석 없음**. GitHub 버전은 github.com에서 업데이트만 확인합니다(끌 수 있음) |

## 기능

- **트레이 배터리 표시.** 배터리 잔량을 아이콘에 실시간으로 그립니다(기호 또는 숫자). 충전 중에는 번개, 절전 중에는 별도 표시가 나옵니다. 클릭하면 작은 창, 두 번 클릭하면 전체 앱이 열립니다.
- **Windows 시작 시 실행**되어 트레이에서 조용히 동작합니다. 창을 닫아도(✕) 계속 실행되며, *종료*는 트레이 메뉴에 있습니다.
- **배터리 부족 및 충전 완료 알림** (기준값 설정 가능).
- **유선과 2.4 GHz 모두 지원.** USB-C 케이블(`0x3554:0xF54D`)과 4K 리시버(`0x3554:0xF54F`)를 감지하고, 연결과 분리를 따라가며, 둘 다 연결되면 케이블을 우선합니다.
- **성능:** 최대 8단계 DPI(50–26,000 DPI, 50 단위), 사용 중인 단계, 폴링 레이트(유선 125 Hz–1 kHz, 리시버 최대 4 kHz), 리프트오프 거리(낮음/중간/높음).
- **버튼:** 여섯 개 버튼(왼쪽, 오른쪽, 휠 클릭, 측면 두 개, DPI 버튼)을 클릭, 뒤로/앞으로, DPI 순환/+/−, 사용 안 함으로 재지정합니다.
- **고급:** 클릭 디바운스(0–15 ms), Motion Sync, 직선 보정, 리플 컨트롤, 고성능 모드, 절전 타이머.
- **쓰기 확인.** 변경할 때마다 마우스 플래시에서 다시 읽어 확인하고, 적용되지 않으면 알려 줍니다.
- **마지막 배터리 값을 기억**하므로 마우스가 절전 중일 때도 트레이 표시가 쓸모 있습니다.
- **10개 언어 지원.** Windows 표시 언어를 따르며, 창 위쪽에서 다른 언어를 고를 수 있습니다.
- **Windows 11 Fluent 디자인, 라이트와 다크.** 기본으로 Windows 모드를 따르며, 창 위쪽의 스위치로 라이트와 다크를 전환합니다.

| 성능 | 설정 |
|---|---|
| <img src="screenshots/i18n/ko/performance.png" alt="성능"> | <img src="screenshots/i18n/ko/settings.png" alt="설정"> |

## 후원

Better Redragon은 무료 오픈 소스입니다. 도움이 되었다면 [**PayPal로 후원**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6)할 수 있습니다. 앱 창 위쪽과 트레이 메뉴에도 *후원* 버튼이 있습니다.

## 설치

**Microsoft Store에서 (권장).** [Microsoft에서 다운로드](https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct). Store 버전은 Microsoft가 서명하므로 스마트 앱 컨트롤과 SmartScreen이 차단하지 않으며, 자동으로 업데이트됩니다.

**또는 GitHub에서:**

1. [최신 릴리스](../../../releases/latest)에서 **`BetterRedragonKing4KPro.exe`**를 다운로드합니다.
2. 실행합니다. 처음 실행하면 **내 계정에만** `%LOCALAPPDATA%\Programs\BetterRedragonKing4KPro`에 설치되고, 시작 메뉴 바로 가기와 *설치된 앱* 항목을 추가하며, *Windows 시작 시 실행*을 켭니다.
3. 두 앱이 동시에 마우스와 통신하지 않도록 Redragon 소프트웨어를 제거하세요(적어도 시작 프로그램에서는 빼세요).

**업데이트:** 자동입니다. 하루에 한 번 GitHub에서 새 버전을 확인하고 SHA-256을 검증한 뒤 창이 닫혀 있을 때 설치합니다. *설정 → 자동 업데이트*에서 끌 수 있습니다. 1.5.2 이하 버전은 새 exe를 한 번 직접 내려받아 실행하세요.
**제거:** *설정 → 앱 → 설치된 앱 → Better Redragon King Pro 4K → 제거*. 마우스는 모든 설정을 유지합니다.

> 서명되지 않은 exe를 처음 실행하면 Windows SmartScreen이 경고할 수 있습니다("추가 정보 → 실행").
> exe는 이 저장소에서 GitHub Actions로 빌드되며, 각 릴리스에는 SHA-256 체크섬이 함께 제공됩니다.

## 번역

각 언어는 [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang)에 있는 텍스트 파일로, 한 줄에 `키 = 텍스트`를 적고 exe에 포함됩니다. 번역을 고치려면 해당 파일을 수정하고 pull request를 열어 주세요.

기술적인 내용(프로토콜, 프로젝트 구조, 빌드)은 [영문 README](../README.md#how-it-works)에 있습니다.

## 면책 조항

커뮤니티 프로젝트이며 **Redragon과 관련이 없고 Redragon의 승인을 받지 않았습니다**. "Redragon"과 "K1ng M916"은 해당 소유자의 상표이며, 제품 이미지는 지원 기기를 나타내기 위해서만 사용합니다. 사용에 따른 책임은 본인에게 있습니다. 앱은 문서화된 설정만 쓰고 매번 확인하지만, 마우스의 플래시 메모리에 쓰는 것입니다.

MIT 라이선스.
