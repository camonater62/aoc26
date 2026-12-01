import os

dirs = os.listdir(os.getcwd())
dirs = [d for d in dirs if d.startswith("day")]
highest = max(int(d[3:]) for d in dirs)
current = highest + 1

os.mkdir(f"day{current}")
os.system(f"code day{current}/day{current}.py")
os.system(f"code day{current}/day{current}.example")
os.system(f"code day{current}/day{current}.input")
