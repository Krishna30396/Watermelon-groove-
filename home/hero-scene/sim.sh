# Dress the crew: sim.sh <log folder> [names]
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; h=$(dirname "$0"); D=$1; shift
for n in ${@:-mid left right side}; do SIM=$n timeout 280 "$B" -b --factory-startup -P $h/scene.py -- x 100 1 - 2 2>&1 | tr -d '\r' > $D/sim-$n.log & done; wait; cd $D; for n in ${@:-mid left right side}; do grep -hE 'Error|CLOTH|REACH|FLIP|line ' sim-$n.log; done
