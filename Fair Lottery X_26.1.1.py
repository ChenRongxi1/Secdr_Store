import random

nus = input("请输入五位数，类如：11037:")
secret = random.randint(10000, 99999)
if nus == str(secret):
    print("恭喜中奖！")
else:
    print("很遗憾，未中奖")
    print("我偷偷告诉你，\n中奖号码是：")
    print(secret)
