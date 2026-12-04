# def functionName(list of parameters):
#     function body here

def sayHello(name):
    print("Hello", name)

def sayCheese():
    print("Cheeeeeeeese!")

def gimmieFive():
    return 5

def printFive():
    print("5")

def max(num1, num2):
    if num1 > num2:
        result = num1
    else:
        result = num2
    return result



def sum(i1, i2):
    result = 0
    for i in range(i1, i2+1):
        result += i
    return result

def main():

    print(5 * gimmieFive())
    print(5 * printFive())

    # name = input("What is your name? ")
    # sayHello(name)
    # sayCheese()
    # print("Here's 5...", gimmieFive())
    #
    # print("Sum from 1 to 10 is", sum(1,10))
    # print("Sum from 20 to 37 is", sum(20,37))
    # print("Sum from 35 to 49 is", sum(35,49))
    #
    # larger = max(3,4)
    #
    # print(larger)
    # print(max(3,4))

    #z = sum(0,100)
    # z = z + 10
    #y = z + sum(30,40)
    #print(y)

main()


# for i in range(0,10+1):
#     print(i)


# sum = 0
# for i in range(1,11):
#     sum += i
# print("Sum from 1 to 10 is ", sum)
#
# sum = 0
# for i in range(20,38):
#     sum += i
# print("Sum from 20 to 37 is", sum)
#
# sum = 0
# for i in range(35, 50):
#     sum += i
# print("Sum from 35 to 49 is", sum)