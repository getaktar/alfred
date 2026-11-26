#!/bin/zsh
# Uploads with the aktar command, copies the link(s) and prints the text of
# the notification Alfred shows. Only links ever reach the clipboard.
#   upload.sh ::clipboard     the file or image on the clipboard
#   upload.sh <url>           a link picked from the history list
#   upload.sh <file>...       files (the file action and the hotkey)
source "${0:A:h}/aktar-path.sh"
emulate -L zsh

if [[ $# -eq 1 && "$1" == http*://* ]]; then
  print -rn -- "$1" | pbcopy
  print -rn -- "Link copied: $1"
  exit 0
fi

if ! bin=$(aktar_bin); then
  print -rn -- "Install the aktar command first: brew install getaktar/tap/aktar-cli, then aktar login"
  exit 0
fi
# The Homebrew install brings its own Node; an npm install needs node on the PATH.
export PATH="${bin:h}:/opt/homebrew/bin:/usr/local/bin:$PATH"

if [[ "$1" == "::clipboard" ]]; then
  links=$("$bin" upload --clipboard 2>/tmp/aktar-alfred-$$.err)
else
  links=$("$bin" upload -- "$@" 2>/tmp/aktar-alfred-$$.err)
fi
code=$?
problem=$(<"/tmp/aktar-alfred-$$.err"); rm -f "/tmp/aktar-alfred-$$.err"

if [[ $code -ne 0 || -z "$links" ]]; then
  print -rn -- "Couldn't upload: ${problem#aktar: }"
  exit 0
fi
print -rn -- "$links" | pbcopy
lines=("${(@f)links}"); count=${#lines}
if (( count == 1 )); then print -rn -- "Link copied: $links"; else print -rn -- "$count links copied"; fi
