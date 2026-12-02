#!/bin/sh
cd "$(dirname "$0")"
b=$1; steps=$2
mkdir -p brent cert
./brent 4 $b 2000000 $steps > brent/4_$b.txt 2>&1
line=$(grep " CYCLE " brent/4_$b.txt)
if [ -n "$line" ]; then
  l=$(echo "$line" | sed 's/.* l=\([0-9]*\).*/\1/')
  p=$(echo "$line" | sed 's/.* p=\([0-9]*\).*/\1/')
  q=$(echo "$line" | sed 's/.* q=\([0-9]*\).*/\1/')
  ./cert2 4 $b $l $p $q 2000000 > cert/4_$b.txt 2>&1
fi
echo "done $b"
