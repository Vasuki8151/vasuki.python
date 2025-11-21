def right_triangle(n):
    for i in range(1,n+1):
        print(" " *(n-i) +"*" * i)



def left_triangle(n):
    for i in range(1,n+1):
        print("*" * i)


def inverse_right_triangle(n):
    for i in range(n,0,-1):
        print(" "*(n -i) + "*" *i)


def inverse_left_triangle(n):
    for i in range(n,0,-1):
        print("*" *i)
        

