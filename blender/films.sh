#!/bin/zsh
# Renders one floor: its pictures, then its films. FLOOR=7 ./films.sh
# Safe to stop and run again: finished work is kept, and a frame that fails is tried again.
cd "${0:h}"; export FLOOR=${FLOOR:-7}
# Blender takes about 5 GB of working memory by default, which makes a 16 GB Mac swap and run 4-10x slower. This caps it; the picture is the same.
export CYCLES_CONCURRENT_STATES_FACTOR=${CYCLES_CONCURRENT_STATES_FACTOR:-0.2}
B() { caffeinate -i nice -n 5 /Applications/Blender.app/Contents/MacOS/Blender -b -P "$@" }
ROOMS=living,dining,main,kitchen,seva,daughter,parents,guest,entrance,main-bath,daughter-bath,parents-bath,common-bath
still() { [ -f work/f$FLOOR-$1-$2-$3.done ] && return; for try in 1 2 3; do MODE=$1 B journey.py -- still $2 $3 $4 $5 >> work/films-$1.log 2>&1; [ $(tail -40 work/films-$1.log | grep -ac RENDERED) -gt 0 ] && { touch work/f$FLOOR-$1-$2-$3.done; return; }; done; }
film() { for try in 1 2 3 4 5; do : > work/films-$1.log; MODE=$1 B journey.py -- film $2 $3 $4 14 >> work/films-$1.log 2>&1; grep -qa PAUSED work/films-$1.log && { echo PAUSED; exit 1; }; grep -qa "ALL FRAMES" work/films-$1.log && break; done; echo "$1 $2 $3 ready"; }
for m in day night; do still $m building,top 2560 1600 40; still $m building,top 1200 2400 32; done; B encode.py -- day night >> work/encode.log 2>&1; echo STILLS READY
for m in day night; do film $m out 1280 800; done; for m in day night; do film $m out 720 1440; done
[ -n "$ROOMFILMS" ] && for m in day night; do film $m $ROOMS 1280 800; done   # optional: the camera drops into each room
B encode.py -- day night >> work/encode.log 2>&1; echo ALL DONE
