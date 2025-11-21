import pattern 

n =int(input("enter a number"))

a = pattern.right_triangle(n)
b = pattern.left_triangle(n)
c = pattern.inverse_left_triangle(n)
d = pattern.inverse_right_triangle(n)

print("right_triangle =",a)
print("left_triangle =", b)
print("inverse_left_triangle=",c)
print("inverse_right_triangle=",d)
