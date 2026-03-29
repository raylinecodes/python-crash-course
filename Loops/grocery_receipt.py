apples = 1.75
bread = 2.50
milk = 4.20
sales_tax = 0.0825

# quantities (start with 1 of each)
apples_qty = 1
bread_qty = 1
milk_qty = 1

# totals for original quantities
subtotal = apples * apples_qty + bread * bread_qty + milk * milk_qty
tax = subtotal * sales_tax
total = subtotal + tax

print("Original quantities:")
print("apples qty:", apples_qty)
print("bread qty:", bread_qty)
print("milk qty:", milk_qty)
print("subtotal:", subtotal)
print("tax:", tax)
print("total:", total)

# double the quantity of each grocery item
apples_qty *= 2
bread_qty *= 2
milk_qty *= 2

# recompute totals after doubling quantities
subtotal = apples * apples_qty + bread * bread_qty + milk * milk_qty
tax = subtotal * sales_tax
total = subtotal + tax

print("\nAfter doubling quantities:")
print("apples qty:", apples_qty)
print("bread qty:", bread_qty)
print("milk qty:", milk_qty)
print("subtotal:", subtotal)
print("tax:", tax)
print("total:", total)

# adding a comma between the string and variables allows python to separate values and print both respective to their meaning
