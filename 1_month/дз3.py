numbers = [5,3,8,1]
numbers[0],numbers[3]=numbers[3],numbers[0]
print(numbers)




numbers1=[4, 7, 1, 9, 3]
numbers1.remove(max(numbers1))
print(max(numbers1))

numbers2 = [10, 20, 30, 40, 50]
for i in range(len(numbers2) - 1, -1, -1):
    if i % 2 == 0:
        numbers2.pop(i)

print(numbers2)


num = [1, 2, 3, 4]
num[0],num[1],num[2],num[3]=num[3],num[0],num[1],num[2]
print(num)


numbers = [1, 3, 2, 3, 1]
max_value = max(numbers)
indexes = [i for i, x in enumerate(numbers) if x == max_value]
print(indexes)