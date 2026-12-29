# Des-Chiffres-et-Des-Lettres
A training game in Python for the TV show "Des Chiffres et Des Lettres"(called "Countdown" in the UK).
A game has two rounds: a "Numbers round" and a "Letters round". Each round gives up to 100 points.


## Game rules

### Numbers Round 

- Firstly, you get the list of **six numbers**, which contains: small numbers (1-10) and large numbers(25, 50, 75, 100).
- Secondly, you get a random three-digit target(100-999).
- After you get **numbers** and a **target** you need to write an expression that gets as close as possible to the target, using:
    - The operators "+", "-", "*", "/" and the parantheses "( )";
    - Each number of the given list **at most once** (not nesseseraly all of them);
    - Steps whose result is a **positive number without decimal places**. Division must be without a floating point("75 / 25" is allowed, but "8 / 3" is not) and a substraction cant give the result that less or equal to 0.
Eventually, the **score** calculated with the formula 'S = 100 - floor( (abs(T - g)) / 10)'('T' - target, 'g' - result that get)

### Letters Round
