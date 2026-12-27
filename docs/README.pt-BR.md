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
  <b>Português (Brasil)</b> ·
  <a href="README.ru.md">Русский</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.zh-Hans.md">简体中文</a>
</p>

<p align="center">
  Um app pequeno e de código aberto para Windows que substitui o software oficial da Redragon para o <b>Redragon K1ng M916 Pro 4K</b>.<br>
  Ele fica na bandeja, mostra a bateria num relance e abre um painel de controle nativo e rápido. Sem peso extra, telemetria, serviços ou permissão de administrador.
</p>

<p align="center">
  <a href="https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct"><img src="https://get.microsoft.com/images/pt-br%20dark.svg" width="200" alt="Baixe na Microsoft"></a>
</p>

<p align="center">
  <a href="../../../releases/latest">ou baixe o exe da versão mais recente</a>
</p>

<p align="center">
  <img src="screenshots/i18n/pt-BR/overview.png" width="820" alt="Better Redragon">
</p>

## Por quê

O driver oficial da Redragon é pesado, lento e deixa o PC visivelmente mais lento enquanto roda. O mouse guarda cada configuração na **própria memória**, então um driver só precisa conversar com ele de vez em quando. É exatamente isso que o Better Redragon faz:

| | Software da Redragon | Better Redragon |
|---|---|---|
| Download | instalador de mais de 100 MB | **um exe de cerca de 450 KB** |
| Runtime necessário | incluso | nenhum (.NET Framework 4.8 já vem no Windows 10/11) |
| Serviços em segundo plano | sim | **nenhum**, um único processo na bandeja |
| Permissão de administrador | sim | **não** |
| CPU ocioso | perceptível | ~0% (uma leitura HID por minuto) |
| Telemetria / rede | ? | **sem telemetria**; a versão do GitHub só procura atualizações no github.com (dá para desligar) |

## Recursos

- **Bateria na bandeja.** O nível é desenhado ao vivo no ícone (símbolo ou número), com um raio quando carrega e um indicador de suspensão. Um clique abre um painel rápido; dois cliques abrem o app completo.
- **Inicia com o Windows**, discretamente na bandeja. Fechar a janela (✕) mantém o app rodando; *Sair* fica no menu da bandeja.
- **Avisos de bateria fraca e carga completa** (limite configurável).
- **Com fio *e* 2,4 GHz.** Detecta o cabo USB-C (`0x3554:0xF54D`) e o receptor 4K (`0x3554:0xF54F`), acompanha quando você conecta ou desconecta e prefere o cabo quando os dois estão ligados.
- **Desempenho:** até 8 estágios de DPI (50–26.000 DPI em passos de 50), estágio ativo, taxa de polling (125 Hz a 1 kHz no cabo, até 4 kHz no receptor) e distância de lift-off (baixa/média/alta).
- **Botões:** remapeie os seis botões (esquerdo, direito, clique da roda, dois laterais e o de DPI) para cliques, voltar/avançar, ciclo/+/− de DPI ou desativado.
- **Avançado:** debounce do clique (0–15 ms), Motion Sync, correção de ângulo, ripple control, modo de alto desempenho e tempo de suspensão.
- **Gravações verificadas.** Cada mudança é lida de volta da memória do mouse e você é avisado se ela não pegou.
- **Lembra a última leitura da bateria**, então a bandeja continua útil enquanto o mouse dorme.
- **10 idiomas.** Segue o idioma de exibição do Windows; escolha outro no topo da janela.
- **Visual Fluent do Windows 11, claro e escuro.** Segue o modo do Windows por padrão; o botão no topo da janela alterna entre claro e escuro.

| Desempenho | Configurações |
|---|---|
| <img src="screenshots/i18n/pt-BR/performance.png" alt="Desempenho"> | <img src="screenshots/i18n/pt-BR/settings.png" alt="Configurações"> |

## Apoio

O Better Redragon é gratuito e de código aberto. Se ele te ajudou, você pode [**doar pelo PayPal**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6). O app também tem um botão *Doar* no topo da janela e no menu da bandeja.

## Instalação

**Pela Microsoft Store (recomendado).** [Baixe na Microsoft](https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct). A versão da Store é assinada pela Microsoft, então o Controle Inteligente de Aplicativos e o SmartScreen não bloqueiam, e ela se atualiza sozinha.

**Ou pelo GitHub:**

1. Baixe o **`BetterRedragonKing4KPro.exe`** da [versão mais recente](../../../releases/latest).
2. Execute. Na primeira vez ele se instala **só para o seu usuário** em `%LOCALAPPDATA%\Programs\BetterRedragonKing4KPro`, cria um atalho no menu Iniciar e uma entrada em *Aplicativos instalados*, e liga *Iniciar com o Windows*.
3. Desinstale o software da Redragon (ou pelo menos tire ele da inicialização), para que dois apps não falem com o mouse ao mesmo tempo.

**Atualizar:** é automático. Uma vez por dia o app procura uma versão nova no GitHub, confere o SHA-256 e instala quando a janela está fechada. Para desligar: *Configurações → Atualizar automaticamente*. Na versão 1.5.2 ou anterior, baixe e execute o exe novo uma vez.
**Desinstalar:** *Configurações → Aplicativos → Aplicativos instalados → Better Redragon King Pro 4K → Desinstalar*. O mouse mantém todas as configurações.

> Na primeira vez o Windows SmartScreen pode avisar porque o exe não é assinado ("Mais informações → Executar assim mesmo").
> O exe é compilado pelo GitHub Actions a partir deste repositório, e cada versão traz um checksum SHA-256.

## Traduções

Cada idioma é um arquivo de texto em [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang), uma linha `chave = texto`, embutido no exe. Para corrigir uma tradução, edite esse arquivo e abra um pull request.

Os detalhes técnicos (protocolo, estrutura do projeto, compilação) estão no [README em inglês](../README.md#how-it-works).

## Aviso

Projeto da comunidade, **sem vínculo nem endosso da Redragon**. "Redragon" e "K1ng M916" são marcas dos seus donos; a imagem do produto só identifica o aparelho suportado. Use por sua conta e risco: o app só grava as configurações documentadas e confere cada gravação, mas você está gravando na memória flash do seu mouse.

Licença MIT.
