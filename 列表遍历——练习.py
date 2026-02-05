my_list = [1,2,3,4,5,6,7,8,9,10]
new_list = []
def func_while():
    index = 0
    while index < len(my_list):
        element = my_list[index]
        if element % 2 == 0:
            new = new_list.append(element)
        index += 1
    print(f'列表里的偶数有{new_list}')

func_while()

my_list_1 = [1,2,3,4,5,6,7,8,9,10]
new_list_1 = []
def func_for():
    for element in my_list_1:
        if element % 2 ==0:
            new_list_1.append(element)
    print(f'列表里的偶数有{new_list_1}')

func_for()