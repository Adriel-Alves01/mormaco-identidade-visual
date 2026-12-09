C="/c/Program Files/Google/Chrome/Application/chrome.exe"
D=$(mktemp -d); H="$D/p.html"; I=$(cygpath -m "$(realpath $1)")
echo "<html><body style='margin:0;background:$5'><img src='file:///$I' style='width:$3px;height:$4px;display:block'></body></html>" > "$H"
"$C" --headless=new --disable-gpu --user-data-dir="$(cygpath -m $D)/u" --hide-scrollbars --window-size=$3,$4 --virtual-time-budget=5000 --screenshot="$(cygpath -m "$(realpath -m $2)")" "file:///$(cygpath -m $H)" 2>&1 | tail -2
