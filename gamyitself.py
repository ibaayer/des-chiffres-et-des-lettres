import random as r

small_numbers=[1,2,3,4,5,6,7,8,9,10]
bigger_numbers=[25,50,75,100]
operat=["+","-","*", "/"]
vowel='eyuioa'
cons='qwrtpsdfghjklzxcvbnm'


#The start of Part A -- Numbers round

def target(): #returns a randpm number within a range 100 to 999
    return r.randint(100, 999) 

def numbers1():
    large_amount=r.randint(0, 4) #range to 4 is just an assumption to not fill every spot in the list
    number = r.sample(bigger_numbers, large_amount) #takes bigger numbers without repetition
    for i in range(6 - large_amount): #rest places in our list
        number.append(r.choice(small_numbers)) #r.choice chooses random value from given sample in paranthases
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
            op=input(f'Choose operator to calculate with {operat}: ')
            b=ask_num(copy)
            copy.remove(b)
            res=calc(a,op,b)
        except ValueError as e:  #we take an error based on writen prints beforehand for every error mentioned before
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
        if abs(targ-i) < abs(targ-close): #if there is the value that closer to our target than close variable
            close= i   #change our variable if condition is satisfied
    return close
def score(targ, result): 
    s= 100-abs(targ-result)//10 #amount of points based on guesses
    if s<0: #if guess is that terrible so after applying formula the result is either negative number or 0, so player gets 0 points
        s=0
    return s
def num_round():
    ult_target=target()
    nums=numbers1()
    print(f"Here is your target: {ult_target}. Try to get as close as possible with this list of numbers: {nums}")
    respond="yes" #later on user will be provided with a question if he wants to make another step or no
    while respond =="yes" and len(nums)>1: #looping until respond is "no" or len(nums) in the loop is 1(basically, until every number was used and only value that will be still in is result of computations(player's guess))
        step(nums)
        print(f"Your target: {ult_target}")
        respond=(input("Do you want to make anohter step? (yes/no)")).lower() #lower() just in case if answer would be like "YES" or "Yes"
    finale=closest(nums, ult_target)
    score_user=score(ult_target, finale)
    print(f"Your final guess: {finale}, and you get {score_user} points")
    return 





    




#Part B --Letters Round --

def letters():
    letr=[]
    while len(letr)<10: #collecting letters up to amount of 10
        try:
            choice=input("Choose vowel or consonant(V/C)")
            if choice== "V":
                letr.append(r.choice(vowel)) 
            elif choice=="C":
                letr.append(r.choice(cons))
            if choice!="V" and choice!="V":
                raise ValueError("Choose V if you want to take VOWEL or C if CONSONANT")
        except ValueError as e:
            print(e)
    return letr

def allwords():
    words=set() #set() no letting any dublicates to be added
    try:
        with open("words.txt") as f: #we use file with words
            for line in f:
                line=line.strip().lower() #we use strip because when python reads a file 
                                          #he automaticaly adds annoing /n in the end of every line that he reads
                                          #and we use lower to keep the same format of size as in our variables( vowel and cons)
                words.add(line)
    except FileNotFoundError:
        print("There is no words.txt file")
    return words
def count_lettres(letters): #funtion that returns the dictionary of every letter frequency of a string
    counter={}
    for i in letters:
        counter[i]=counter.get(i, 0)+1 
    return counter          
            
def couldorno(word, letters):
    pass
