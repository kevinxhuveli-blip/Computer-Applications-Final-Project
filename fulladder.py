from adder_gates import and_gate , or_gate , xor_gate
a = input("Please enter the first one bit integer(a 0 or a 1): ")
while a != "0" and a != "1":
    a = input("Please enter the first bit integer(ONLY a 0 or a 1): ")
b = input("Please enter the second bit integer(a 0 or a 1): ")
while b != "0" and b != "1":
    b = input("Please enter the second bit integer(ONLY a 0 or a 1): ")
c_in = input("Please enter the carry in one bit integer(a 0 or a 1): ")
while c_in != "0" and c_in != "1":
    c_in = input("Please enter the carry in one bit integer(ONLY a 0 or a 1): ")
result=""

xor_gate_1 = xor_gate(a , b)
xor_gate_2 = xor_gate(xor_gate_1 , c_in)
sum = xor_gate_2

and_gate_1 = and_gate(a , b)
and_gate_2 = and_gate(xor_gate_1 , c_in)
or_gate_1 = or_gate(and_gate_1 , and_gate_2)
carry = or_gate_1

result += carry + sum
print("-----------------------------------------------")
print(f"a is {a}")
print(f"b is {b}")
print(f"Carry in is {c_in}")
print(f"{a} + {b} with a carry in of {c_in} is {result}")
print("-----------------------------------------------")





