# data = int(input("Enter a number 'a':- "))
# data1 = int(input("Enter a number 'r':- "))
# i = 10
# for gp in range(i):
#     print(data *(data1**gp))

# data = int(input("Enter first element 'a':- "))
# data1 = int(input("Enter common difference 'd':- "))

# repeat = int(input("how many element you want ? :- "))

# for i in range(repeat):
#     print(data, "+", i*data1, "=" ,(data+(i*data1)))


# i want to print 4 names taken input from the users in the form of list.

iteration = int(input("how many names you want to enter :- "))
name_list = []

for out in range(1, iteration+1):
    name = input("Enter name :- ")
    name_list.append(name)

# print(f"{out} . {name_list}")
print(name_list)
