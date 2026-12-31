import random as r

vowel='aeiou'
cons='qwrtypsdfghjklzxcvbnm'



def letters():
    let=[]
    while len(let)<10:
        choice=input('choose a consonant or vowel(C/V): ').strip().upper()
        if choice=='V':
            let.append(r.choice(vowel))
        elif choice=='C':
            let.append(r.choice(cons))
        else:
            print('choose V if you want a vowel or')
        print(let)
    return let

def allwords():
    words=set()
    try:
        with open('words.txt')as f:
            for l in f:
                words.add(l.strip().lower())
            words.add(l)
    except FileNotFoundError:
        print('There is no file named words.txt')
    return words


def count_letter(letters):
    count={}
    for i in letters:
        count[i]=count.get(i,0)+1
    return count

def can_build(word,count):
    need=count_letter(word)
    for i in need:
        if need[i]>count.get(i,0):
            return False
    return True

def ask_word(words,count):
    word=input('Your word: ').lower().strip()
    while word!='':
        if word not in words:
            print('This is not an english word')
        elif not can_build(word,count):
            print("You don't have the letters for this word")
        else:
            return word
        word=input('Try again:').strip().lower()
    return word


def longuest_word(words,counts):
    longest=''
    for word in words:
        if len(word)>len(words) and can_build(words,count):
            longest=word
    return longest

def letters_score(longest,word):
    return max(0,100-(len(longest)-len(word))*10)

def letters_round():
    words=allwords()
    if len(words)==0:
        return 0
    let=letters()
    counts=count_letter(let)
    longest=longuest_word(words,counts)
    print(f'The longest word is: {longest}')
    return letters_score(longest,counts)