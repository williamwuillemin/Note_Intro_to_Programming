### Python Basics: Variables, Comments, and Printing
## 1. Variable and Assignment
# Assigning values to variables
country_name = "Switzerland"
inflation_rate = 1.2
# in the first case it is str, float
# Naming Best Practices: Use descriptive names and separate words with underscores (this is called snake_case). gdp_growth_2023 is much better than x.

## 2. Comments
# This calculates the real interest rate
nominal_rate = 5.0
inflation = 2.0
real_rate = nominal_rate - inflation  # You can also put comments at the end of a line

## Printing and f-strings
# Often, you will want to combine text and variables in your output. The modern, cleanest way to do this in Python is using f-strings (formatted strings). Simply place an f right before the opening quotation mark, and put your variables inside curly braces {}.
country = "Japan"
unemployment = 2.6
# The 'f' tells Python to look for the curly braces and insert the variables
print(f"The unemployment rate in {country} is currently {unemployment}%.")
# should return: The unemployment rate in Japan is currently 2.6 %.


### Data Types and Basic Structures
# int: (Integer) Whole numbers without decimals. Example: Population count, number of years (2024).
# float: (Floating Point): Numbers with decimals. Example: Interest rates (0.05)
# str: (String): Text data. In Python, you wrap these in quotes. Example: ‘Switzerland’
# bool: (Boolean) Binary logic. It is either True or False
# NoneType: None

## Data Type
x = 10
print(type(x))
# int
y = 10.9
print(type(y))
# float
s1 = 'Hello World'
print(type(s1))
# str
example_bool = True
print(type(example_bool))
# boolean
var = None
print(type(var))
# NoneType

# Adding 'int' and 'str' will raise an error
# 1 + "12"

## type of Conversions
# int(): converts to integer
# float(): converts to float
# str(): converts to string
# bool(): converts to boolean
a_string = "12"
a_num = int(a_string)
print(a_num + 2)

## Basic Data Structure
# a list is an ordered mutable collection of items.
# Creating a list
countries = ["Argentina", "Brazil", "Switzerland"]

# Accessing by index
print(countries[0])   # First item
print(countries[-1])  # Last item

# Lists are mutable
countries.append("Japan")
print(countries)
# Important: Python uses zero-based indexing. This means it starts counting at 0, not 1. So the first item is at index [0], the second is at [1], and so on.

# A tuple is an ordered collection of items, just like a list, so you can use indexing ([0], [-1]) and it preserves order. The key difference is that tuples are immutable: once created, you can’t change, add, or remove elements.
# Creating and Indexing a Tuple
# Tuples: ordered + immutable
coords = (47.3769, 8.5417)  # (latitude, longitude)

print(type(coords))
print(coords[0])   # first item
print(coords[-1])  # last item

coords1 = (12 , -1 , 4)
print(type(coords1))
print(coords1[0])
print(coords1[1])
print(coords1[2]) # the last element is 2 and is comprised
print(coords1[-1]) # -1 automatically give us the last element 

# the difference between TUPLE and list is the type of paranthesis: TUPLE = (), List = []
"""
This would raise an error because tuples are immutable:
coords[0] = 0
It means the tuple cannot be change once it has been created
"""

# Dictionary is a “mapping” tool. Every item has a label (the key) and a value. Think of it as real dictionary or an address book. You look up the “name” (key) to find the “info” (value). Dictionaries use curly braces { }, colons : to separate keys from values, and commas to separate entries.
# Dictionary
country_data = {
    "name": "Japan",
    "unemployment_rate": 2.6,
    "is_island": True
}
# Accessing info via the label
print(country_data["unemployment_rate"]) # Returns 2.6
print(type(country_data))
print(str(country_data))
# create the entier dictonary into a readable string
print(bool(country_data)) # will return true as it is not empty


# A set is an unordered collection of unique elements:
# - unordered –> no indexing 
# - unique –> duplicates are automatically removed

# Set
currencies = {"USD", "EUR", "USD", "CHF"}
print(currencies) # Result: {'USD', 'EUR', 'CHF'}

