'''
元组中的内容不可以被修改

tu = (123, 45, "456,", "hello", "tom", True)
print(tu)
'''

#字典 key-vaule
dic = {"name": "张飞", "age": "31", "hometown": "涿州", "weapon": "蛇矛"}

print(dic)
print(type(dic))

#获取某一个key对应的值，可以用索引
print(dic["name"])

#默认情况下for循环获取key
for item in dic:
    print(item)

print(dic.keys())

for item in dic.keys():
    print(item)

for item in dic.values():
    print(item)

for item in dic.items():
    print(item)

print(dic.get('name'))

#类似c语言的结构体
#通过fromkeys创建一个字典
v = dict.fromkeys(["a", "b", "c"])
print(v)

v = dict.fromkeys(["a", "b", "c"], 123)
print(v)

