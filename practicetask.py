#day2.py
#1
# Purpose: This script demonstrates the use of single-line
#          and multi-line comments in Python.

"""
This is a multi-line comment 
Purpose of the Script:
 To display basic personal information
 To show how comments help explain code
"""
#2
#age = 77
#employee_name = "nikhiljagga"
#print("integer", age)
#print("string", employee_name)

#3
#print("*")
#print("**")
#print("***")
#print("****")
#print("*****")

#4 single line comment
#num_1 = 35
#num_2 = 45
#result = num_1 + num_2
#print(result)

'''
a bove code is used to perform a addition operation
num_1 is a variable it contains a value 35
num_2 is a variable it contains a value 45
later, in next line performed addition operation by using + operator
result has been displayed by using print statement

'''
#5
#age = 24
#height = 6.1
#student_name ="Nikhil"
#print(age)
#print(height)
#print(student_name)

#6
#discount = 45
#print(discount)
#print(type(discount))

#7
#employee_id = 10
#person_age = 10
#print(employee_id)
#print(person_age)

#8
#age = 35
#age_int = int(age)
#print(age)
#print(type(age))

#9
#first_name = "msdhoni"
#second_name = "virat"
#print(first_name + second_name)

# end of practice task day.1


#########################################################################
# day 3 practice task jan 5th

# 1.python program that prints your name
#print("nikhiljagga")

# 2. comment
# Create a Python script with both single-line and multi-line comments
#   explaining the purpose of the script.

"""
This is a multi-line comment.
The purpose of this script is to show
how single-line and multi-line comments work.
"""

#print("Learning Python Comments")

# 3 
#data_list = (25, 2.5, "nikhil")
#print(data_list)

#employee_ids = {18,7,45,99}
#print(employee_ids)

#4
#first_name = "nikhil"
#second_name = "jagga"
#full_name = first_name + second_name
#print(full_name)

#name = "Jagga"
#print(name *3)

#5
#course_name = "python"
#print(course_name)

#6
#age = 24
#name = "Nikhiljagga"
#print(age)
#print(name)

#7 
#float-->int
#price = 69.0
#converted_price = int(price)
#print(converted_price)

# int-->str
#number = 100
#number_str = str(number)
#print(number_str)

#8
#age = ("24: ")
#print("Your age is:", age)


# additional excercise 

#1
#print("*")
#print("**")
#print("***")
#2
#num_1 = 21
#num_2 = 31
#result = num_1 + num_2
#print(result)

#3
#book = {
    
#    "title" :"never have i ever",
#    "author" :"Joshilyn",
#    "publication year" : 2019  
    
#}
#print(book)

#4
#value = input("Enter a number: ")
#float_value = float(value)
#print(float_value)

#5
#name_1 = "nikhil"
#name_2 = "jagga"
#full_name = name_1 + "" + name_2
#print(full_name)

#6
#age = input("enter age :")
#age_int = int(age)
#new_age = age_int + 5
#print(new_age)

##############################################################################
# task day 4.py
#1
#Write a Python program to calculate the area of a rectangle using the given
#formula: area = length * width . Take the values of length and width as inputs from
#the user"

#length = int(input("enter the length:"))
#width = int(input("enter the width:"))
#area = length * width
#print("area of the rectangle is:",area)


#2
# Write a Python program to demonstrate incrementing and decrementing a variable

#num = 65
#num += 1
#print("after increment:",num)

#num = 75
#num -= 1
#print("after decrement:",num)

#3
#write a program to convert temperature from celsius to fahrenheit the formula is
#f = (c * 9/5) + 32
#celsius = int(input("enter the temperature in celcius:"))
#fahrenheit = (celsius * 9/5) + 32
#print("Temperature in Fahrenheit:", fahrenheit)

#4
#Write a Python program to calculate the simple interest given the principal
# amount, rate, and time (in years)

#principal = float(input("enter the principal amount:"))
#rate = float(input("enter the rate of interst:"))
#time = float(input("enter the time(in years):"))
#simple_interest = (principal * rate * time) / 100
#print("The simple interest is:", simple_interest)

