x = int(input())
y = int(input())
division = 0 
remainder = 0
while x >= y:
    x -= y
    division += 1
remainder = x
print(division)
print(remainder)