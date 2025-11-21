def prime(num):
    if num < 2:
            return False
    for i in range(2,num):
        if num % i==0:
            return False
    return True
                    
def perfect(n):
    sum_division=0
    for i in range(1,n):
        if n % i == 0:
            sum_division +=i
    return sum_division == n
        
            
                
