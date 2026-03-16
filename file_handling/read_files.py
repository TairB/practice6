f = open("sample.txt", "r")
content = f.read()
print(content)
f.close()

f = open("sample.txt", "r")
line = f.readline()
print(line)
f.close()

f = open("sample.txt", "r")
lines = f.readlines()
for l in lines:
    print(l.strip())
f.close()