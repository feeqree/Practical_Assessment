n = list(map(int, input().split()))
largest = second_largest = float('-inf')
for num in n:
    if num > largest:
        second_largest = largest
        largest = num
    elif largest > num > second_largest:
        second_largest = num
print(second_largest)