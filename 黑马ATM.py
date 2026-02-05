money = 50000
name = input("请输入您的姓名：")

def main():
    #print("----------------------------------------")
    print("-----------欢迎来到黑马ATM！---------------")
    #print("----------------------------------------")
    print("数字1：查询余额")
    print("数字2：存储余额")
    print("数字3：取出余额")
    print("数字0：退出系统")
    return input("请输入您的选择：")

def query():
    #if True:
       #print("-----------查询余额---------------")
    print(f"{name},您的存款剩余{money}元")

def saving(num):
    #num = input("请输入您要存入的金额：")
    global money
    money = money + num
    print(f"存款成功！您的余额剩余{money}元")

def check(num):
    global money
    money = money - num
    print("取出成功！您的余额剩余{money}元")

while True:
    key = main()
    if key == "1":
        query()
        continue
    elif key == "2":
        num = int(input("请输入需要存入的金额"))
        saving(num)
        continue
    elif key == "3":
        num = int(input("请输入需要取出的金额"))
        check(num)
        continue
    elif key == "0":
        break
    else:
        print("请输入正确的数字！")
        break
