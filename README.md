# Des-Chiffres-et-Des-Lettres
A training game in Python for the TV show "Des Chiffres et Des Lettres"(called "Countdown" in the UK).
A game has two rounds: a "Numbers round" and a "Letters round". Each round gives up to 100 points.


## Game rules

### Numbers round 

- Firstly, you get the list of **six numbers**, which contains: small numbers (1-10) and large numbers(25, 50, 75, 100).
- Secondly, you get a random three-digit target(100-999).
- After you get **numbers** and a **target** you need to write an expression that gets as close as possible to the target, using:
    - The operators ["+", "-", "*", "/"] and the parantheses "( )";
    - Each number of the given list **at most once**(not nesseseraly all of them);
    - Steps whose result is a **positive number without decimal places**