#5
# Write a Python program to concatenate two strings and display the result. The
# strings should be taken as input from the user.

#ticket_name = "rajaasaab"
#hero_name = "prabhas"
#result = ticket_name + " " + hero_name
#print(result)

#6
#Write a Python program to convert a distance from kilometers to miles.
#kilometers = float(input("enter distance in kilometers:"))
#miles = kilometers * 0.6
#print("distance in miles:", miles)

###################################################################
# task day5.py 
# day5.py
# 1.Write a Python program that takes a character as input and checks whether
#it is a vowel or not. Use the
#if-else statement.

#char = input("enter the character:")
#vowels = "aeiouAEIOU"
#if char in vowels:
#    print(f"{char} is vowel")
#else:
#    print(f" not vowel.")   


# 2.Write a program that takes an age as input and classifies the person into
#one of the following age groups:
#Child: 0-12 years
#Teenager: 13-17 years
#Adult: 18-64 years
#Senior: 65 years and older

#age = int(input("enter your age:"))
#if age>=0 and age<=12:
#    print("you are child")
#elif age>=13 and age<=17:
#    print("you are teenager")
#elif age>=18 and age<=64:
#    print("you are adult")
#elif age>=65:
#    print("you are senior")
#else:
#    print("invalid values")        


# 3.Number Classifier:
#Write a program that takes an integer as input and classifies it as positive,
#negative, or zero. Use the
#if-elif-else statement.


#num = int(input("enter the number:"))
#if num>=0:
#    print(f"given {num} is postive")
#elif num<=0:
#    print(f"given {num} is negative")
#else:
#    print(f"given {num} is zero")


# 4. Leap Year Checker:
#Create a program that checks whether a given year is a leap year or not. A
#leap year is divisible by 4, but not by 100 unless it is divisible by 400.


#year = int(input("Enter a year: "))
#if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#    print(f"given {year} is leap year")
#else:
#    print(f"given {year}is not leap year")


# 5.Calculator:
#Build a simple calculator program that takes two numbers and an operator
#(+, -, *, /) as input and performs the corresponding operation

#num_1 = float(input("enter the first number:"))
#num_2 = float(input("enter the second number:"))
#operator = input("Enter operator (+, -, *, /): ")
#if operator == "+":
#    print("result", num_1 + num_2)
#elif operator == "-":
#    print("result", num_1 - num_2)
#elif operator == "*":
#    print("result", num_1 * num_2)
#elif operator == "/":
#    if num_2 == 0:
#        print("Result:", num_1 / num_2)
#    else:
#        print("Error: Division by zero")
#else:
#    print("Invalid operator")


# 6.Short Hand If:
#Rewrite the following code using the short-hand
#if statement:
#Quiz Questions: 2
#x = 8
#if x % 2 == 0: result = "Even"
#else: result = "Odd"


#x = 8
#if x % 2 == 0:
#    result = "Even"
#else:
#    result = "Odd"
#""
#x = 8
#result = "Even" if x % 2 == 0 else "Odd"
#print(result)



# 7.Discount Calculator:
#Create a program that calculates the final price after applying a discount.
#The program should take the original price and the discount percentage as
#input.


#original_price = float(input("Enter original price: "))
#discount_percentage = float(input("Enter discount percentage: "))

#discount_amount = (discount_percentage / 100) * original_price
#final_price = original_price - discount_amount

#print(f" after applying {discount_percentage}% discount final price will be {final_price}")


# 8.BMI Calculator:
#Write a program that calculates the Body Mass Index (BMI) using the
#formula: BMI = weight (kg) / (height (m))^2. The program should take
#weight and height as input.

#weight = float(input("enter the weight:"))
#height = float(input("enter the height:"))
#if weight <=0 or height <=0:
#    print("weight and height must be positive numbers")
#else:
#    bmi= (weight/ ((height/100)  **2)) 
#    print(f"bmi value of person with{weight} and {height} is {bmi}") 

