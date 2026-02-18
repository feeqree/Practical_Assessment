t = input()
n = []
for i in range(len(t)-1, -1, -1):
    n.append(t[i])
n = ''.join(n)
print(n)