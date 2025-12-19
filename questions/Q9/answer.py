# Please write your code inside the function stub below.
def solution(A, B):
    max_strength = -1.0
    n_max = -1
    
    for n in range(A, B + 1):
        if n <= 1:
            current_strength = 0.0
        else:
            sum_proper_divisors = 1
            for i in range(2, int(n**0.5) + 1):
                if n % i == 0:
                    sum_proper_divisors += i
                    if i * i != n:
                        sum_proper_divisors += n // i
            
            current_strength = sum_proper_divisors / n
            
        if current_strength > max_strength:
            max_strength = current_strength
            n_max = n
            
    return n_max