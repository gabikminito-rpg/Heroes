#!/bin/bash
# h.sh id alto [HOJA:a-b:paso ...] : hoja de revision cortada en partes fotos/p0.png, p1.png...
rm -f fotos/p[0-9]*.png fotos/x.png; i=$1; h=$2; shift 2
python3 hj.py $i "$@" && python3 parte.py $i $h
