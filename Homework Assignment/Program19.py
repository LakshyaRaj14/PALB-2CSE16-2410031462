from collections import Counter

def is_subset(a, b):
    count_a = Counter(a)
    count_b = Counter(b)
    
    for element in count_b:
        if count_b[element] > count_a.get(element, 0):
            return False
            
    return True
