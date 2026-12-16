def and_gate(a, b):
    c = ""
    for i in range(len(a)):
        if a[i] == "1" and b[i] == "1":
            c += "1"
        else:
            c += "0"
    return c


def or_gate(a, b):
    c = ""
    for i in range(len(a)):
        if a[i] == "1" or b[i] == "1":
            c += "1"
        else:
            c += "0"
    return c


def xor_gate(a, b):
    c = ""
    for i in range(len(a)):
        if a[i] == b[i]:
            c += "0"
        else:
            c += "1"
    return c