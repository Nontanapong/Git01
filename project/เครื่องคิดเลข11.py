# สร้างฟังก์ชั่นก่อน


def บวก(a, b):
    return a + b


def ลบ(a, b):
    return a - b


def คูณ(a, b):
    return a * b


def หาร(a, b):
    if b == 0:
        print("ห้ามหารด้วย 0")
        return None
    return a / b


# สร้าง เครื่องกดคำนวณ

while True:
    print("โปรแกรมคิดเลข")
    print("1. บวก")
    print("2. ลบ")
    print("3. คูณ")
    print("4. หาร")
    print("5. ออก")

    choice = input("กรอกตัวเลือก: ")
    if choice == "5":
        print("ออกโปรแกรม")
        exit()
    elif choice not in {"1", "2", "3", "4"}:
        print("กรอก 1-4")
        continue

    try:  # สร้างกดเลข ใช้ try ป้องกัน error

        number1 = float(input(f"เลขตัวที่1: "))  # ใช้ float เพื่อสามารถ กรอกทศนิยมได้
        number2 = float(input(f"เลขตัวที่2: "))

        if choice == "1":
            answer = บวก(number1, number2)
        elif choice == "2":
            answer = ลบ(number1, number2)
        elif choice == "3":
            answer = คูณ(number1, number2)
        elif choice == "4":
            answer = หาร(number1, number2)

        print(f"คำตอบที่ได้คือ {answer}")

    except:
        print("กรอกแค่ตัวเลข")
