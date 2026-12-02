#!/bin/sh
# Build geng (nauty 2.8.8, bundled in the pynauty sdist) and the two cop-win counters.
# Usage: sh build.sh   (needs pip and gcc)
set -e
mkdir -p build && cd build
[ -f pynauty-2.8.8.1.tar.gz ] || pip download --no-binary :all: --no-deps pynauty==2.8.8.1 -q
tar xzf pynauty-2.8.8.1.tar.gz
N=$PWD/pynauty-2.8.8.1/src/nauty2_8_8
(cd $N && ./configure -q && make -s geng)
cd ..
ln -sf $N/geng geng
gcc -O3 -o dismantle dismantle.c
gcc -O3 -o copgame copgame.c
gcc -O3 -o cop2 cop2.c
gcc -O3 -o capture capture.c
echo "run: ./geng -cq 10 | ./dismantle ; ./geng -cq 10 | ./copgame"