s = {}       # This is NOT a set — it is an empty dictionary
s = set()    # This is an empty set
# it make the difference between a set and a dictorany with the : of the dictonary and the , of the set.
# Set follow the same logic as mathematics and we can use:
A = {"USD", "EUR", "CHF"}
B = {"EUR", "JPY", "USD"}
print(A & B)  # Intersection
print(A | B)  # Union
print(A - B)  # Difference

# Working with lists
"""
Indexing and Slicing
The first item has index 0
You can find the last item with index -1
Slicing: list[start : stop]
The start index is included
The stop index is not included
"""
# 0. Indexing and slicing

countries = ["USA", "CAN", "MEX", "GBR"]

print(countries[0])  # First Item
print(countries[2])  # Third Item
print(countries[-1]) # Last Item

# Get the first three countries (indices 0, 1, and 2)
# It stops at index 3 and does NOT include it.
subset = countries[0:3]
print(subset)
# Get the first three countries 
print(countries[:3])
# Get everything from the third country onwards
print(countries[2:])
countries.append('GER')   # adds 'GER' in the last position
print(countries)
countries.remove('MEX')   # removes 'MEX' from list
print(countries)
countries.pop()     # removes last item from list
print(countries)


# Important difference:
# Create a new list of currencies
currencies = ["USD", "EUR", "JPY", "GBP"]
# 1. The RIGHT way: Just call the method. 
# It changes the list directly (in-place).
currencies.remove("GBP")
print(f"Correctly updated list: {currencies}")

"""
# 2. The WRONG way:
# Trying to assign the result back to the variable.
currencies = currencies.remove("JPY") # this create an empty list
# Let's see what happened to our list...
print(f"Oops! The list is now: {currencies}")
print(f"The data type is: {type(currencies)}") # The list is completely gone!
"""
# note that the function : .count(x) count how many times a value appears, .index tells you the exacty position of a specific value
print(currencies.count("EUR"))
print(currencies.index("EUR"))

# you can check if a value is contained or not with the list with in 
# Is 'POR' in the countries list?
'POR' in countries

# one can also play with the order of the list with : .sort() (ranking a-z or 0-9), .reverse() (it flips the current order of the list)
countries.sort()
print(countries)
countries.reverse()
print(countries)

"""
len(): Number of items
sum(): The total of all items (requires numeric data)
min() and max()
"""
print(len(countries))
prices = [4.2, 3, 6]
print(len(prices))
print(sum(prices))
print(max(prices))


# Working with Dictionaries
# Dictionary
country_data = {
    "name": "Japan",
    "unemployment_rate": 2.6,
    "is_island": True
}
"""
country_data['GDP'] # Will return an error because GDP doesn't exist as a key
"""
print(country_data.get('GDP'))
print(country_data.keys()) # gives the list of all the element inside of the dictionary
print(country_data.get('name'))
"""
Adding: dict['new key'] = new_value
Updating: dict['existing key'] = changed_value
Removing: del dict["key to remove"]
"""
country_data["GDP"] = 10
print(country_data.keys())
print(country_data.get("GDP"))
country_data["GDP"] = 20
print(country_data.get("GDP"))

# Update: The key 'unemployment_rate' already exists
country_data["unemployment_rate"] = 2.8
print(country_data['unemployment_rate'])
# Add: The key 'gdp_billions' does NOT exist yet
country_data["gdp_billions"] = 4200
print(country_data['gdp_billions'])
# Permanently remove the 'is_island' key and its value
del country_data["is_island"]
print(country_data)

# If you need to add or change several pieces of data at the same time, doing it line by line gets tedious. Instead, you can use the .update() method and pass it a new dictionary containing all the keys and values you want to add or overwrite.
# Update one existing key and add two brand-new keys simultaneously
country_data.update({
    "unemployment_rate": 2.5,        # This overwrites the old 2.6
    "population_millions": 125.1,    # This is a new key
    "currency": "JPY"                # This is a new key
})
print(country_data)
print(country_data.keys())
print(country_data.values())
print(country_data.items())
# Note: These commands return special objects (e.g., dict_keys), you can read them like a list, so for inspection it’s no problem. But if you want to use them like a normal list (like getting the first item with [0]), you need to convert them first using the function list()
list(country_data.keys())[0]
# [0] go and get the first indication for every key 
print('unemployment_rate' in country_data)  # Returns True
print(2.6 in country_data)                  # Returns False (because 2.6 is a value, not a key)


