# Funniest Autocorrect Fail entry
import os

line = "Sorry I'm late — autocorrect changed 'traffic' to 'giraffe,' so I've spent twenty minutes explaining myself to a very confused zookeeper."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
