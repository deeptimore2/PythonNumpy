import numpy as np

#---Example 1 -Generate a single Random number
print("------Example 1 -Generate a single Random number----------- ")
data = np.random.rand(10) # 10 random numbers between 0 and 1
print("Random number sampled from a standard normal distribution:",data)

#---Example 2 - Generates an array of n random numbers.
print("------Example 2 - Generates an array of n random numbers.----------- ")
n = 5
random_numbers = np.random.randn(n)
print("Array of", n, "random numbers sampled from a standard normal distribution:")
print(random_numbers)


#---Example 3 - Generates a 2D array with m rows and n columns of random numbers.----.
print("------Example 3 - Generates a 2D array .----------- ")
m = 3
n = 2
random_numbers_2d = np.random.randn(m, n)
print("2D array of random numbers sampled from a standard normal distribution (", m, "rows x", n, "columns):")
print(random_numbers_2d)

#---Example 4 - Generates a 2D array with m rows and n columns of random numbers.----.
print("------Example 4-  Generates a 2D array .----------- ")

# Define an array of elements
elements = ['a', 'b', 'c', 'd', 'e']

# Generate a random sample from the array
random_sample = np.random.choice(elements)
print("Randomly sampled element:", random_sample)

#-------Example 5: Shuffles the contents of an array in place.------.
print("------Example 5 . Shuffles the contents of an array in place---------- ")

# Define an array of elements
elements = ['a', 'b', 'c', 'd', 'e']

# Shuffle the array in place
np.random.shuffle(elements)
print("Shuffled array:", elements)


#-------Example  6: Real world example -Restaurant------.
print("------Example  6: Real world example -Restaurant---------- ")

# Define a list of dishes on the menu

menu = [
    "Spaghetti Carbonara",
    "Chicken Alfredo",
    "Margherita Pizza",
    "Cheeseburger",
    "Caesar Salad",
    "Fish and Chips",
    "Pad Thai",
    "Sushi Platter",
    "Vegetable Stir-Fry",
    "Grilled Salmon"
]

# Function to suggest a random dish
def suggest_dish():
    random_dish = np.random.choice(menu)
    return random_dish

# Main program
print("----------------Welcome to the Restaurant Menu Randomizer!---------------")
print("If you're undecided about what to order, let us help you decide.")

while True:
    user_input = input("Press enter to get a random dish suggestion (or type 'quit' to exit): ")

    if user_input.lower() == 'quit':
        print("Thank you for using the Restaurant Menu Randomizer. Enjoy your meal!")
        break

    suggested_dish = suggest_dish()
    print("Randomly suggested dish:", suggested_dish)


