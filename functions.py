def fun1(x, y, z):
    print("x的值为:" + str(x))
    print("y的值为:" + str(y))
    print("z的值为:" + str(z))

fun1(5, 6, 7)

#再调用函数时，可以改变参数的位置，不一定按照默认的位置
fun1(y = 7, x = 5, z = 3)

#在声明函数时，可以给参数设置默认值,可以改变，但不改就按默认值
def fun2(x = True, y = False):
    print(x)
    print(y)

fun2()#不改
fun2(x = False)#修改

