guest_list = ['mom', 'dad', 'aunt', 'uncle']
print(f"Hi {guest_list.pop(1)}, I would love for you to join me for my birthday dinner.")
print(f"Hi{guest_list.pop(0)}, I would also love for you to join me for my birthday dinner.")
print(guest_list)

guest_list.append('mom')
print(guest_list)

#append just adds to the end of the list

guest_list.insert(1, 'dad')
print(guest_list)

#inserted dad to the number one index

#uncle can't make it, so we are going to remove him and put cousin in

del guest_list[2]
#since i know the index of uncle, i am going to use the delete function to remove him, and be sure to use brackets

print(guest_list)

#now adding cousin
guest_list.insert(2, 'cousin')
print(guest_list)


#found more space and now adding a guest to the beginning of my list
guest_list.insert(0, 'max')
print(guest_list)

#now adding a guest to the middle of my list
guest_list.insert(3, 'brit')
print(guest_list)

#now adding a new guest to the end of my list
guest_list.append('love')
print(guest_list)

#now i only have room for 2 people so i have to remove each from the table and give them a message on why they couldnt come

guest_list.pop(0)
print(f"Sorry, {guest_list.pop(0)}, I don't have room for you at the table.")

cousin = guest_list.pop(1)
print(f"Sorry, {cousin}, I don't have room for you at the table.")

print(guest_list)

#going to attempt to delete remaining 4 guests

del guest_list[0]
print(guest_list)

del guest_list[0]
print(guest_list)
#below trying to see if i can do 2 functions that both count without having to print in between for it to work.
del guest_list[0]
del guest_list[0]
print(guest_list)
