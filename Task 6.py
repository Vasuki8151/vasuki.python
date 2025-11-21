#Right triangle
for i in range(1,6):
    for j in range(1,6-i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print(k,end=" ")
    print()


#Left triangle
for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

#print Square
for i in range(1,6):
    for j in range(1,6):
        print("#",end=" ")
    print()

#Hollow square
for i in range(6):
    for j in range(6):
        if i==0 or i==6-1 or j==0 or j==6-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

#Hollow left triangle 
for i in range(1,5+1):
    for j in range(1,i+1):
        if j==1 or j==i or i==5:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

#8 pattern
rows=7
cols =5
for i in range(rows):
    for j in range(cols):
        if i==0 or i ==rows//2 or i==rows-1:
            print("*",end=" ")
        elif j==0 or j==cols-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

#Hollow right triangle        
for i in range(1,5+1):
    for j in range(5-i):
        print(" ",end=" ")
    for k in range(1,i+1):
        if k==1 or k==i or i==5:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
        

#Inverse left triangle
for i in range(5,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

#Inverse right triangle
for i in range(5,0,-1):
    for j in range(1,5-i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print(k,end=" ")
    print()


#Pattern
for i in range(1,5):
    for j in range(1,i+1):
        print(j,end=" ")
    print()


for i in range(6,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()



for i in range(1,5+1):
    for j in range(1,i+1):
        if j==1 or j==i or i==5:
            print(j,end=" ")
        else:
            print(" ",end=" ")
    print()
