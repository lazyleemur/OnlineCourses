# Ask user for their name, remove whitespace from str and capitalise user's name
name = input("What's your name? ").strip().title()

# Split user's name into first name and last name
first, last = name.split(" ")

"""
name = name.strip()
name = name.title()
"""

# Say hello to user
"""print(f"hello, {name}") """
print(f"hello, {first}")