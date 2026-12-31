# All five card pictures: care.sh <out folder> <size> <samples> [names]. Two at a time
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; h=$(dirname "$0"); D=$1; Z=$2; N=$3; shift 3
for n in ${@:-crowns aligners guards cleanings emergencies}; do echo $n; done | xargs -P 3 -I{} sh -c "\"$B\" -b --factory-startup -P $h/care.py -- $D/care-{}.png $Z $N {} 3 > $D/care-{}.log 2>&1"
grep -E 'Error|line [0-9]+, in <mod' $D/care-*.log | grep -v CUEW; ls $D/care-*.png
