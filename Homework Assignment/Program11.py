def kth_smallest(arr, k):
    arr.sort()
    return arr[k - 1]


def get_min_diff(arr, k):
    n = len(arr)
    arr.sort()
    
    ans = arr[-1] - arr[0]
    
    small = arr[0] + k
    big = arr[-1] - k
    
    if small > big:
        small, big = big, small
    
    for i in range(1, n - 1):
        subtract = arr[i] - k
        add = arr[i] + k
        
        if subtract >= small or add <= big:
            continue
        
        if big - subtract <= add - small:
            small = subtract
        else:
            big = add
    
    return min(ans, big - small)