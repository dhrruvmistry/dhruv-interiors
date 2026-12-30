#!/bin/zsh
# Renders new floors: view from above, then the slide-out film, for day, night, laptop and phone. ./floors.sh 8 9 10
# Safe to stop and run again. The building picture is shared, so it is not remade here (films.sh does that).
cd "${0:h}"; export CYCLES_CONCURRENT_STATES_FACTOR=${CYCLES_CONCURRENT_STATES_FACTOR:-0.2}
B() { caffeinate -i nice -n 5 /Applications/Blender.app/Contents/MacOS/Blender -b -P "$@" }
still() { [ -f work/f$FLOOR-$1-top-$2.done ] && return; for try in 1 2 3; do MODE=$1 B journey.py -- still top $2 $3 $4 > work/top-$FLOOR-$1.log 2>&1; grep -qa RENDERED work/top-$FLOOR-$1.log && { touch work/f$FLOOR-$1-top-$2.done; return; }; done; echo "FAILED top $FLOOR $1 $2"; }
film() { for try in 1 2 3 4 5; do MODE=$1 B journey.py -- film out $2 $3 14 > work/out-$FLOOR-$1.log 2>&1; grep -qa PAUSED work/out-$FLOOR-$1.log && { echo PAUSED; exit 1; }; grep -qa "ALL FRAMES" work/out-$FLOOR-$1.log && { echo "floor $FLOOR $1 $2 ready"; return; }; done; echo "FAILED film $FLOOR $1 $2"; }
for FLOOR in "$@"; do export FLOOR; for m in day night; do still $m 2560 1600 40; still $m 1200 2400 32; done; B encode.py -- day night >> work/encode.log 2>&1; echo "floor $FLOOR PLAN PICTURES READY"; done
[ -n "$STILLS" ] && exit
for FLOOR in "$@"; do export FLOOR; for m in day night; do film $m 1280 800; done; done
for FLOOR in "$@"; do export FLOOR; for m in day night; do film $m 720 1440; done; done
for FLOOR in "$@"; do export FLOOR; B encode.py -- day night >> work/encode.log 2>&1; done; echo ALL DONE
