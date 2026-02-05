#1查找元素的下表索引值 index   ps：如果被查找的元素不存在，就会报错
mylist = ['cast','it','py']
index = mylist.index('it')
print(f'it在列表中的下标索引值为：{index}')

#2 修改特定下标索引的值
mylist = ['cast','it','py']
mylist[0] = "我是被修改的元素"
print(f'新修改的列表是：{mylist}')

#3 插入新的元素 insert
mylist = ['cast','it','py']
mylist.insert(1,"我是被插入的元素")
print(f'插入新的元素后，列表为{mylist}')

#4 追加新的元素 append会把指定的元素(包括括号也会被加进去)添加在列表的末尾
mylist = ['cast','it','py']
mylist.append("我是新的元素")
print(f'追加了新的元素后的列表是：{mylist}')

#5 追加新的元素 extend可以添加多个元素在列表末尾
mylist = ['cast','it','py']
mylist2 = [1,2,3,4,5,6]
mylist.extend(mylist2)
print(f'追加了新的元素后的列表是：{mylist}')

#6 删除列表元素的两种方式：del pop
mylist = ['cast','it','py']

#6.1 用del去删除列表的元素
del mylist[0]
print(f'用del删除元素之后的结果是：{mylist}')

#6.2 用pop删除列表的元素  ps:pop会把删除的元素返回
mylist = ['cast','it','py']
new = mylist.pop(1)
print(f'用pop删除元素之后的结果是{mylist}，被删除的元素是：{new}')

#7 删除多个某元素在列表里的第一个匹配项 remove
mylist = ['cast','it','cast','it','py']
mylist.remove('it')
print(f'删除之后的结果是：{mylist}')

#8 清空列表
mylist = ['cast','it','py']
mylist.clear()
print(f'清空后的结果是：{mylist}')

#9 统计列表内某个元素的数量  count
mylist = ['cast','it','cast','it','py']
count = mylist.count("it")
print(f'it 在列表里的个数有{count}个')

#10 统计列表里元素的全部数量
mylist = ['cast','it','cast','it','py']
count = len(mylist)
print(f'列表有{count}个元素')