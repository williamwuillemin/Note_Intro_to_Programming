a = "15"
b = 4 
c = 2.5 
d = False

print(a)
# return 15

## Exericse 1.1
print(type(a))
print(type(b))
print(type(c))
print(type(d))
# return the type of data for each
# str = text, integers = full number, float = number reel, boolean = TRUE or FALSE

print(str(c)) # str, int or float, bool only create a temporary change for the function if you want to save it you need to do it under: c = str(c)
print(type(c))

## Exercise 1.2 
A_B = int(a) + b
print(A_B)

## Exercise 1.3
D_integer = int(d)
print(D_integer)
# return the boolean as a 0 (why not a 1 and how do you do for a 1 ?)
# FALSE = 0 , TRUE = 1
D_boolean = bool(D_integer)
print(D_boolean)

e = True
e_integer = int(e)
print(e_integer)
# exactly TRUE is then equal to 1


## Exercise 2
# creation of a list
animals = ["cat", "dog", "rabbit", "horse"]

# Print the first animal
print(animals[0])
# note that the first element is a 0 not a 1 in the list

# Print the last animal
print(animals[3])

# Add ‘hamster’ to the list
animals.append("hamster")
print(animals[4]) # if starts at the end should return hamster

# Remove ‘rabbit’ from the list
animals.remove("rabbit")
print(animals[3]) # should return hamster now that the rabbit is gone.

# Print the length of the list.
print(len(animals))

# Print the final list of all the elements
print(animals)


## Exercise 3 (Boolean Expression)
5 > 3 and 2 < 1 # false
10 == "10" # false as integer and string are not the same type of data
not (4 >= 4) # false
"cat" in ["dog", "cat", "bird"] # true
print(5 > 3 and 2 < 1)
print(10 == "10")
print("line 3", not (4 >=4))
print("line 4", "cat" in ["dog", "cat", "bird"])

## Exercise 4 (Basic if Statements)
temperature = 18
if temperature < 10:
    print("Cold")
elif temperature >= 10 and temperature <= 20:
    print("Mild")
else:
    print("Warm")

## Exercise 5 Simple Loop
numbers = [4, 7, 1, 9, 2]
# Loop over the list and print each number
for digits in numbers:
    print(digits)
# Print only numbers greater than 5
for digits in numbers:
    if digits > 5:
        print(digits)
# Compute the sum of all numbers using a loop
print("New Exo")

total = 0 
for digits in numbers:
    total += digits
print(total)
print(sum(numbers))
# note that the final print need to be outside of the loop otherwise it prints for each new number the current total but if you only want the final sum then put it at the end
# note that the accumulator is += and =+ simply transform every number in positive

## Exercise 6 (Debug Task)
age = 20
"""
if age = 18:
    print("Exactly 18")
"""
# a single = is an assignement opperator so it means that age is equal to 18 (store a new value - assignement opperator) and what we want is to check if two things are equal and in this case it would be == which check if two things are equal ( equality operator)
if age == 18:
    print(f"Exactly {age}")
else:
    print(f"Not 18 but {age}")

## Exercise 7 (Lists)
orders = [120, 45, 300, 89, 15, 220, 60, 500, 75]
# print the first order
print(orders[0])
# print the last order
print(orders[-1])
# print how many oders there are
print(len(orders))
# print the highest order
print(max(orders))
# print all orders above 100
for n in orders:
    if n > 100:
        print(n)
# count how many oders are below 50
count_50 = 0
for n in orders:
    if n < 50:
        count_50 += 1
print(count_50)
# Create a list of orders above 200
large_orders = []
for order in orders:
    if order > 200:
        large_orders.append(order)
print(large_orders)
# compute the total revenue using a loop
orders = [120, 45, 300, 89, 15, 220, 60, 500, 75]
revenue = 0
for n in orders:
    revenue += n
    # print(f"The updated revenue are {revenue}")
print(f"The total revenue of the company are {revenue} CHF")
# count the average order value (do not use sum())
value = 0
for n in orders:
    value += n
average = value / len(orders)
print(f"The average size of order is {average}")
# 2) Average order value (do not use sum())
count = 0
total = 0
for order in orders:
    total += order
    count += 1
avg = total / count
print(avg)
# create a new list called large:orders that contains only orders under 50 and above 200.
count_50_200 = 0
for n in orders:
    if n >= 50 and n <= 200:
        count_50_200 += 1
print(count_50_200)
# remove all oders below 50 from the orignial list
new_orders = []
for n in orders:
    if n >= 50:
        new_orders.append(n)
orders = new_orders
print(orders)
## Challenge 1
max1 = None
max2 = None
for n in orders: 
    if (max1 is None) or (n > max1):
        max2 = max1
        max1 = n
    elif (n != max1) and ((max2 is None) or (n > max2)):
        max2 = n
