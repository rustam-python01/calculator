while True:
    print(" CALCULATOR ")
    print("Amallar: +  -  *  /")
    print("Chiqish uchun: exit yoz")

    amal = input("Amalni tanla: ")

    if amal == "exit":
        print("Dastur tugadi")
        break

    if amal in ["+", "-", "*", "/"]:
        try:
            a = float(input("1-son: "))
            b = float(input("2-son: "))

            if amal == "+":
                print("Natija:", a + b)
            elif amal == "-":
                print("Natija:", a - b)
            elif amal == "*":
                print("Natija:", a * b)
            elif amal == "/":
                if b == 0:
                    print("0 ga bo‘lish mumkin emas")
                else:
                    print("Natija:", a / b)

        except ValueError:
            print("Faqat son kiriting!")
    else:
        print("Noto‘g‘ri amal")