#!/bin/zsh
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
cd -- "${0:A:h}" || exit 1
python3 ./wled-flashen.py 1
printf '\nZum Schließen ENTER drücken.'
read -r
