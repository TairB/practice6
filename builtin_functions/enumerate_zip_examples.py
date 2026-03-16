names = ["A", "B", "C"]
scores = [90, 85, 88]

for i, name in enumerate(names):
    print(i, name)

for n, s in zip(names, scores):
    print(n, s)

print(len(names))
print(min(scores))
print(max(scores))
print(sum(scores))

x = "123"
y = int(x)
print(type(y))