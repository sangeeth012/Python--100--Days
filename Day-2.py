# #print(len(str(12454)))
#
# #Data types
# #1) string
# #2)integer
# #3)float
# #4) Boolean
#
# #So this method of pulling out a particular element from a string is called subscripting and the number
# # in between the square brackets determine which character you are going to pull out
# print("hello"[0]) # taking first character from string
# print("hello"[4])# Taking last character from string
# # so instead of specifing the position as a positive number, you can also use a negative number
# print("hello"[-1])
# print("hello"[-2])
#
# print("12345" + "56789")# string concatenation # string datatype
# print(1234+1234) # adding # integer data type
# print(1234_567_890)
#
# #string
# print("1234" +  "56789")
#
# #large integers
# print(123+456)
#
# #float = Floating point number
# print(3.223)
# print(type(3.3345))
#
# #Bollean
# print(True)
# print(False)
#print("*****************************")
#Type error ,type checking and type conversion
# print(len("2345"))
# print("write out 4 types checks to print all 4 data types")
# print(type("hello"))
# print(type(2323))
# print(type(23.234))
# print(type(True))
#
# Make this line of code run without errors
#print("number of letters in your name :" + str(len((input("enter your name")))))
#print("*****************************")
#mathematical operation
# print(123+456)
# print(7-5)
# print(3*5)
# print(6/3)
# print(type(6/3))
# print(6//3)
# print(type(6//3))
# print(type(5//3))
# print(2**2)
# print(2**3)
# print(2**4)

# it basically states the order of priority is parentheses ,exponents multiplication ,division,addition ,sub
# ()
#**
#*
#/
#+
#-
# print("****")
# print(3*3 +3 /3 -3)
#
weight = float(input("enter the weight"))
height = float(input("enter the height"))
bmi = weight / (height ** 2)
#Bmi = weight/height ** 2
print(bmi)