# Nested Dictionaries
# you need to put a dict inside of a dictionary {} with the title as the main key value (after that they work in level so you need to indicate that you want to fetch the first information in the first level and then the second info on the second level )
countries = {
    "Japan":  {"Name": "Japan", "Inflation": 2.6, "GDP": 4200},
    "USA": {"Name": "United States of America", "Inflation": 3.1, "GDP": 25000}
}
print(countries.keys())
print(countries.get("Japan")) # returns value for Japan (all the value)
print(countries.get("Japan").get("GDP"))


## Control Flow
# use of condition to only run certain part of the code - if inflation > 2%, then increase interest rates
"""
== : Equal to (Note the double equals! Single = is for assigning variables).
!= : Not equal to.
> / < : Greater than / Less than.
>= / <=: Greater or equal / Less or equal
"""
# the computer will then check if TRUE or FALSE
print(2 == 3)
print(5 == 5)
print(10 != 3)
print(10<12)
print(12<10)
print(12<=10)
print(10<=12)
print(10<=10)
# we use and / or for multiple condition work together (inflation and unemployment)
x = 7
print(x > 5 and x < 10)     # True
print(x > 10 or x < -10)    # False
print(not x > 3)            # False - this translate into x is not greater than 3 and in our case it is false as x is greater than 3
print(3)
# Example eligibility rule: 
# you qualify if you (have a student ID OR are a member) AND you’re over 18.
age = 17
student = True
member = False
eligibility1 = (student or member) and age >= 18
eligibility2 = student or (member and age >= 18)    # not correct
print(eligibility1)     # False
print(eligibility2)     # True
# in and not in: To check membership, for example for lists. Crucial in for loops.
# isinstance(object, classinfo): checks whether an object is an instance of a specific class (type).
currencies = ['USD', 'CHF', 'EUR']
print('USD' in currencies)    # is 'USD' in the list?
print(isinstance('USD', float)) # is 'USD' a float?

# if: the mandatory starting point. You can only have one if at the top of the chain. If condition1 is true then the code is executed and none of the other conditions are checked.
# elif: else if, you can state a second (or more) condition. If condition1 is False then it will move to the next condition and check. As soon as one of the conditions is true it will no longer check the rest.
# else: The Catch-All (else): The else block acts as a safety net. It handles every possible scenario that wasn’t specifically covered by the if or elif statements.
# The indentation: This is the most important visual cue. Everything indented under a condition “belongs” to that condition.
# Our data
inflation_rate = 3.5

# Decision Tree
if inflation_rate > 5.0:
    status = "High Inflation"
    action = "Aggressive Rate Hike"
elif inflation_rate >= 2.0:
    status = "Target Range"
    action = "Hold Rates Stable"
else:
    status = "Low Inflation"
    action = "Consider Stimulus"
# Print the result
print(f"Status: {status}. Recommended Action: {action}.")


# bad case
inflation = 12.0
# WRONG: Using multiple 'if' statements
if inflation > 10:
    risk = "High"
if inflation > 5:
    risk = "Medium"
print(f"Inflation: {inflation} --> Risk = {risk}")
# if are the central nod of all the architecture so they reboot the entier structure every time
# You can use multiple if statements and get the correct result by making the conditions mutually exclusive (for example, if inflation > 10: followed by if inflation > 5 and inflation <= 10:). However, elif chains are still preferred for two reasons:
# Efficiency (Speed): This is the big one. In an if / elif / else chain, as soon as one condition evaluates to True, Python skips the rest of the chain completely. If you have 10 conditions and the first one is true, Python skips the next 9. If you use 10 separate if statements, Python is forced to calculate and evaluate all 10 conditions every single time, even if it already found the answer on line one.
# Signaling Intent (Readability): When another programmer (or you, six months from now) reads an elif chain, it immediately communicates: “These are mutually exclusive options; only one of these things can happen.” When you read a series of independent if statements, the assumption is: “These are separate checks, and multiple things might trigger at the same time.”

"""
# Nested Conditions:
if outer_condition: 
    # if outer_condition is True, check inner_condition
    if inner_condition: 
        # if inner_condition is also True: ... 
    else:
        # if inner_condition is not True: ...
else:
    # if outer_condition is not true, don't even check the inner_condition.
"""

