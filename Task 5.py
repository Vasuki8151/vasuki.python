
for i in range(1,6):
    for j in range(1,11):
        print(j,"*",i,"=",i*j)
    print()


for i in range(1,6):
    for j in range(1,i+1):
        print("*",end=" ")
    print()


for i in range(1,6):
    for j in range(1,6-i):
        print("*",end=" ")
    print()
        
for i in range(1,5):
     for i in range(1,5):
         print("#",end=" ")
     print()   
    
    
for i in range(1,5):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
        

for i in range(11,0,-2):
    for j in range(1,11-i):
        print("*",end=" ")
    print()

for i in range(1,6):
    for j in range(1,6):
        print(i*j,end="\t")
    print()

    
for i in range(1,3):
    for j in range(1,3):
        matrix =i*j
        print(matrix,end=" ")
    print()


for i in range(1,4):
    for j in range(1,4):
        value =(i,j)
        print(value,end=" ")
    print()



for i in range(1,5):
     for j in range(i,i+1):
         print(j,end=" ")
     print()


for i in range(6,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
