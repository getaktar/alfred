#!/bin/zsh
# Finds the aktar command. Alfred starts scripts with a short PATH, so the
# usual install places are searched too, and the workflow's "aktar_path"
# setting wins when it's set.
aktar_bin() {
  if [[ -n "$aktar_path" && -x "$aktar_path" ]]; then print -r -- "$aktar_path"; return; fi
  local candidate
  for candidate in /opt/homebrew/bin/aktar /usr/local/bin/aktar "$HOME/.npm-global/bin/aktar" "$HOME/.local/bin/aktar" "$(command -v aktar 2>/dev/null)"; do
    if [[ -n "$candidate" && -x "$candidate" ]]; then print -r -- "$candidate"; return; fi
  done
  return 1
}
