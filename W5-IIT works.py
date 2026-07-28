#!/usr/bin/env python
# coding: utf-8

# In[1]:


#Write a function that prints "Hello, World!".
print ("Hello, World!")


# In[3]:


#Write a function that takes a name as input and prints "Hello, <name>".
name=input("Enter name: ")
print("Hello,",name)


# In[12]:


#Write a function that returns the sum of two numbers.
num1=int(input("Enter your 1st number: "))
num2=int(input("Enter your 2nd number: "))

print(num1+num2)


# In[26]:


#Write a function that checks if a number is even or odd.
cknum=int(input("Enter number: "))
if cknum%2==0:
    print("Even")
else:
    print("Odd")


# In[41]:


#Write a function that returns the square of a number.
num=float(input("Enter the number: "))
print(num**2)


# In[50]:


#Write a function that accepts any number of arguments and returns their sum (*args).



# ##### Write a function that converts Celsius to Fahrenheit.(c * 9/5) + 32)
# c=int(input("Enter Celsius amount: "))
# f=(c*9/5)+32
# print("Fahrenheit:",f)

# In[33]:


#Write a function that calculates the area of a circle given its radius. ?(Area=π×r2=22/7 x r x r)
r=float(input("Enter the radius: "))
area=22/7*r*r
print("Area of the circle is ",area)


# In[23]:


print("****  Calculator  ****")
print("Menu")
print("Enter the correct value for proceed.")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Exit")

choice=int(input("Enter your choice? "))
if choice==1:
    num1=int(input("Enter 1st number: "))
    num2=int(input("Enter 2nd number: "))
    print(num1+num2)
    
elif choice==2:
    num1=int(input("Enter 1st number: "))
    num2=int(input("Enter 2nd number: "))
    print(num1-num2)
    
elif choice==3:
    num1=int(input("Enter 1st number: "))
    num2=int(input("Enter 2nd number: "))
    print(num1*num2)
    
elif choice==4:
    num1=int(input("Enter 1st number: "))
    num2=int(input("Enter 2nd number: "))
    print(num1/num2)
    
elif choice==5:
    print("Good bye!")
    
else:
    print("Invalid input")


# In[ ]:




