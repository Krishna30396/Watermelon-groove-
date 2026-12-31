# Quick looks: test.sh <tag> <out folder>. Full scene small, plus one close-up, at the same time
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; h=$(dirname "$0"); D=$2; C=${3:-.12,.68,.85,.99}
("$B" -b --factory-startup -P $h/scene.py -- $D/$1.png 640 20 - 4 > $D/$1.log 2>&1) & ("$B" -b --factory-startup -P $h/scene.py -- $D/$1c.png 1500 28 $C 4 > $D/$1c.log 2>&1) & wait
grep -hE 'Error|DONE|REACH|line ' $D/$1.log $D/$1c.log | grep -v CUEW; python $h/view.py $D/$1.png $D/$1.jpg 900; python $h/view.py $D/$1c.png $D/$1c.jpg 1200
