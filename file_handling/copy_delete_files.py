import shutil
import os

with open("sample.txt", "w") as f:
    f.write("Backup test\n")

shutil.copy("sample.txt", "backup.txt")

if os.path.exists("backup.txt"):
    os.remove("backup.txt")