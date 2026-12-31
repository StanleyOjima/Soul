cd /home/claude/cs/ex
python3 lift.py mon 2160 2029 40 lift-shut.png 0; touch shut.ok
python3 lift.py mon 2400 1350 48 lift-wide.png; touch wide.ok
python3 lift.py monp 1200 1756 44 lift-tall.png; touch tall.ok
