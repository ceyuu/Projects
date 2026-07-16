def define_operator(num1, num2, operator):
    if operator == "+":
        answer = num1+num2
        return answer
    elif operator == "-":
        answer = num1-num2
        return answer
    elif operator == "*" or operator == "x":
        answer = num1*num2
        return answer
    elif operator == "/":
        answer = num1/num2
        return answer
    else:
        return -1

while True:
    print("=== Welcome to Baby Abacus ===")
    print("Hi! I'm Baby Abacus ₍₍⚞(˶>ᗜ<˶)⚟⁾⁾")
    print("Sowy but my mama only teached me addition, subtraction, multiplication and division with only 2 numbers (,; ⩌ ;,)")
    while True:
        try:
            num1 = float(input("Enter first number: "))
            break
        except:
            print("Must enter a number to operate ( ◡̀_◡́)ᕤ")
    while True:
        operator = input("Enter operator: ")
        if operator not in ("+", "-", "*", "/", "x"):
            print("Must enter an arithmethic operator ( ◡̀_◡́)ᕤ")
            continue
        break
    while True:
        try:
            num2 = float(input("Enter second number: "))
            break
        except:
            print("Must enter a number to operate ( ◡̀_◡́)ᕤ")
    answer = define_operator(num1, num2, operator)
    if answer != -1:
        print()
        print(f"I got you! ( ˉ꒳ˉ)✧ ---> {answer:.2f} ₊⊹")
        print()
        continue
    print("Unable to calculate, must enter an arithmethic operator ( ◡̀_◡́)ᕤ")
    continue