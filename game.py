import random

print("لعبة حجر ورقة مقص - صنع كايدو!")

choices = ["حجر", "ورقة", "مقص"]
computer = random.choice(choices)
player = input("اختار حجر / ورقة / مقص: ")

print("الكمبيوتر اختار:", computer)
print("انت اخترت:", player)

if player == computer:
    print("تعادل!")
elif player == "حجر" and computer == "مقص":
    print("فزت! انت بطل!")
elif player == "ورقة" and computer == "حجر":
    print("فزت! انت بطل!")
elif player == "مقص" and computer == "ورقة":
    print("فزت! انت بطل!")
else:
    print("خسرت! حاول مرة ثانية!")
