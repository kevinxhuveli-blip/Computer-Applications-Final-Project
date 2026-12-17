def logic_gates():
    a = input("Enter binary number one: ")
    b = input("Enter binary number two: ")

    while any(i != "0" and i != "1" for i in a):
        a = input("Invalid input! Enter binary number one (only 0s and 1s): ")

    while any(i != "0" and i != "1" for i in b):
        b = input("Invalid input! Enter binary number two (only 0s and 1s): ")

    if len(a) > len(b):
        b = b.zfill(len(a))
    elif len(b) > len(a):
        a = a.zfill(len(b))

    print(f"a = {a}")
    print(f"b = {b}")
    
    gate_case_sensitive = input("Please enter a gate for the binary numbers(AND,OR,NOT,XOR,NAND,NOR,XNOR): ")
    gate = gate_case_sensitive.upper()
    c=""
    not_a=""
    not_b=""
    if gate == "AND":
        for i in range(len(a)):
            if a[i] == "1" and b[i] == "1":
                c += "1"
            else:
                c += "0"
        print(f"Result is {c}")

    
    elif gate == "OR" :
        for i in range(len(a)):
            if a[i] == "1" or b[i] == "1":
                c += "1"
            else: 
                c += "0"
        print(f"Result is {c}")

    elif gate == "NOT":
        for i in range(len(a)):
            if a[i] == "0":
                not_a += "1"
            else: not_a += "0"
        print(f"Result of not a is {not_a}")
        for i in range(len(a)):
                    if b[i] == "0":
                        not_b += "1"
                    else: not_b += "0"
        print(f"Result of not b is {not_b}")

    elif gate == "XOR":
        for i in range(len(a)):
            if a[i] == b[i]:
                c += "0"
            else: 
                c += "1"
        print(f"Result is {c}")

    elif gate == "NAND":
        for i in range(len(a)):
            if a[i] == "1" and b[i] =="1":
                c += "0"
            else:
                c += "1"
        print(f"Result is {c}")

    elif gate == "NOR":
        for i in range(len(a)):
            if a[i] == "1" or b[i] == "1":
                c += "0"
            else:
                c += "1"
        print(f"Result is {c}")

    elif gate == "XNOR":
        for i in range(len(a)):
            if a[i] == b[i]:
                c += "1"
            else:
                c += "0"
        print(f"Result is {c}")

    else:
        gate = input("Please enter one of the GIVEN gates for the binary numbers(AND,OR,NOT,XOR,NAND,NOR,XNOR):")


logic_gates()