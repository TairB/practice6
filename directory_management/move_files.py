import shutil
import os

os.makedirs("dest", exist_ok=True)

with open("sample.txt", "w") as f:
    f.write("move test")

if os.path.exists("sample.txt"):
    shutil.move("sample.txt", "dest/sample.txt")