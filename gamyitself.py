import random as r

small_numbers=[1,2,3,4,5,6,7,8,9,10]
bigger_numbers=[25,50,75,100]
operat=["+","-","*", "/"]


#The start of Part A -- Numbers round

def target(): #returns a randpm number within a range 100 to 999
    return r.randint(100, 999) 

def numbers1():
    large_amount=r.randint(0, 4)
    number = r.sample(bigger_numbers, large_amount) #takes bigger numbers without repetition
    for i in range(6 - large_amount): #rest places in our list
        number.append(r.choice(small_numbers)) 
    return number

def calc(a,op, b): #usage of our operators with the numbers
    if op not in operat:
        raise ValueError("Unknown operator")
    if op == "-" and a<=b:
        raise ValueError("result must be greater than 0")
    if op =="/" and a%b!=0:
        raise ValueError("Division is not exact")
    if op=="+":
        return a+b
    if op=="-":
        return a-b
    if op=="*":
        return a*b
    return a//b   #// to get rid of a floating point

def ask_num(nums):
    num= int(input("Enter your number"))
    if num not in nums:
        raise ValueError("The number that you entered is not in your list")
    return num

def step(nums):
    while True: #goes infinitely until return or break
        print(f"Here are your numbers: {nums}. Make your decision")
        copy = nums[:] #copy to prevent any changes of the origin if an error will be encountered
        try:
            a=ask_num(copy)
            copy.remove(a) #we take number only once so we remove it after asking
            op=input('Choose operator to calculate with {operat}: ')
            b=ask_num(copy)
            copy.remove(b)
            res=calc(a,op,b)
        except ValueError as e:  #we take an error based on writen names for every error mentioned before
            print(f"Error: {e}")
            print("Try again")
        else:
            print(f"Your result: {res}")
            nums.remove(a) 
            nums.remove(b)
            nums.append(res) #append our result instead of a and b which we used to get the result
            return #or break just to exit our infinite loop
def closest(nums, targ):
    close= nums[0] #just for changing its value in the near future
    for i in nums:
        if abs(targ -i) < abs(targ-close): #if there is the value that closer to our target than close variable
            close= i   #change our variable if condition satisfies
    return close
def score(targ, result):
    s= 100- abs(targ-result)//10
    if s<0:
        s=0
    return s



