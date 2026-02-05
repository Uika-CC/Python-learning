age = [21,25,21,23,22,20]
new_1 = age.append(31)
print(f'追加31之后的列表是：{age}')
new_2 = [29,33,30]
age.extend(new_2)
print(f'追加之后的结果是：{age}')
one = age.pop(0)
print(f'取出的第一个元素是：{one}')
last = age.pop(-1)
print(f'最后一个元素是：{last}')
print(age)
index = age.index(31)
print(f'元素31在列表里的位置是：{index}')