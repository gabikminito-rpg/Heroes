#!/bin/bash
# todas.sh [ids...] : rehace las hojas, una heroina por proceso para no llenar la memoria
L=${@:-mary rider lana brisa astra garra ovillo brigid centella lienza atena lubu kagura thordis zenobia cipria apolonia adama susanoa sora rin yuzu tama mika pip nori kiko}
for i in $L; do NP=2 python3 saca.py $i || echo "FALLO $i"; done