#################################################################################

# task day6.py

# Exercise 1: Sum of Squares
#Write a Python program that calculates and prints the sum of the squares of
#numbers from 1 to 5 using a
#for loop.

#sum = 0
#for i in range(1,6):
#    result = i**2
#    print(f"{i} square {result}")
#    sum +=result
    
    
#print(f"sum of squares {sum}")



# Exercise 2: Countdown
#Write a Python program that uses a
#while loop to print a countdown from 5 to 1.


#count = 5

#while count >0:
#    print(count)
#    count -=1


# Exercise 3: Multiplication Table with Nested For Loop
#Write a Python program to print the multiplication table for a user-specified
#number using a nested for loop.


#number = int(input("enter a number for table:"))
#for i in range(1,11):
#    for j in range(1,):
#        print(f"{number} x {j} = {number*i}")

# Exercise 4:
#Write a Python program that uses a "for" loop to find the sum of all even
#numbers between 0 and 10 (inclusive).

#sum = 0


#for i in range(11):
#    if i % 2 == 0:
#        print(f"{i}")
#        sum+=i



# Exercise 5:
# Calculate the sum of all numbers from 1 to a given number

#num = 1
#num = int(input("enter number:"))
#for i in range(1,num+1):
#    print(i)


# Exercise 6:
# Display numbers from a list using loop


#numbers = [10, 20, 30, 40, 50]

#for num in numbers:
#    print(num)

# Exercise 7:
# Display numbers from -10 to -1 using for loop

#for i in range(-10,0):
#    print(i)

# Exercise 8:
#Write a Python program to print the cube of all numbers from 1 to a given
#number


#num = int(input("Enter a number: "))
#for i in range(1, num + 1):
#   print(f"Cube", {i}, "is", {i ** 3})




###############################################################
# day7.py

# Problem 1 : Using break in a While Loop
#Write a Python program that takes a list of numbers as input numbers = [25, 30,
#20, 40, 15, 25] and prints the sum of the numbers. However, if the sum exceeds
#100, stop adding numbers and print "Sum exceeded 100".


#number = [25,30,20,40,15,25]
#sum = 0
#for i in number:
#    sum+=i
#    if sum>=100:
#        break
    
#print(f"sum {i}")   
#print(f"last iteration{i}")


#Problem 2: Using continue in a For Loop
#Write a Python script that uses a for loop to iterate through numbers from 1 to
#600. Print only the odd numbers, skipping the even ones using the continue
#statement.


#for i in range(1,601):
#    if i % 2 == 0: # if condition is divisible by 2
#        continue # skip the numbers divisible by 2
#    print(i)



#Problem 3: Using pass in Conditional Statements
#Quiz and Coding Exercise 1
#Write a Python script that checks if a number is even or odd. If the number is
#even, print "Even"; if odd, do nothing (use the pass statement



#number = int(input("Enter a number: "))

#if number % 2 == 0: # if the even using if condition
#    print("Even")
#else:
#    pass


#Problem 4: Combining Transfer Statements
#Write a Python script that iterates through a list of words. If the word is "break,"
#exit the loop using the break statement. If the word is "skip," skip the rest of the
#code for the current iteration using the continue statement. For any other word,
#print the word.

#words = ["mac", "skip", "black", "iphone", "break", "blue"]

#for word in words:
#    if word == "break":
#        break
#    elif word == "skip":
#        continue
#    else:
#        print(word)


####################################################
#day8.py

#1.Reverse List:
#Write Python code to reverse the order of elements in the given list my_
#list.
#Print the reversed list.
#my_list = [10, 20, 30, 40, 50, 11]
# Your code here
# Output should be: [11,50,40,30,20,10]


#my_list = [10,20,30,40,50,11]
#print(my_list)
#my_list .reverse()
#print(my_list)


#Task 2:
#Common Elements:
#Given two lists list1 and list2 , find and print the common elements between
#them.
#list1 = [1, 2, 3, 4, 5]
#list2 = [4, 5, 6, 7, 8]
# Your code here
# Output should be: [4, 5]


