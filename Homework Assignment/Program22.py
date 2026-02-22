def find_min_diff(arr, m):
    arr.sort()
    n = len(arr)
    
    if m > n:
        return -1
        
    min_diff = float('inf')

    for i in range(n - m + 1):
        
        diff = arr[i + m - 1] - arr[i]
        if diff < min_diff:
            min_diff = diff
            
    return min_diff

