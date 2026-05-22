'''
Emmet Evans: IS 303 - A04

Recipe Scaler
This program takes the famous AI-generated Marshmallow and Cigarette Casserole and changes ingredient weight automatically based
on the amount of servings a user hopes to have! (The default is 4 servings.) Thrill your friends with this never-before-seen-in-
real-life recipe! After serving this, though, you may have some never-again-seen-in-your-life friends, so fair warning. It will
also tell you by when you should finish off the casserole before it goes bad.

Inputs:
- Number of desired servings
- Date in which casserole will be cooked

Processes:
- valid_servings: validates user input for number of desired servings (max of 400. Hey, some people have lots of friends.)
- fresh_time: determines the date in which food expires
- ingredient_weight: determines how many ingredients are needed based on serving size

Output:
- print full recipes with updated ingredient sizes
'''
from datetime import datetime, timedelta

ingredients = {
        "marshmallows":60,
        "eggs":7,
        "marlboro ciggarettes":10,
        "brown sugar (tbsp)":4,
        "salt (tsp)":2,
        "more eggs":3
    }

def timeline(year, month, day):
    buy_date = datetime(year,month,day)
    cook_deadline = buy_date + timedelta(days=27)
    string_deadline = cook_deadline.strftime("%B %d, %Y")
    return string_deadline

def valid_time(time_ok=False):
    while not time_ok:
        try:
            date = []
            year = int(input("Please enter this year (YYYY): "))
            month = int(input("Please enter the month in which you will purchase the ingredients: (MM) "))
            day = int(input("Please enter the day you plan on purchasing ingredients: (DD) "))
            if year < 1900 or year > 2300 or month < 1 or month > 12 or day < 1 or day > 31:
                print("Please enter a valid date.")
            else:
                time_ok=True
                date.append(year)
                date.append(month)
                date.append(day)
            return date
        except ValueError:
            print("That is not a valid number. Please try again.")

def ingredient_weight(servings,ig):
    for i in ig:
        ig[i] = ig[i] * servings
    return ig

def valid_servings(serve_ok=False):
    while not serve_ok:
        try:
            serving_num = int(input("How many servings would you like? "))
            if serving_num < 1:
                print("Please enter a positive number.")
            elif serving_num >= 400:
                print("That's way too much! What, are you trying to feed an army or something?")
            else:
                serve_ok=True
                return serving_num
        except ValueError:
            print("That is not a valid number. Please try again.")

date1 = valid_time()
cook_when = timeline(date1[0],date1[1],date1[2])

servings_number = valid_servings()

final_ingredients = ingredient_weight(servings_number,ingredients)

#Output
print(f"\nIt's time to get cooking! Since you want {servings_number * 4} servings, this is how much of each ingredient you'll want: {final_ingredients}\n"
    f"\nYou should cook and eat your scrumptious marshmallow & cigarette casserolle on {cook_when} by the latest.")