#list1 = [1, 2, 3, 4, 5]
#list2 = [4, 5, 6, 7, 8]
#new_list=[]
#for i in list1:
#    for j in list2:
#        if i==j:
#            new_list.append(j)
#print(new_list)     

#Task 3:
#Unique Elements:
#Create a new list unique
#list containing only the unique elements from the
#given list original
#list . Print the unique list.
#original_list = [1, 2, 2, 3, 4, 4, 5]
# Your code here
# Output should be: [1, 2, 3, 4, 5]   


#original_list = [1, 2, 2, 3, 4, 4, 5]
#unique_list=[]
#for i in original_list:
#    if i not in unique_list:
#        unique_list.append(i)
#        
#print(unique_list)      



#Task 4:
#Remove Duplicates:
#Remove duplicate elements from the given list duplicated
#list and print the list
#without duplicates while preserving the order.
#duplicated_list = [1, 2, 2, 3, 4, 4, 5]
# Your code here
# Output should be: [1, 2, 3, 4, 5]
#Exercise 1: List Concatenation
#Write a Python script that concatenates two lists and prints the result.
#Exercise 2: List Repetition
#Write a Python script that repeats a list three times and prints the result.
#Exercise 3: List Removal
#Write a Python script that removes the elements at even indices from a list.
#Exercise 4: List Insertion
#Write a Python script that inserts the numbers 10, 11, and 12 at the beginning of
#a list



#1.duplicated_list = [1, 2, 2, 3, 4, 4, 5]
# Your code here
# Output should be: [1, 2, 3, 4, 5]


#duplicated_list = [1, 2, 2, 3, 4, 4, 5]

#result = []
#for item in duplicated_list:
#    if item not in result:
#        result.append(item)

#print(result)

#Exercise 1: List Concatenation
#list1 = ['without', 'me', 'apd']
#list2 = ['bad', 'apd', 'bille']

#result = list1 + list2
#print(result)

#Exercise 2: List Repetition

#my_list = [1, 2, 3]

#repeated_list = my_list * 3
#print(repeated_list)


#Exercise 3: List Removal
#my_list= [18,7,3,4,5,33,44,55,66,77]
#result= my_list[1::2]
#print(result)

#Exercise 4: List Insertion
#Write a Python script that inserts the numbers 10, 11, and 12 at the beginning of
#a list

#my_list = [1,3,5,7,9]

#my_list.insert(0, 15)
#my_list.insert(0, 17)
#my_list.insert(0, 16)

#print(my_list)



#List comprehensions
#1. Square Numbers: Create a list of squares of numbers from 1 to 10.
#2. Even Numbers: Generate a list of even numbers from 1 to 20.
#3. Words Lengths: Given a list of words, create a list containing the lengths of
#each word.
#words = ["apple", "banana", "cherry", "date"]


#1. Square Numbers: Create a list of squares of numbers from 1 to 10.

#squares = [z**2 for z in range(11)]
#print(squares)

#2. Even Numbers: Generate a list of even numbers from 1 to 20.

#numbers=[i for i in range (21) if i%2==0]
#print(numbers)


#3. Words Lengths: Given a list of words, create a list containing the lengths of
#each word.
#words = ["apple", "banana", "cherry", "date"]

#words = ["apple", "banana", "cherry", "date"]
#new=[len(i) for i in words]
#print(new)

#####################################################
#day9.strings.py
#1.Problem:
#You are given a string sentence . Print the characters at even indices.
#Example:
#sentence = "Python is amazing"
# Output: "Pto saaig"

#sentence = "python is amazing"
#result= sentence[::2]
#print(result)


# 2.Problem:
#You are given a string s . Replace all spaces in the string with underscores (_ )
#and print the modified string.
#Example:
#s = "Python is fun and powerful"
# Output: "Python_is_fun_and_powerful"


#s = "Python is fun and powerful"
#modified_string_1 = s.replace(" ", "_")
#print(modified_string_1)


