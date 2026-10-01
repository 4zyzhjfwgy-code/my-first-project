# This function greets the user by name.
def greet_user(name):
    print(f"Hello, {name}! Welcome aboard.")

# Ask the user to enter their name
name = input("please enter your name: ")
# call the function using the name entered by the user. 
greet_user(name)