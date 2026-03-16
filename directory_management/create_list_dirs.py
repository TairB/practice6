import os

os.makedirs("test_dir/sub_dir", exist_ok=True)

with open("test_dir/file1.txt", "w") as f:
    f.write("test")

print(os.getcwd())

files = os.listdir("test_dir")
for f in files:
    print(f)