# 3.Problem:
#You are given a string s . Check if the string contains only digits.
#Example:
#s = "12345"


#s = "12345"
#if s.isdigit():
#    print("The string contains only digits")
#else:
#    print("The string does NOT contain only digits")

# 4.Problem:
#You are given a string s . Print the string in reverse order.
#Example:
#s = "Python is amazing"
# Output: "gnizama si nohtyP

#s = "Python is amazing"
#reversed_string_1 = s[::-1]
#print(reversed_string_1)

# 5.Problem:
#You are given a string s . Capitalize the first letter of each word in the string
#and print the modified string.
#Example:
#s = "python programming is fun"
# Output: "Python Programming Is Fun"


#s = "python programming is fun"
#capitalized_string_1 = s.title()
#print(capitalized_string_1)


#########################################################
#day9.dict.py

#Task 1: Dictionary Update
#Write Python code to add a new key-value pair to the following dictionary:
#my_dict = {'name': 'python', 'age': 25}
# Your code here
# Output should be: {'name': 'python', 'age': 25, 'city': 'west godavari'}

#my_dict = {'name': 'python', 'age': 25}
#my_dict_1={'city':'westgodavari'}
#my_dict.update(my_dict_1)
#print(my_dict)


#Task 2: Dictionary Access
#Write Python code to access and print the value associated with the key 'price' in
#the following dictionary:
#product_info = {'name': 'Laptop', 'brand': 'Dell', 'price': 1200}
# Your code here
# Output should be: 1200

#product_info = {'name': 'Laptop', 'brand': 'Dell', 'price': 1200}
#product_info_1= product_info["price"]
#print(product_info_1)


# Task 3: Dictionary Removal
#Write Python code to remove the key-value pair with the key 'city' from the
#following dictionary:
#my_dict = {'name': 'python', 'age': 30, 'city': 'Bhimavaram'}
# Your code here
# Output should be: {'name': 'John', 'age': 30}



#my_dict = {'name': 'python', 'age': 30, 'city': 'Bhimavaram'}
#my_dict.pop('city')
#print(my_dict)


# Task 4: Dictionary Keys
#Write Python code to print all the keys present in the following dictionary:
#my_dict = {'name': 'python', 'age': 25, 'city': 'Rajahmundry'}
# Your code here
# Output should be: ['name', 'age', 'city']

#my_dict = {'name': 'python', 'age': 25, 'city': 'Rajahmundry'}
#keys_list = list(my_dict.keys())
#print(keys_list)


#Task 5: Dictionary Values
#Write Python code to print all the values present in the following dictionary:
#Dictionary Quiz: 3
#my_dict = {'name': 'python', 'age': 25, 'city': 'tanuku'}
# Your code here
# Output should be: ['python', 25, 'tanuku']


#my_dict = {'name': 'python', 'age': 25, 'city': 'tanuku'}
#values_list = list(my_dict.values())
#print(values_list)



#Exercise 1: Dictionary Update
#Write a Python script that updates a dictionary with a new key-value pair.

#student = {'name': 'Nikhil', 'age': 22}
#student['course'] = 'Python'
#print(student)

#Exercise 2: Dictionary Access
#Write a Python script that accesses and prints the value associated with a specific
#key in a dictionary.

#employee = {'id': 101, 'name': 'John', 'salary': 50000}
#print(employee['salary'])

#Exercise 3: Dictionary Removal
#Write a Python script that removes a key-value pair from a dictionary.

#car = {'brand': 'BMW', 'model': 'X5', 'year': 2020}
#car.pop('year')
#print(car)


#Exercise 4: Dictionary Keys
#Write a Python script that prints all the keys present in a dictionary

#book = {
#    'title': 'disney', 
#    'author': 'mickeymouse',
#    'pages': 250
#    }

#print(list(book.keys()))

#Exercise 5: Dictionary Values
#Write a Python script that prints all the values present in a dictionary.

#book = {
#    'title': 'disney', 
#    'author': 'mickeymouse',
#    'pages': 250

#    }
#print(list(book.values()))


##############################################################
# day 10.py
# sets

