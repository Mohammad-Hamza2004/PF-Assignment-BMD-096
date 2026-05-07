t = (9,8,7,6)
t2 = (100,) + t[1:]
print(t2) 

p = (1,2,3,4,5)
rev = p[::-1]
print(rev)

q=(10,20,30,40)
q2 = q[1:] + (q[0],) #second is not a tuple
print(q2)

w = (10,20,30,40)
w2 = (w[-1],) + w[:-1] 
print(w2)

t5 = (1,3,4,9,10)
sorted = True
i=1
for i in range(1, len(t5)):
    if t5[i] < t5[i-1]:
        sorted = False
        break
print(sorted) 

t6 = (1,2,3,4,5,6)
t7 = []
for x in range(1,len(t6),2):
    t7.append(x+1)
    t7.append(x)
print(tuple(t7))


v=('p','y','t','h','o','n')
vow = ["a", "e", "i", "o", "u"]
count = 0
for x in v:
    if x in vow:  #The in here checks if the element is present in the list
        count += 1 
print(count)

val = int(input("Enter numbers to be squared "))
t8 = []
for o in range(1,val+1):
    t8.append(o**2)
print(tuple(t8))

t9 = (3,7,9)
x,y,z = t9
print(x+z+y)

#Question 10 | Rest of the questions are in tuples ex2. Did so due to repeating variable names
t10 = (1,2,3,2,5)
if t10[::-1] == t10:
    print("True")
else:
    print("False")

    

   


