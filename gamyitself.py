import random

small_numbers=[1,2,3,4,5,6,7,8,9,10]
bigger_numbers=[25,50,75,100]
operat=["+","-","*", "/"]


#The start of Part A -- Numbers round

def target(): #returns a randpm number within a range 100 to 999
    return random.randint(100, 999) 

def numbers1():
    large_amount=random(0, 5)
    number = random.sample(bigger_numbers, large_amount) #takes bigger numbers without repetition
    for i in range(6 - large_amount): #rest places in our list
        number.append(random.choice(small_numbers)) 
    return number

