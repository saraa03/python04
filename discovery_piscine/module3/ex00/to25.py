numeric_variable = int(input("Enter a number less than 25\n"))

if numeric_variable > 25 : 
 print("Error")
else:
  while numeric_variable <= 25: 
   print ("Inside the loop, my variable is ", numeric_variable)
   numeric_variable += 1