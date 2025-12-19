import math

def solution(N, t, P):
    expected_value = 0
    
    for k in range(t + 1):
        prob = math.comb(t, k) * (P ** k) * ((1 - P) ** (t - k))
        
        jumps = min(k, N)
        
        expected_value += jumps * prob

    return round(expected_value, 6)