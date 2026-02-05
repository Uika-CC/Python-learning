def list_while():
    my_list = ["it",'IT','heima']
    index = 0
    while index < len(my_list):
        element = my_list[index]
        print(f'列表里的元素是：{element}')
        index += 1
list_while()


def list_for():
    my_list = [1,2,3,4,5]
    for element in my_list:
        print(f'列表里的元素有：{element}')
list_for()