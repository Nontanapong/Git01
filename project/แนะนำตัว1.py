print("Test แนะนำตัว")

name = input("คุณชื่ออะไร: ")
print(f"สวัสดี {name}")

while True:
    self = input("คุณอยากรู้จักฉันมั้ย y/n : ")
    if self == "y":
        print("โอเคจะแนะนำตัว")
        break
    elif self == "n":
        print("เรื่องของมึง")
        exit()
    else:
        print("กรุณากรอก y/n")
        continue

name1 = "BasThungna"
age = 19
skills = ["guitar", "amulet", "snooker"]

print(f"ผมชื่อ {name1} \nอายุ {age} ปี")
for i in range(len(skills)):
    print(f"{i+1}. {skills[i]}")

while True:
    try:
        age1 = int(input("แล้วคุณอายุเท่าไหร่: "))
        break
    except:
        print("กรุณากรอกแค่ตัวเลข")
        continue

print("หัดเขียน python day 1 แนะนำตัว")