## For Loop:
# A for loop solves this. It tells Python: “Take this collection of data, look at the very first item, run a block of code on it, and then repeat that process for the next item until you run out of items.” It is your primary tool for automating repetitive tasks over a dataset.
# for item in collection:
    # Do something with item (item are temporary variable you create - the current thing the loop is holding, collection - the list, tuple or dictionary you are looping through)
gdp_growth_rates = [2.5, -1.2, 0.5, -2.1, 3.2]
for rate in gdp_growth_rates:
    print(rate)

# we name the variable in the tuple as rate and the collection is our list
# use logic inside the loop: 
# Combining Loops and Logic
gdp_growth_rates = [2.5, -1.2, 0.5, -2.1, 3.2]

for rate in gdp_growth_rates:
    if rate < 0:
        print(f"Warning: Negative growth detected ({rate}%)")

## Exercise 1 (accumulator)
total_growth = 0
gdp_growth_rates = [2.5, -1.2, 0.5, -2.1, 3.2]
for rates in gdp_growth_rates:
    total_growth = sum(gdp_growth_rates)
average_growth = total_growth/ len(gdp_growth_rates)
print(average_growth)

### += means add to itself (hence the creation of the total growth of 0 at the beginning)
total_growth = 0
gdp_growth_rates = [2.5, -1.2, 0.5, -2.1, 3.2]
for rate in gdp_growth_rates:
    total_growth += rate  # accumulate each rate
average = total_growth / len(gdp_growth_rates)  # after the loop
print(average)  # Output: 0.58

## Exercise 2 (create a new list)
positive_years = []
for rate in gdp_growth_rates:
    if rate > 0:
        positive_years.append(rate)
print(positive_years)

# Usually, a for loop just hands you the items in a list one by one. But sometimes, you need the data and its exact position in the list. The enumerate() function wraps around your list (or anything that is iterable) and hands you two things on every pass: an automatic counter (starting at 0) and the item itself –> It gives you (index, value) at each iteration
# A 5-year forecast of inflation rates
forecasted_inflation = [2.5, 2.2, 2.0, 1.9, 1.9]

# 'i' gets the index (0, 1, 2...)
# 'rate' gets the actual inflation value
for i, rate in enumerate(forecasted_inflation):     
    print(f"{i}: {rate}")

# enumerate the rate with an attached to their specific position
# A 5-year forecast of inflation rates
forecasted_inflation = [2.5, 2.2, 2.0, 1.9, 1.9]
base_year = 2026

# Create an empty dictionary to store our results
inflation_dict = {}

# 'i' gets the index (0, 1, 2...)
# 'rate' gets the actual inflation value
for i, rate in enumerate(forecasted_inflation):
    # Calculate the calendar year using the index 'i'
    current_year = base_year + i 
    # Add a new key-value pair to our dictionary!
    inflation_dict[current_year] = rate
print(inflation_dict)
print(inflation_dict.get(2027))
# python basic behavior is only to look at the key (the label) and ignore the data
# You can either loop through the dictionary directly, or explicitly add .keys() to the end of the dictionary name. Both do the exact same thing, but adding .keys() is often preferred because it makes your code easier to read.
# Our dictionary of GDP data (in billions)
country_gdp = {
    "Japan": 4200, 
    "Germany": 4400, 
    "USA": 25000
}
# Python defaults to the keys (the country names)
print("--- Default Loop ---")
for country in country_gdp:
    print(country)
# This does the exact same thing, but clearly signals your intent!
print("\n--- Explicit Loop ---")
for country in country_gdp.keys():
    print(country)

"""
for key, value in inflation_dict.items():
    print(key, value)
for key in inflation_dict.items():
    print(value)


for key, value in dict.items(): 
# Do something with key
# Do something with value
"""

# Our dictionary of GDP data (in billions)
country_gdp = {
    "Japan": 4200, 
    "Germany": 4400, 
    "USA": 25000
}

# We create TWO temporary variables: 'country' for the key, 'gdp' for the value
for country, gdp in country_gdp.items():
    print(f"The GDP of {country} is ${gdp} billion.")


## very useful 
# range create a random - range(start, stop)
import random
balance = 100
# Repeat the "gamble" 5 times
for i in range(5):
    print(i)
    outcome = random.choice([-10, 10]) # Lose 10 or win 10
    balance = balance + outcome
    print(f"Current balance: {balance}")
