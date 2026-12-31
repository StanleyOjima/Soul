cd /home/claude/cs/ex
python3 lift.py mon 2160 2029 56 lift-card.png
for i in $(seq 0 23); do python3 lift.py mon 1440 1353 20 dr/$(printf %02d $i).png $(python3 -c "t=$i/24;print(t*t*(3-2*t))"); done
touch dr/ok
python3 lift.py mon 2400 1350 56 lift-wide.png
python3 lift.py monp 1200 1756 48 lift-tall.png; touch tall.ok
