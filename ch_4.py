# i = 0
# while(i<60):
#     print("vedant")
#     i = i + 1  #its while loop

# for loop 
# s = ["vedant", 12, "rahul",1.22]
# for i in s:
#     print(i)


# s = ["vedant", 12, "rahul",1.22]
# for i in range(0,3):
#     print(i)

# a = int(input("input a number:"))  #by using for loop making a table 
# for i in range(1,11):
#     print(f"{a} * {i} = {a * i}")

# a = int(input("Enter a Number:"))    #by using for loop making a table 
# i = 1
# while(i<11):
#     print(f"{a} X {i} = {a * i}")
#     i += 1

n = int(input("Enter a number:"))
for i in range(1,n+1):
    print(" "*(n-i),end="")
    print("*"* (2*i-1),end="")
    print()

# n = int(input("Enter a number:"))
# for i in range(1,11):
#     print(f"{n} * {11 - i} = {n*(11-i)}")