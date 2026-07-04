#声明一个函数，传入一个列表，要求创建一个新列表，对原列表中的每一个值进行+10的操作，将结果放入新列表中，并返回。

'''
old_list = [1, 2, 3]

def ListAdd(list):
    new_list = []
    for item in list:
        new_list.append(item + 10)
    return new_list

def ListAdd(list,func):
    new_list = []
    for item in list:
        new_list.append(func(item))
    return new_list

v = ListAdd(old_list, lambda x: x + 10)
print(v)

v = map(lambda x:x + 10, old_list)
print(list(v))
'''


def fun():
    movies  = ["国产 : 流浪地球", "国产 : 飞驰人生", "欧美 : 驯龙高手", "欧美 : 死侍2"]

    def filter(array):
        temp = []
        for item in array:
            if (item.startswith("国产")):
                temp.append(item)
        return temp

    print(filter(movies))