#!/bin/zsh
# Usage: ./run.sh SHOT [WIDTH HEIGHT SAMPLES]
cd "${0:h}"; mkdir -p work
/Applications/Blender.app/Contents/MacOS/Blender -b -P shoot.py -- "$@" > "work/$1.log" 2>&1
grep -E "Error|Traceback|File \"/Users|RENDERED|BUILT" "work/$1.log" | head -20
