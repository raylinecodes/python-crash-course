places = ['japan', 'china', 'korea', 'africa', 'india']

print(places)

print(sorted(places))
#printingsorted version of the original list without changing its original order

print(places)

#now going to print the reverse without changing the order of the original list

print(sorted(places, reverse=True))

#first use sorted, then put the list name and put the reverse rule separated by a comma

#now printing list again

#now using the reverse function to flip the order of the list, different from sorting up above
places.reverse()
print(places)

#using reverse to flip it again

places.reverse()
print(places)

#now sorting my list in alphabetical order
places.sort()
print(places)

#now printing the list in reverse alphabetical order
(places.sort(reverse=True))
print(places)
