'''
Emmet Evans: Is 303 - A04

Welcome to the flashcard quiz! Even though you can make a 10 question quiz in seconds using Grok AI, where's the fun in that?
This painstakingly crafted artisan Python flashcard quiz will randomly go through definitions to help one study for the ACC 310
midterm coming up in a few weeks. Hope you've got all those terms in order, because you'll be scored and ranked, too!

Inputs:
Name (I wanted to try something different, so this program forces a ValueError if you put your correct name, which then leads
to a validated input using try/except. If you don't trigger ValueError, it means you tried to put a number as your name.)
Dictionary containing accounting terms and definitions
Answers to the flashcard questions as they are asked
Note: You can't stop using the flashcards halfway through. This is serious stuff: it's all or nothing.

Processes:
For loop paired with a randomizer using the 'random' library circles through every flashcard
When a correct answer is given, the corresponding flashcard is removed from the dictionary as the program runs so it doesn't repeat
The score is updated as questions are answered

Output:
After every missed card, the correct term will be shown
After the quiz is over, the quiz taker's total score and rank will be given
'''

import random

accounting_terms = {
    "liability":"An economic obligation a company owes to another organization or individual",
    "asset":"An economic benefit a company is entitled to",
    "authorized stock":"The amount of equity a company is legally allowed to issue",
    "limited liability":"A benefit of common stock: investors cannot lose more money than they put originally put in",
    "contingencies":"Gains or losses that are as of yet uncertain. They are reported based on estimation and likelihood",
    "note payable":"What a company signs to record a loan from a bank",
    "basket purchase":"When a company buys a combination of different PP&E in a special deal",
    "patent":"An exclusive right to manufacture an item or use a process for 20 years",
    "copyright":"An exclusive right to sell or use an image, text, video, or other form of media for the life of the creator plus 70 years",
    "goodwill":"The difference between purchase price and fair value of a company's net assets, when one company buys another",
    "capitalize":"When one adds value to an asset instead of expensing on the income statement",
    "book value":"The historical cost of an asset minus depreciation",
    "amortization":"The allocation of the cost of a finite-life intangible asset over the course of its useful life",
    "impairment":"When a long-term asset experiences a rapid decline in value over a short period of time",
    "stock split":"A dividend a company pays to its investors in the form of more stock"
}

#Name input and validation
def name_test(name_valid=False):
    while not name_valid:
        try:
            name = input("Please enter your name: ")
            name = int(name)
            print("Invalid name, please use letters")
        except ValueError:
            name = str(name)
            return name
            name_valid=True

#Inputs and randomizer processes
def flashcard_picker(item_list):
    points = 0
    item_list_condensed = list(item_list.keys())
    for i in range(0,15):
        card_term = random.choice(item_list_condensed)
        card_definition = item_list[card_term]
        print(card_definition)
        answer = input("").lower()
        if card_term == answer:
            points += 1
            del item_list[card_term]
            item_list_condensed.remove(card_term)
        else:
            print(f"Incorrect. The correct term is {card_term}.")
    return points

#End message processes
def point_ranking(points):
    if points == 15:
        tier_message = "S-tier! You got all of them right! Keep on ballin and ace that test!"
    elif points > 12:
        tier_message = f"A-tier! You've got a little bit of work to do, but {points} right isn't bad!"
    elif points > 9:
        tier_message = f"B-tier. You got {points} right, which is most of them, but it would still be smart to do some more review."
    elif points > 6:
        tier_message = f"C-tier. You got {points} right. You had better review those terms some more."
    elif points > 3:
        tier_message = f"D-tier. That's what it looks like you'll get on the test if you don't work on your terms more. You only got {points} right."
    elif points > 0:
        tier_message = f"F-tier. You only got {points} right! Are you even an accounting student?"
    else:
        tier_message = "Impressive! You didn't get a single one right! You should try taking accounting sometime to find out what these"
        " strange words mean."
    return tier_message

yourname = name_test()

flashcard_game_points = flashcard_picker(accounting_terms)

final_output = point_ranking(flashcard_game_points)

#Output
print(f"\nThanks for using the flashcards, {yourname}! Let's take a look at your score:")
print(f"\n{final_output}")
