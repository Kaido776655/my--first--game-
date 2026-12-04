import random

print("لعبة تخمين الرقم - صنع كايدو!")

secret = random.randint(1, 10)
print("اخترت رقم سري من 1 الى 10، حاول تخمنه!")

while True:
    guess = int(input("اكتب تخمينك: "))
    
    if guess == secret:
        print("صح عليك! فزت! انت بطل!")
        break
    elif guess < secret:
        print("الرقم السري اكبر! حاول مرة ثانية!")
    else:
        print("الرقم السري اصغر! حاول مرة ثانية!")
