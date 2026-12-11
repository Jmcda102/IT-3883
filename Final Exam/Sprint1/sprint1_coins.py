# Sprint 1 - Coin Counter
# Reads a sentence like "1 penny and 2 nickels" and prints the dollar amount.

# Value of each coin in cents
coins = {"penny": 1, "pennies": 1, "nickel": 5, "nickels": 5,
         "dime": 10, "dimes": 10, "quarter": 25, "quarters": 25}

def convert(sentence):
    total = 0
    # Split the sentence into parts at the word "and"
    parts = sentence.split(" and ")
    for part in parts:
        words = part.split()
        amount = int(words[0])    # the number
        coin = words[1]           # the coin word
        total = total + amount * coins[coin]
    # Change cents to dollars
    return total / 100

sentence = input("Enter coins: ")
print(convert(sentence))