# The loop runs exactly 5 times regardless of the data inside.
# use break or continue for loops with conditional
# Example: Stop searching once we find what we need
numbers = [3, 7, 12, 5, 19]
for n in numbers:
    if n > 10:
        print("Found:", n)
        break
numbers = [3, -1, 7, -5, 10]
# it is the skip button (stop reading the code for the button at hand and go directly to the next case while reading from the beginning)
for n in numbers:
    if n < 0:
        continue
    print(n)
# safe case in order to deal the NA and avoid crashes
# A messy dataset with some bad entries
revenue_data = [150, 200, None, 300, "Fslj", 400]

total_revenue = 0

print("Calculating total revenue...")

for item in revenue_data:
    # SAFETY CHECK: If the item is not a whole number, skip it!
    if type(item) is not int:
        print(f"  -> Skipping invalid data: {item}")
        continue    
    # If we make it here, the data is safe to add
    total_revenue = total_revenue + item
print(f"Total valid revenue: {total_revenue}")

# A for loop is used when you know exactly how many times you want to run a code, or when you are iterating through a specific collection (like a list).
# A while loop is used when you don’t know how many times it will take; you just want to keep going until a specific condition changes.
# A while loop checks a condition. If it is True, it runs the code. Then it jumps back up and checks again. It repeats this forever until the condition finally evaluates to False.
"""
while condition:
    # Code to run
    # (Important: You must change something here 
    # so the condition eventually becomes False!)
"""
debt = 100          # Total debt
target_level = 75   # Debt target
repayment = 5
years = 0

# Keep running as long as debt is above the target_level
while debt > target_level:
    # We update the variables on every pass...
    debt = debt - repayment
    years = years + 1
    print(f"Year {years}: Debt is now {debt}")
    

print(f"Goal reached in {years} years.")
# with while loop if never false then run forever and thus make your computer crash
# need to add a break to avoid losing everything
"""
# --- THE EMERGENCY BRAKE ---
    if years >= max_years:
        print(f"WARNING: Limit of {max_years} years reached! Stopping simulation.")
        break  # <--- This instantly stops the while loop
    # ---------------------------
"""

# list of comprehension are loops but inside braket [] -> [expression for item in collection]
inflation_pct = [2.5, 3.1, 1.8, 5.2]    # original list
# Transforming values with a for loop: 
inflation_decimals = []             
for rate in inflation_pct:
    inflation_decimals.append(rate / 100)
# Transforming values with a list comprehension:
inflation_decimals = [rate / 100 for rate in inflation_pct]
print(inflation_decimals)

# using with if:
inflation_pct = [2.5, 3.1, 1.8, 5.2] 
high_inflation = [rate for rate in inflation_pct if rate > 3.0]
print(high_inflation)


## function
"""
Python uses the def keyword (short for define) to create a function. Like if statements and for loops, functions rely on the colon and indentation.
The Header: def This tells Python you are creating a function. The name should be descriptive and use snake_case (lowercase with underscores).
Parameters (Inputs): These are the variables you “pass” into the function. You can have many parameters, or none at all.
The Body: This is where the actual math or logic happens. It must be indented.
The return statement (output): The return keyword tells the function to “hand back” the final result to the main program.
Docstring: you document functions inside the code using “Docstrings” (triple quotes """""")"""
"""
def function_name(parameters):
    # The "Body" of the function (Indented)
    return value
"""
# Example
def get_growth_rate(present, past):
    """Calculates the percentage growth rate."""
    growth = ((present - past) / past)
    return growth

# Using the function (Calling it)
gdp_2023 = 550
gdp_2022 = 500

rate = get_growth_rate(gdp_2023, gdp_2022)
print(f"The growth rate was {rate*100}%") 
# Output: The growth rate was 10.0%

def print_growth_rate(present, past): 
    growth = ((present - past) / past)
    print(growth)
print_growth_rate(gdp_2023, gdp_2022)
test = print_growth_rate(gdp_2023,gdp_2022)     # This will print the growth rate
print(test)            

