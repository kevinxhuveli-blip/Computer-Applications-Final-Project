from adder_gates import and_gate , xor_gate
a = input("Please enter the first one bit integer(a 0 or a 1): ")
while a != "0" and a != "1":
    a = input("Please enter the first bit integer(ONLY a 0 or a 1): ")
b = input("Please enter the second bit integer(a 0 or a 1): ")
while b != "0" and b != "1":
    b = input("Please enter the second bit integer(ONLY a 0 or a 1): ")
result=""
sum = xor_gate(a , b)
carry = and_gate(a , b)
result += carry + sum
print(f"a = {a}")
print(f"b = {b}")
print(f"Sum is {sum}")
print(f"Carry is {carry}")
print(f"{a} + {b} is {result}")

