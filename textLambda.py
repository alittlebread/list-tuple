'''
Lambda表达式:
lamdba(参数，返回值)
匿名内部类

'''
#传入一个参数x，返回x的平方
def fun1(x):
    return x ** 2
print(fun1(2))

#等价于上面的
fun = lambda x : x ** 2
print(fun(2))

fun2 = lambda x, y : x + y
print(fun2(5,6))