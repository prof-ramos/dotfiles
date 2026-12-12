# Apps opcionais

Nenhum módulo é instalado por padrão. Todos preservam os apps já existentes neste Mac.

## personal

- `cask "1password"`
- `cask "1password-cli"`
- `cask "brave-browser"`
- `cask "discord"`
- `cask "droppy"`
- `cask "google-chrome"`
- `cask "localsend"`
- `cask "macshot"`
- `cask "microsoft-excel"`
- `cask "microsoft-word"`
- `cask "obsidian"`
- `cask "openlogi"`
- `cask "raycast"`
- `cask "telegram"`
- `cask "todoist-app"`
- `cask "utm"`
- `cask "voiceink"`
- `cask "whatsapp"`
- `mas "Brother iPrint&Scan", id: 1193539993`
- `mas "Canva", id: 897446215`
- `mas "Dropover", id: 1355679052`
- `mas "Hidden Bar", id: 1452453066`
- `mas "Home Assistant", id: 1099568401`
- `mas "Magnet", id: 441258766`
- `mas "Paste", id: 967805235`
- `mas "TestFlight", id: 899247664`
- `mas "Web PKI Extension", id: 1621952298` (Safari)

Use o bootstrap para instalar o módulo completo. Depois do Homebrew Bundle,
o bootstrap baixa o Web PKI nativo da Lacuna e o app de desktop do agentes.chat
se estiverem ausentes. Os dois instaladores vêm dos respectivos fornecedores
e têm o SHA-256 verificado.

```sh
./bootstrap.sh --stage apps --module personal --dry-run
./bootstrap.sh --stage apps --module personal
```

Entre na Mac App Store antes de instalar os apps de lá. Se a etapa falhar,
corrija o erro e execute o mesmo comando para retomar. Se encontrar um app
incompleto, o bootstrap preserva a pasta e interrompe a instalação. Repare o
app ou mova a pasta indicada para um backup antes de repetir.

