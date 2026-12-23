#!/bin/bash
# rearma el juego local desde el index.html limpio
cd /home/claude/heroes && git show HEAD:index.html > index.html && cd skins_kit/animalitos/juego && python3 arma.py /home/claude/w/an/sal /home/claude/w/fx/game /home/claude/heroes/ && python3 mete_animal.py
