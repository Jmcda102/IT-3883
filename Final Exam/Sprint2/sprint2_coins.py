# Sprint 2 - Coin Counter (corrected)
# Reads a sentence like "1 penny and 2 nickels" and prints the dollar amount.
# Fixes from Sprint 1:
#   1. Output always shows 2 decimal places (4.30 instead of 4.3)
#   2. Capital letters and extra spaces are allowed
#   3. Bad input shows an error message instead of crashing

# Value of each coin in cents
coins = {"penny": 1, "pennies": 1, "nickel": 5, "nickels": 5,
         "dime": 10, "dimes": 10, "quarter": 25, "quarters": 25}

def convert(sentence):
    total = 0
    # Make lowercase and split into words
    words = sentence.lower().split()
    # Remove the word "and"
    words = [w for w in words if w != "and"]
    # Words should come in pairs: number, coin
    if len(words) == 0 or len(words) % 2 != 0:
        return "Error: invalid input"
    for i in range(0, len(words), 2):
        number = words[i]
        coin = words[i + 1]
        if not number.isdigit() or coin not in coins:
            return "Error: invalid input"
        total = total + int(number) * coins[coin]
    # Change cents to dollars with 2 decimal places
    return "%.2f" % (total / 100)

# Built-in test cases
tests = [("1 penny and 2 nickels", "0.11"),
         ("4 dimes and 7 quarters", "2.15"),
         ("1 quarter and 3 pennies", "0.28"),
         ("21 pennies and 17 dimes and 52 quarters", "14.91"),
         ("95 dimes and 73 quarters and 22 nickels and 36 pennies", "29.21"),
         ("1 nickel and 17 quarters", "4.30"),
         ("21 nickels and 15 pennies", "1.20"),
         ("1 dime and 1 nickel and 1 penny and 1 quarter", "0.41"),
         ("4 Quarters", "1.00"),
         ("0 dimes", "0.00"),
         ("five dimes", "Error: invalid input"),
         ("3 buttons", "Error: invalid input")]

for sentence, expected in tests:
    result = convert(sentence)
    if result == expected:
        print(sentence, "->", result, "PASS")
    else:
        print(sentence, "->", result, "FAIL")

# Let the user enter their own sentence
sentence = input("Enter coins: ")
print(convert(sentence))
