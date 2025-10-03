a = 25
b = 14

def swap():
    global a, b
    a, b = b, a


swap()
print("a =", a)
print("b =", b)