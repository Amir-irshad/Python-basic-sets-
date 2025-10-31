#Check the type of variable assigned using input function

a = (input("Type to check your var:  "))
#b = int(input("Type to check your var "))
print("The Type of Var is:",type(a), a)


b = input("Enter something: ")
b = eval(b)
print("Type of variable is:", type(b))
