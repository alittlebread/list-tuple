import random

pool = {
    "金": ["雷电将军", "钟离", "纳西妲", "芙宁娜"],
    "红": ["香菱", "行秋", "班尼特", "菲谢尔", "砂糖"],
    "蓝": ["冷刃", "讨龙英杰谭", "黎明神剑", "黑缨枪"]
}

gold_pity = 0
red_pity = 0

result_count = {
    "金": 0,
    "红": 0,
    "蓝": 0
}


def draw_one():
    global gold_pity, red_pity

    gold_pity += 1
    red_pity += 1

    if gold_pity >= 90:
        level = "金"
    else:
        gold_rate = 0.006

        if gold_pity >= 70:
            gold_rate += (gold_pity - 69) * 0.06

        r = random.random()

        if r < gold_rate:
            level = "金"
        else:
            if red_pity >= 10:
                level = "红"
            else:
                red_rate = 0.051
                r = random.random()

                if r < red_rate:
                    level = "红"
                else:
                    level = "蓝"

    item = random.choice(pool[level])

    if level == "金":
        gold_pity = 0
        red_pity = 0
    elif level == "红":
        red_pity = 0

    result_count[level] += 1

    return level, item


def draw(times):
    print(f"\n开始 {times} 抽：")

    for i in range(1, times + 1):
        level, item = draw_one()

        if level == "金":
            print(f"第 {i} 抽：★★★★★ 金色！你抽到了 {item}")
        elif level == "红":
            print(f"第 {i} 抽：★★★★ 红色！你抽到了 {item}")
        else:
            print(f"第 {i} 抽：蓝色，获得 {item}")


def show_result():
    total = result_count["金"] + result_count["红"] + result_count["蓝"]

    print("\n===== 抽卡统计 =====")
    print("总抽数：", total)
    print("金色数量：", result_count["金"])
    print("红色数量：", result_count["红"])
    print("蓝色数量：", result_count["蓝"])

    if total > 0:
        print("金色概率：", result_count["金"] / total)
        print("红色概率：", result_count["红"] / total)
        print("蓝色概率：", result_count["蓝"] / total)


while True:
    print("\n===== 抽奖模拟器 =====")
    print("1. 单抽")
    print("2. 十连抽")
    print("3. 自定义抽数")
    print("4. 查看统计")
    print("5. 退出")

    choice = input("请选择：")

    if choice == "1":
        draw(1)

    elif choice == "2":
        draw(10)

    elif choice == "3":
        n = int(input("请输入抽数："))
        draw(n)

    elif choice == "4":
        show_result()

    elif choice == "5":
        print("退出抽奖模拟器")
        break

    else:
        print("输入错误，请重新选择")