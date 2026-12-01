import os

dirs = os.listdir(os.getcwd())
dirs = [d for d in dirs if d.startswith("day")]
highest = max(int(d[3:]) for d in dirs) if len(dirs) > 0 else 0
current = highest + 1

os.mkdir(f"day{current}")
os.chdir(f"day{current}")

files = ["solution.py", "example", "input"]

for f in files:
    os.system(f"touch {f}")
    os.system(f"code {f}")
