motorcycles = ['honda','yamaha','suzuki']
print(motorcycles)

#i am going to add another kind of motorcycle to the list, but i want it to be first so i am going to add a harley

motorcycles[0] = ['harley']
print(motorcycles)

#this above replaces harley with honda

motorcycles.append('honda')
print(motorcycles)

#appending added honda to the end of the list

#now below going to add elements to the list using an empty list below and append

motorcycles = []
print(motorcycles)

motorcycles.append('carlyle')
print(motorcycles)

motorcycles.append('harley')
print(motorcycles)
