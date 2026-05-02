
# Scope(Namespaces)

username = "chaiaurcode"

def func():
    username = "chai"
    print(username)
    
print(username)
func()


x = 99

def func2(y):
    z = x + y
    return z

result = func2(1)
print(result)

'''   # Never override the value of global variables
def func3():
    global x
    x = 88
    
func3()
print(x)  '''


def f1():
    x = 88   # if it is missing then it find globally
    def f2():
        print(x)
    f2()
f1()        




# Closure(Bag theory) ? factory function

def f3():
    x = 12
    def f4():
        print(x)
    return f4
myResult = f3()
myResult()



def chaicoder(num):
    def actual(x):
        return x ** num
    return actual

f = chaicoder(2)
g = chaicoder(3)

print(f)
print(g)

print(f(2))
print(g(3))

        