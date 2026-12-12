#!/bin/zsh
set -euo pipefail
ROOT=${0:A:h:h}

fetch_verified_app() {
 local url=$1 sha256=$2 destination=$3
 curl --proto '=https' --proto-redir '=https' -fsSL "$url" -o "$destination" || return 1
 if ! print -r -- "$sha256  $destination" | shasum -a 256 --check --status; then
  print -u2 "SHA-256 inesperado para $url"
  return 1
 fi
}

# Only absent bundles may be installed. Preserve partial installs for recovery.
app_installed() {
 local bundle=$1 executable
 [[ -e $bundle || -L $bundle ]] || return 1
 if executable=$(/usr/bin/plutil -extract CFBundleExecutable raw -o - "$bundle/Contents/Info.plist" 2>/dev/null) &&
    [[ -n $executable && $executable != */* && -f "$bundle/Contents/MacOS/$executable" && -x "$bundle/Contents/MacOS/$executable" ]]; then
  return 0
 fi
 print -u2 "Instalação incompleta em $bundle. Repare o app ou mova-o para backup antes de repetir."
 exit 1
}

install_lacuna_web_pki() (
 if app_installed /Applications/WebPKI.app; then
  print 'Web PKI nativo já instalado.'
  return 0
 fi

 local endpoint checksum
 case $(uname -m) in
  arm64) endpoint=setup-mac-arm64; checksum=8e069e5b4a99adfe75dd27c28d08c6aa59ac614a47303081561a63f8f7a468e7;;
  x86_64) endpoint=setup-mac; checksum=c62dafb8ee1a7c0617f1daed108c6d1e02e6b3f9ed29d8f88dea1504b3f0454d;;
  *) print -u2 'Arquitetura sem pacote Web PKI neste módulo.'; return 1;;
 esac
 local work
 work=$(mktemp -d "${TMPDIR:-/tmp}/dotfiles-webpki.XXXXXXXX")
 trap 'rm -rf -- "$work"' EXIT
 fetch_verified_app "https://get.webpkiplugin.com/Downloads/2.17.0/$endpoint" "$checksum" "$work/WebPKI.pkg" || return 1
 sudo /usr/sbin/installer -pkg "$work/WebPKI.pkg" -target / || return 1
 app_installed /Applications/WebPKI.app || return 1
)

install_agentes_chat() (
 if app_installed /Applications/agentes.chat.app || app_installed "$HOME/Applications/agentes.chat.app"; then
  print 'agentes.chat já instalado.'
  return 0
 fi

 local work staging='' mounted=0 version=0.9.5
 work=$(mktemp -d "${TMPDIR:-/tmp}/dotfiles-agentes.XXXXXXXX")
 trap '
  [[ -z $staging ]] || rm -rf -- "$staging"
  if (( mounted )); then hdiutil detach "$work/mount" || exit 1; fi
  rm -rf -- "$work"
 ' EXIT
 fetch_verified_app "https://github.com/agentes-chat/agentes-chat/releases/download/desktop-v$version/agentes_${version}_universal.dmg" \
  4d01f0ae4e338c9a8cde948b2f232435b5ac32821fbc060048f99de952559336 "$work/agentes.dmg" || return 1
 mkdir "$work/mount" || return 1
 hdiutil attach -readonly -nobrowse -mountpoint "$work/mount" "$work/agentes.dmg" || return 1
 mounted=1
 staging=$(mktemp -d /Applications/.dotfiles-agentes.XXXXXXXX) || return 1
 ditto "$work/mount/agentes.chat.app" "$staging/agentes.chat.app" || return 1
 app_installed "$staging/agentes.chat.app" || return 1
 xattr -w com.apple.quarantine "0081;$(printf '%x' "$(date +%s)");dotfiles;" "$staging/agentes.chat.app" || return 1
 mv -n "$staging/agentes.chat.app" /Applications/ || return 1
 app_installed /Applications/agentes.chat.app || return 1
)

if ! xcode-select -p >/dev/null 2>&1; then
 xcode-select --install
 print -u2 'Conclua a instalação de Command Line Tools e execute novamente.'
 exit 1
fi
if ! command -v brew >/dev/null; then
 if [[ -x /opt/homebrew/bin/brew ]]; then eval "$(/opt/homebrew/bin/brew shellenv)"; else
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
  eval "$(/opt/homebrew/bin/brew shellenv)"
 fi
fi
brew bundle --file="$ROOT/Brewfile"
for module in "$@"; do
 case $module in personal|development|security|cloud|media) ;; *) exit 2;; esac
 brew bundle --file="$ROOT/modules/$module/Brewfile"
 if [[ $module == personal ]]; then
  install_lacuna_web_pki
  install_agentes_chat
 fi
done
