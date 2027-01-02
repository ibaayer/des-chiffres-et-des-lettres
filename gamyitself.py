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
    num= int(input("Enter your number: "))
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
    if s<0: #if guess is that terrible so after applying formula the result is either negative number or 0, so player gets 0 points(0<=s<=100)
        s=0
    return s
def num_round():
    ult_target=target()
    nums=numbers1()
    print(f"Here is your target: {ult_target}. Try to get as close as possible with this list of numbers: {nums} and operators: {operat}")
    respond="yes" #later on user will be provided with a question if he wants to make another step or no
    while respond =="yes" and len(nums)>1: #looping until respond is "no" or len(nums) in the loop is 1(basically, until every number was used and only value that will be still in is result of computations(player's guess))
        step(nums)
        print(f"Your target: {ult_target}")
        respond=(input("Do you want to make anohter step? (yes/no) ")).lower() #lower() just in case if answer would be like "YES" or "Yes"
        if respond!="yes" or respond!="no":
            print("Type either YES or NO")
    finale=closest(nums, ult_target)
    score_user=score(ult_target, finale)
    print(f"Your final guess: {finale}, and you get {score_user} points")
    return score_user





    




#Part B --Letters Round --

def letters():
    letr=[]
    while len(letr)<10: #collecting letters up to amount of 10
        try:
            choice=input("Choose vowel or consonant(V/C): ").upper().strip()
            if choice== "V":
                letr.append(r.choice(vowel)) 
            elif choice=="C":
                letr.append(r.choice(cons))
            if choice!="V" and choice!="C":
                raise ValueError("Choose V if you want to take VOWEL or C if CONSONANT")
            print(f"Here is a list with your letters: {letr}")
        except ValueError as e:
            print(e)
    return letr

def allwords(): #making the set that contains every word for th file words.txt
    words=set() #set() no letting any dublicates to be added, just in case if there are duplicates in the file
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
    wrd=count_lettres(word) #here we use our previous function to count letters repetition in the word that user tries to input
    letters_user_has=count_lettres(letters) #and letters that he has
    for i in wrd:
        if wrd[i]>letters_user_has.get(i,0): #make sure if letters in the word if either has the same amount of them in letters that user has or there are more in player's dictionary so return True
                                             #otherwise if counter of i if > than in the player's dict we return False 
            return False
    return True
    
def asking_word(words, letr):
    while True:                    #looping until either one of returns works or some condition if False
        users_word =input("Enter your word (If you can't come up with a word press ENTER to give up)")
        if users_word=="":         #if user gives up
            return users_word
        if users_word not in words:                  #in near future will connect variable words with our file words.txt 
            print("This word doesn't exist. Try again!")
        elif not couldorno(users_word, letr):        #checks if word feasible to create with letters that user has
            print("Some letters are not avaiable. Try again!")
        else:
            return users_word 
def longest(words, letr):      #i use the same names in functions variables just for later on to orient better
    long=''                    #its empty just for the time being then it is going to take different values(words)
    for i in words:
        if len(i)> len(long) and couldorno(i, letr): #here we take a random word from the file with words and check if suitable with letters that user got
            long=i             #changing '' to a word that satisfies the condition above
    return long

def score_for_letr(long, word):
    s=100-(len(long) - len(word))*10 #formula to get final score for letters round
    if s<0:    #as i mentioned before if player's word if terrible or most likely just nothing ("", player gave up), score is automatically 0(0<=s<=100)
        s=0
    return s

def letters_round():
    words = allwords()    #set with all words
    if len(words)==0:  #if there is no file
        return 0                    
    ult_letters= letters()                    #letters that user get
    users_word=asking_word(words, ult_letters) #word that user made with the letters(function checks if it suitable or no)
    long=longest(words, ult_letters)           #the longest possible word with the letters list
    scoreL=score_for_letr(long, users_word)    #score for letters round
    print(f"The longest word from letters that you got: {long}. Your word: {users_word}")
    print(f"Your score: {scoreL}")
    return  scoreL        #to stop our function

def main():
    s_nums=num_round()
    s_letr=letters_round()
    total=s_nums+s_letr
    print(f"Your score for Numbers Round: {s_nums}")
    print(f"Your score for Letters Round: {s_letr}")
    print(f"And your total is: {total}/200")

if __name__ == "__main__":
    main()