# def greeting():
#     print("Hello, welcome to the decorator demo!")

# print(greeting)

# greeter = greeting


# def greeting_decorator(func):
#     def wrapper_func():
#         print("Before Greeting")
#         func()
#         print("After Greeting")
#     return wrapper_func


# # decorator calling
# my_greeting = greeting_decorator(greeting)
# print(my_greeting())

# #short hand decorator calling
# @greeting_decorator
# def short_greeting():
#     print("Hello, welcome to the short decorator demo!")

# print(short_greeting())



class Student:
    pass

s1 = Student()
s2 = Student()
s1 = s2
print("s1:", id(s1))
print("s2:", id(s2))

s1 = s2
s1.name = "Glory"

print("s1.name:", s1.name)

print("Does s2 have name?", hasattr(s2, "name"))