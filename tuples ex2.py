t = (4,1,4,2,1,3,2,4)
t2 = []
for x in range(0,len(t)):
    if t[x] not in t2:
        t2.append(t[x])    
print(tuple(t2))

list = [("Ali",80),("Sara",92),("Omar",75)]
for name,marks in list:
    print(name, marks)

pairs=[(2,'b'),(1,'c'),(1,'a'),(3,'a')]
pairs.sort()
print(pairs)
        
students=[("Ali",80),("Sara",92),("Omar",75)]
sorted = []
for x,y in students:
    sorted.append((y,x)) #added marks first
sorted.sort()

sorted2 = []
for x,y in sorted:
    sorted2.append((y,x))
print(tuple(sorted2))


    