def get_gdp_per_capita(gdp, population):
    # Safety check: Prevent division by zero!
    if population <= 0:
        print("Warning: Invalid population data.")
        return None  # Safely return a 'blank' value instead of crashing
        
    # If the population is valid, it skips the if-block and runs this:
    return gdp / population

# Testing the safety check
bad_data_result = get_gdp_per_capita(5000, 0)
print(f"The calculation returned: {bad_data_result}")

# Default arguement
# You can set a default value for an argument when you define the function: def my_function(arg1, arg2=default_value) When defining your function, parameters without defaults must always come first! Any parameter with a default value must be placed at the very end of the parentheses.
# Example
def apply_discount(price, discount=0.10):
    # If the user doesn't provide a discount, it defaults to 10%
    return price * (1 - discount)
print(apply_discount(100))        # Returns 90.0 (uses default)
print(apply_discount(100, 0.25))  # Returns 75.0 (overwrites default)
def get_stats(data_list):
    total = sum(data_list)
    average = sum(data_list) / len(data_list)
    return total, average # Returns a Tuple: (total, average)

# You can "unpack" them directly into two variables
my_sum, my_avg = get_stats([10, 20, 30])
print(my_sum)
print(my_avg)

## Structure of a function (positional vs keyword arguements)
# When a function has multiple parameters, you have two ways to pass the data in:
# Positional Arguments: By default, Python assigns values based on the order they appear in the parentheses. When you call the function function(value1, value2, value3) it assumes that parameter1=value1, …
# Keyword Arguments: When you call the function you can explicitly name the parameters using the name=value syntax. function(parameter1 = value1, parameter2=value2, parameter3 = value3). Then the order no longer matters.
def get_bond_yield(price, coupon, maturity):
    return (coupon + (100 - price) / maturity) / ((100 + price) / 2)

# Option A: Positional (Order matters!)
print(get_bond_yield(95, 5, 10))

# Option B: Keyword (Order doesn't matter, much clearer!)
print(get_bond_yield(maturity=10, coupon=5, price=95))


## Writing good Docstrings:
# What does it do? (One-line summary)
# What does it need? (Arguments/Parameters)
# What does it give back? (Returns)
# First line Rule: Always start with a concise, one-sentence summary of the function’s purpose. It should start with an imperative verb (e.g., “Calculates,” “Converts,” “Filters”).
# Explicit Types: mention the Data Type for every argument and the return value.

# def calculate_elasticity(price_change, quantity_change):
"""
    Calculates the Price Elasticity of Demand using the midpoint method.

    Args:
        price_change (float): The percentage change in price (as a decimal).
        quantity_change (float): The percentage change in quantity (as a decimal).

    Returns:
        float: The absolute value of the elasticity coefficient.
    """
    # return abs(quantity_change / price_change)

# Local Versus Global Scope
# Local Scope: Variables created inside a function are completely destroyed and forgotten by the computer the moment the function finishes running.
# Global Scope: Variables created in the main body of your notebook can be read inside a function, but it is very bad practice to try and change them from inside the function.
x = 10 # Global variable

def my_function():
    x = 5  # This creates a NEW local variable 'x', it doesn't change the global one
    print(f"Inside: {x}")

my_function()
print(f"Outside: {x}") 

# Output: 
# Inside: 5
# Outside: 10

# Lambda Functions
# are anonimous functions
"""
Basic Syntax: lambda arguments: expression

lambda: The keyword that tells Python “I am starting an anonymous function.”
arguments: The inputs (like x or y).
:: The separator between inputs and the logic.
expression: The single calculation or action to perform (this is automatically returned).
"""
# A simple function to square a number
square = lambda x: x**2
print(square(4)) # 16

# A list of GDP growth rates
growth_rates = [2.1, -5.4, 1.5, -0.8, 3.2]
# Python's normal sort() would put -5.4 first. 
# We use a lambda to say: "Sort these by looking at their absolute value instead."
growth_rates.sort(key=lambda x: abs(x))
print(growth_rates)
# Output: [-0.8, 1.5, 2.1, 3.2, -5.4] 
# (-5.4 is at the end because it is the largest magnitude change!)

gdp_data = [4.2, -1.5, 0.8, -2.2, 3.1]
# Keep only the negative values (recessions)
recessions = list(filter(lambda x: x < 0, gdp_data))
print(recessions) 
# Output: [-1.5, -2.2]
help(filter)
