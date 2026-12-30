#!/bin/zsh
# ./j.sh MODE film|still|test SHOTS WIDTH HEIGHT SAMPLES [MOMENTS]   (keeps the Mac awake while it runs)
cd "${0:h}"; MODE=$1; export MODE; shift; L=work/j-$MODE-$1-$3x$4.log
caffeinate -i /Applications/Blender.app/Contents/MacOS/Blender -b -P journey.py -- "$@" > $L 2>&1; grep -aE 'Error|line [0-9]|not found|RENDERED' $L | sed 's/.*work.//' | tail -${TAIL:-14}