print("Highest:", max1)
print("Second highest:", max2)
## Challenge 2
found_over_400 = False
for n in orders:
    if n > 400:
        found_over_400 = True
        break
print(found_over_400)


## Exercise 8 (Dictionaries)
gdp = {
    "USA": 25000,
    "China": 18000,
    "Germany": 4000,
    "Japan": 4200,
    "India": 3500
}
# print the GDP of Germany
print(gdp["Germany"])
# print how many countires are in the dictionary
print(len(gdp))
# add a new coutnry: "Brazil with GDP 2100"
gdp["Brazil"] = 2100
# Update Japan's GDP to 4300
gdp["Japan"] = 4300
# remove "India" from the dictionary
del gdp["India"]
print(gdp)
# print all the country names (loop)
for names in gdp.keys():
    print(names)
# print all GDP values
for GDP in gdp.values():
    print(GDP)
# print each country and its GDP in the format: China : 18000
for country, values in gdp.items():
    print(f"{country}: {value}")
# print all countries with GDP above 5000.
for countries, values in gdp.items():
    if values > 5000:
        print(f"The countries with an important GDP are {countries}")
# count how many countries have GDP below 5000.
gdp_below_5000 = []
for countries, values in gdp.items():
    if values < 5000:
        gdp_below_5000.append(countries)
print(gdp_below_5000)
large_economies = {}
for countries, values in gdp.items():
    if values > 10000:
        large_economies[countries] = values
print(large_economies)
# Compute the total GDP of all countries
total_gdp = 0
for n in gdp.values():
    total_gdp += n
print(total_gdp)
# compute the average GDP
total_gdp1 = 0
total_country_nb = 0
for n in gdp.values():
    total_gdp1 += n
    total_country_nb += 1
average_gdp = total_gdp / total_country_nb
print(f"The average country GDP is {average_gdp}")
print(len(gdp))
# find the country with the highest GDP
max_gdp = None
max_country = None
for country, n in gdp.items(): # need to start with the key (country_name) and then with the value (country_value)
    if max_gdp == None or max_gdp < n: # note that none has to be the first part as otherwise it cannot compare a result with character 
        max_gdp = n
        max_country = country
print(f"{max_country} : {max_gdp}")

# Exercise 9 (Your first Economic Function)
def calculate_real_gdp(nominal_gdp, deflator):
    """
    Calculates Real GDP given Nominal GDP and the GDP Deflator.
    """
    # Calculate the real value
    real_gdp = (nominal_gdp / deflator)* 100
    # return real_gdp
    return real_gdp
# test the function
test_nominal = 15000
test_deflator = 120
# call the function and save the output
my_real_gdp = calculate_real_gdp(test_nominal, test_deflator)
print(f"The Real GDP is: {my_real_gdp}")
print(calculate_real_gdp(deflator = 120, nominal_gdp = 15000))


# Project:
base = {"bread": 2.0, "milk": 1.5, "eggs": 3.0, "rice": 2.5}
current = {"bread": 2.4, "milk": 1.8, "eggs": 2.9, "rice": 2.7}
# Optional weights (budget shares). These should sum to 1.0, but don't assume they always will.
weights = {"bread": 0.35, "milk": 0.25, "eggs": 0.1, "rice": 0.3}
# Task 1
def check_same_items(base_prices, current_prices):
    set_of_base_items = set(base_prices.keys()) # define new set (no duplicate, no order) using the key in the dictonary that we put as variable in the function
    set_of_current_items = set(current_prices.keys())
    return set_of_base_items == set_of_current_items
print(check_same_items(base, current))
# Task 2
def basket_cost(prices):
    cost = sum(prices.values()) # the price of buying one basket of good (sum of the price of one unit of all good)
    return cost
print(basket_cost(base))
print(basket_cost(current))
# Task 3
def basket_cost(prices, weights = None):
    if weights is None:
        return sum(prices.values())
    else:
        total = 0
        for item, price in prices.items():
            w = weights.get(item)
            total += price * w
        return total
# Task 4
def price_index(base_prices, current_prices, weights = None):
    if not check_same_items(base_prices, current_prices):
        print("Error: Base and current baskets must contain the same items")
        return None
    #compute base cost
    base_cost =basket_cost(base_prices, weights)
    if base_cost == 0:
        print("Error: Base basket cost is 0, cannot compute index.")
        return None
    # compute current cost
    current_cost = basket_cost(current_prices ,weights)
    # calculate index
    index = (current_cost / base_cost) *100
    return index
# Task 5 
# Final example: use the full price index calculator
unweighted_index = price_index(base, current)
weighted_index = price_index(base, current, weights)
print(f"Unweighted price index: {unweighted_index:.2f}") # 2f means that it rounds to two decimal
print(f"Weighted price index: {weighted_index:.2f}")






        












