#Create a Python program that starts with a dictionary containing names as keys and ages as values.

n={}
for i in range(1,4):
    name=input("enter a names")
    age=int(input("enter a values"))
    n[name]=age
print(n)
#Use dictionary comprehension to create a new dictionary that includes only individuals who are 18 years or older.
n={'Ravi': 25, 'Arjun': 18, 'Kiran': 22}
print({i:j for i,j in n.items() if j>18})

#Apply another dictionary comprehension to convert the ages of all individuals to strings, appending " years old" to each age.
n={'Ravi': 25, 'Arjun': 18, 'Kiran': 22}
print({i:str(j)+'years old' for i,j in n.items() if j>18})
##Print out the original dictionary and the two new dictionaries created in the previous steps to demonstrate the results of the dictionary comprehensions.
n={'Ravi': 25, 'Arjun': 18, 'Kiran': 22}
print({i:j for i,j in n.items() if j>18})
print({i:str(j)+'years old' for i,j in n.items() if j>18})
print({i:j for i,j in n.items()})

##Ensure the code is well-structured, readable, and includes appropriate comments to explain the purpose of each section.
##first of create the dictionary
n={'Ravi': 25, 'Arjun': 18, 'Kiran': 22}
##in dictionary print the above 18
print({i:j for i,j in n.items() if j>18})
##in dictionary print the above 18 and add 'years old' string also
print({i:str(j)+'years old' for i,j in n.items() if j>18})
##print the dictionary
print({i:j for i,j in n.items()})