#Task 1: Set Intersection
#Write Python code to find and print the intersection of the following two sets:
#set1 = {1, 2, 3, 4, 5}
#set2 = {4, 5, 6, 7, 8}
# Your code here
# Output should be: {4, 5}

#set1 = {1, 2, 3, 4, 5}
#set2 = {4, 5, 6, 7, 8}
#set3= set1.intersection(set2)
#print(set3)


#Task 2: Set Union
#Write Python code to find and print the union of the following two sets:
#set1 = {1, 2, 3, 4, 5}
#set2 = {4, 5, 6, 7, 8}
# Your code here
# Output should be: {1, 2, 3, 4, 5, 6, 7, 8}

#set1 = {1, 2, 3, 4, 5}
#set2 = {4, 5, 6, 7, 8}
#set3= set1.union(set2)
#print(set3)


#Task 3: Set Difference
#Write Python code to find and print the elements present in set1 but not in
#set2:
#set1 = {1, 2, 3, 4, 5}
#set2 = {4, 5, 6, 7, 8}
# Your code here
#Sets Quiz 2
# Output should be: {1, 2, 3}

#set1 = {1, 2, 3, 4, 5}
#set2 = {4, 5, 6, 7, 8}
#set3= set1.difference(set2)
#print(set3)

#Task 4: Set Symmetric Difference
#Write Python code to find and print the symmetric difference of the following
#two sets:
#set1 = {1, 2, 3, 4, 5}
#set2 = {4, 5, 6, 7, 8}
# Your code here
# Output should be: {1, 2, 3, 6, 7, 8}

#set1 = {1, 2, 3, 4, 5}
#set2 = {4, 5, 6, 7, 8}
#set3= set1.symmetric_difference(set2)
#print(set3)


#Task 5: Set Membership Test
#Write Python code to check if the element 3 is present in the set my_
#set :
#my_set = {1, 2, 3, 4, 5}
# Your code here
# Output should be: True

#my_set = {1, 2, 3, 4, 5}
#print(5 in my_set)


#Exercise 1: Set Intersection
#Write a Python script that finds and prints the intersection of two sets.

#set1 = {1, 2, 3, 4, 5}
#set2 = {4, 5, 6, 7, 8}
#intersection_set = set1.intersection(set2)
#print(intersection_set)


#Exercise 2: Set Union
#Write a Python script that finds and prints the union of two sets.

#set1= {"Nikhil","rishith","smiley","jahnu"}
#set2= {"love","hate","love","hate"}
#union_set= set1.union(set2)
#print(union_set)

#Exercise 3: Set Difference
#Write a Python script that finds and prints the difference between two sets.

#set1 = {1, 2, 3, 4, 5}
#set2 = {4, 5, 6, 7, 8}
#difference_set = set1.difference(set2)
#print(difference_set)

#Exercise 4: Set Symmetric Difference
#Write a Python script that finds and prints the symmetric difference between
#two sets.

#set1 = {11, 22, 33, 44, 55}
#set2 = {44, 55, 66, 77, 88}
#symmetric_difference_set = set1.symmetric_difference(set2)
#print(symmetric_difference_set)


#############################################################
# tuple day10.py

#1. Create a Tuple: Write a program that creates a tuple containing three
#elements: your name, your age, and your favorite color. Then print the tuple.


#my_tuple = ("Nikhil", 23, "Black")
#print(my_tuple)

#2. Access Tuple Elements: Write a program that creates a tuple containing the
#days of the week. Then, print the third element of the tuple.

#days_of_the_week = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
#print(days_of_the_week[2]) #index

#3. Tuple Concatenation: Write a program that creates two tuples, one
#containing odd numbers from 1 to 5 and another containing even numbers
#from 2 to 6. Concatenate these two tuples and print the result.


#odd_numbers = (1, 3, 5)
#even_numbers = (2, 4, 6)
#both_even_odd_numbers = odd_numbers + even_numbers
#print(both_even_odd_numbers)

#4.Tuple Unpacking: Write a program that defines a tuple containing the
#dimensions of a rectangle (length and width). Then, unpack this tuple into
#two variables and calculate the area of the rectangle.


#dimensions = (18, 7)
#length, width = dimensions
#area = length * width
#print(f"Area of rectangle is {area}")

#5. Check if an Element Exists: Write a program that checks if a given element exists in a tuple.

#tuple = (10, 20, 30, 40, 50)
#print(40 in tuple)


# 6. Write a Python program to generate a bill for a supermarket purchase. The
#program should store the items and their prices in a list of tuples. It should
#then iterate over this list to print out each item along with its price. Finally,
#calculate and print the total cost of all the items
#Sample Input:
#items = [("Apple", 99), ("Banana", 99), ("Milk", 49)]


#items = [("Apple", 99), ("Banana", 99), ("Milk", 49)]
#print(f"items   \t price")
#print("-"*25)
#total = 0
#for i,j in items:
#    print(f"{i}\t {j}")
#    total+=j
#print("-"*25)
#print(f" total amount is {total}")    


#############################################################
# day11.py

#Task 1: Add Function
#Write a Python function named add that takes two arguments a and b and
#returns their sum

#def add(a,b):
#    return a+b
#print(add(5, 9))


#Task 2: Square Function
#Write a Python function named square that takes a number x as input and
#returns its square.

#def square(x):
#    return x * x
#print(square(6))

#Task 3: Factorial Function
#Write a Python function named factorial that takes a positive integer n as
#input and returns its factorial.


#def factorial(n):
#    result = 1
#    for i in range(1, n + 1):
#        result = result * i
#    return result

#num = int(input("Enter a positive integer: "))
#print("Factorial is:", factorial(num))

#Task 4: Maximum Function
#Write a Python function named maximum that takes a list of numbers as input and
#returns the maximum value in the list.

#def maximum(numbers):
#    max_value = numbers[0]
#    for num in numbers:
#        if num > max_value:
#            max_value = num
#    return max_value
#num = [20,40,5,60,25]
#print("maximum value is:",maximum(num))


#Task 5: Reverse Function
#Write a Python function named reverse that takes a string s as input and
#returns its reverse.

#def reverse(s):
#    return s[::-1]
#text = "nikhil"
#print("reversed string is:", reverse(text))

#Task 6: Check Prime Function
#Write a Python function named is
#_prime that takes a positive integer n as input
#and returns True if n is prime, otherwise False.

#def is_prime(n):
#    if n <= 1:
#        return False
#
#    for i in range(2, n):
#        if n % i == 0:
#            return False

#    return True
#num = 4
#print(is_prime(num))


#Task 7: Fibonacci Function
#Write a Python function named fibonacci that takes a positive integer n as
#input and returns the n th Fibonacci number.

#def fibonacci(n):
#    a = 0
#    b = 1
#    for i in range(n):
#        a, b = b, a + b
#    return a
#num = 9
#print("fibonacci number is :", fibonacci(num))


#Task 8: Palindrome Function
#Write a Python function named is
#_palindrome that takes a string s as input and
#returns True if s is a palindrome, otherwise False.

#def is_palindrome(s):
#    return s == s[::-1]
#text ="exexe"
#print(is_palindrome(text))



#Task 9: Sum of Squares Function
#Write a Python function named sum of squares that takes a list of numbers as
#input and returns the sum of the squares of those numbers


#def sum_of_squares(numbers):
#    total = 0
#    for num in numbers:
#        total += num * num
#    return total
#nums =[11,22,33,44]
#print("sum of squares is:", sum_of_squares(nums))



#Task 10: Average Function
#Write a Python function named average that takes a list of numbers as input and
#returns the average value.

#def average(numbers):
#    total = sum(numbers)
#    count = len(numbers)
#    return total / count
#nums=[11,22,33,44]
#print("average is:", average(nums))






























 





























































  
 
   









        





 
    
        
    

 


    
  

        
        
    
    







      
    



        
            
    
    
        



            

    
    
    
    
    
    










