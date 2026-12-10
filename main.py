import os
s = "Make each 7-day check-in streak mint a badge friends can revive once free, so one missed day becomes a social mint and a reason to return."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(s)
print(s)