O instalador nativo do Web PKI requer autorização de administrador. No Safari,
ative a extensão instalada pela Mac App Store. No Chrome, Firefox ou Edge,
abra a página da Lacuna no navegador e instale a extensão correspondente.
[Instalação da Lacuna](https://get.webpkiplugin.com/)

Abra o agentes.chat na pasta Aplicativos para entrar no seu workspace.
O macOS pode pedir aprovação na primeira abertura. [Versão de desktop](https://github.com/agentes-chat/agentes-chat/releases/tag/desktop-v0.9.5)

## development

- `tap "anomalyco/tap", trusted: true`
- `tap "can1357/tap", trusted: true`
- `tap "kenn-io/tap"`
- `tap "f/mcptools"`
- `tap "steipete/tap"`
- `brew "node"`
- `brew "agent-browser"`
- `brew "ast-grep"`
- `brew "chrome-devtools-mcp"`
- `brew "docker"`
- `brew "fnm"`
- `brew "git-filter-repo"`
- `brew "gitleaks"`
- `brew "gnupg"`
- `brew "go"`
- `brew "hugo"`
- `brew "localsend-cli"`
- `brew "mas"`
- `brew "mole"`
- `brew "neovim"`
- `brew "pipx"`
- `brew "pnpm"`
- `brew "sqlite"`
- `brew "repomix"`
- `brew "ripgrep"`
- `brew "kenn-io/tap/roborev", trusted: true`
- `brew "f/mcptools/mcp", trusted: true`
- `brew "rustup"`
- `brew "shellcheck"`
- `brew "superfile"`
- `brew "tmux"`
- `brew "tree"`
- `brew "uv"`
- `brew "yarn"`
- `brew "anomalyco/tap/opencode-v2", trusted: true`
- `brew "can1357/tap/omp", trusted: true`
- `brew "steipete/tap/remindctl", trusted: true`
- `cask "antigravity-cli"`
- `cask "coderabbit"`
- `cask "cursor"`
- `cask "font-fira-code-nerd-font"`
- `cask "font-maple-mono-nf"`
- `cask "font-googlesanscode-nerd-font"`
- `npm "ctx7"`
- `npm "vercel"`
- `vscode "anysphere.remote-containers"`
- `vscode "anysphere.remote-ssh"`
- `vscode "ms-ceintl.vscode-language-pack-pt-br"`
- `vscode "tomoki1207.pdf"`
- `uv "browser-harness"`

## security

- `brew "amass"`
- `brew "binwalk"`
- `brew "dalfox"`
- `brew "feroxbuster"`
- `brew "ffuf"`
- `brew "gobuster"`
- `brew "hashcat"`
- `brew "hydra"`
- `brew "john"`
- `brew "masscan"`
- `brew "medusa"`
- `brew "ncrack"`
- `brew "nikto"`
- `brew "nmap"`
- `brew "nuclei"`
- `brew "radare2"`
- `brew "rustscan"`
- `brew "sqlmap"`
- `brew "sshpass"`
- `brew "subfinder"`
- `brew "u-boot-tools"`

## cloud

- `tap "hashicorp/tap"`
- `tap "supabase/tap"`
- `tap "tursodatabase/tap"`
- `brew "googleworkspace-cli"`
- `brew "neonctl"`
- `brew "oci-cli"`
- `brew "opentofu"`
- `brew "rclone"`
- `brew "hashicorp/tap/terraform", trusted: true`
- `brew "supabase/tap/supabase", trusted: true`
- `brew "tursodatabase/tap/turso", trusted: true`
- `cask "cloudflare-warp"`
- `cask "gcloud-cli"`
- `cask "tailscale-app"`

## media

- `brew "a2ps"`
- `brew "webp"`
- `brew "exiftool"`
- `brew "ffmpeg"`
- `brew "librsvg"`
- `brew "p7zip"`
- `brew "telegram-downloader"`
- `brew "tesseract"`
- `brew "yt-dlp"`
- `npm "pake-cli"`

## Sublime Text

No Mac novo, executar `Install Package Control` pela paleta do Sublime.
O manifesto User declara Package Control e Codex; pacotes são obtidos pelo
Package Control, sem vendor no Git. Autenticar Codex CLI manualmente.
Codex plugin 1.160.0 informa testes com CLI 0.160.1; Homebrew pode atualizar o CLI.
Conferir compatibilidade antes de declarar a integração funcional. A restauração
visual não envia mensagens nem altera permissões, modelo ou autenticação.

## OpenLogi: teclado e mouse

O módulo `personal` já instala o OpenLogi. Abra o aplicativo com o Pebble Keys 2
K380s e o LIFT conectados para registrar suas identidades locais. Autorize
Acessibilidade e Monitoramento de Entrada quando o macOS solicitar.

A receita `macos/openlogi.json` define F5 e F8 sem Fn no K380s, mantendo as
demais teclas de função com Fn, e o botão Voltar do LIFT como **Control+R**.
As ações valem em todos os aplicativos e dependem do agente OpenLogi ativo.
F5 substitui a busca e F8 substitui o painel de emoji nessas teclas sem Fn.

Feche a janela do OpenLogi antes de aplicar e reabra o aplicativo depois:

```sh
python3 scripts/openlogi-settings.py plan
python3 scripts/openlogi-settings.py apply
open -a OpenLogi
```

O comando preserva outras preferências e comentários, não publica identidades
dos dispositivos e imprime o caminho de um journal privado antes da recarga.
A reaplicação não altera nada quando os ajustes já estão presentes. Dispositivos
ausentes ou duplicados e configurações concorrentes interrompem a aplicação.
O script modifica somente o arquivo; reabrir o OpenLogi recarrega os ajustes e
aplica o Fn Lock salvo. Não há alteração global do teclado do macOS.

Para desfazer, feche a janela do OpenLogi, use o journal impresso e reabra:

```sh
python3 scripts/openlogi-settings.py restore --journal '/caminho/impresso/journal.json'
open -a OpenLogi
```

O restore recusa sobrescrever alterações feitas depois. Ele restaura o arquivo;
se o backup não tinha preferência de Fn Lock, o firmware pode manter o último
estado. Nesse caso, ajuste o Fn Lock na interface para o estado anterior.
