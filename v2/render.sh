C="/c/Program Files/Google/Chrome/Application/chrome.exe"
for f in "$@"; do n=${f%.html}; s=$(grep -o 'width="[0-9]*" height="[0-9]*"' $f | head -1 | grep -o '[0-9]*' | paste -sd,)
d=$(mktemp -d); "$C" --headless=new --disable-gpu --user-data-dir="$(cygpath -m $d)" --hide-scrollbars --force-device-scale-factor=3 --virtual-time-budget=6000 --window-size=$s --screenshot="$(cygpath -m $PWD)/$n.png" "file:///$(cygpath -m $PWD)/$f" 2>/dev/null
d=$(mktemp -d); "$C" --headless=new --disable-gpu --user-data-dir="$(cygpath -m $d)" --no-pdf-header-footer --virtual-time-budget=6000 --print-to-pdf="$(cygpath -m $PWD)/$n.pdf" "file:///$(cygpath -m $PWD)/$f" 2>/dev/null; done
