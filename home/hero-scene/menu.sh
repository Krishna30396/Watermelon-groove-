# All fourteen menu pictures: menu.sh <out folder> <size> <samples> [names]. Two at a time
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; h=$(dirname "$0"); D=$1; Z=$2; N=$3; shift 3
for n in ${@:-look show decide stop firstvisit before insurance membership languages married weekend weekdays opening findus}; do echo $n; done | xargs -P 3 -I{} sh -c "\"$B\" -b --factory-startup -P $h/menu.py -- $D/menu-{}.png $Z $N {} 3 > $D/menu-{}.log 2>&1"
grep -E 'Error|line [0-9]+, in <mod' $D/menu-*.log | grep -v CUEW; ls $D/menu-*.png
