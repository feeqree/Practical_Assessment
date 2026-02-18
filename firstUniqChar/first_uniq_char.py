t = input()
dct = {}
for i in t:
    if i in dct:
        dct[i] += 1
    else:
        dct[i] = 1
for key, value in dct.items():
    if value == 1:
        #print the first occurrence of the unique character
        print(key)
        break
else:
    print("None")