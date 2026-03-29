bicycles = ["trek", "cruiser", "redline", "specialized"]
print(bicycles)

#to access an element in the list, we can use the index number of the element. The first element in a list is at index 0, the second element is at index 1, and so on.
print(bicycles[0]) #prints first element in the list
print(bicycles[-1]) #prints the last element in the list

#going to try and print a message using an element from the list
message = f"My first bicycle was a {bicycles[1].title()}."
print(message)
#f strings allow us to embed expressions inside string literals, using curly braces {}. The expression inside the curly braces is evaluated at runtime and then formatted using the __format__ protocol. In this case, we are embedding the second element of the bicycles list (which is "cruiser") and applying the title() method to it, which capitalizes the first letter of each word.
