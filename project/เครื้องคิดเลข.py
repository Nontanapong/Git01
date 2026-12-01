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


while True:
    print("โปรแกรมเครื่องคิดเลข")
    print("1. บวก")
    print("2. ลบ")
    print("3. คูณ")
    print("4. หาร")
    print("5. ออก")

    choice = input("เลือกเมนู: ")

    if choice == "5":
        print("ออกโปรแกรม")
        exit()

    if choice not in {"1", "2", "3", "4"}:
        print("เลือกใหม่")
        continue

    try:
        num1 = float(input("เลขตัวที่1: "))
        num2 = float(input("เลขตัวที่2: "))

        if choice == "1":
            result = บวก(num1, num2)
        elif choice == "2":
            result = ลบ(num1, num2)
        elif choice == "3":
            result = คูณ(num1, num2)
        elif choice == "4":
            result = หาร(num1, num2)
        if result is not None:
            print(f"ผลลัพธ์ = {result}")

    except:
        print("กรอกแค่ตัวเลข")
