def minSwaps(arr, k):
    n = len(arr)
    count = 0
    for i in range(n):
        if arr[i] <= k:
            count += 1
            
    if count == 0:
        return 0
        
    bad = 0
    for i in range(count):
        if arr[i] > k:
            bad += 1
            
    ans = bad
    for i in range(0, n - count):
        if arr[i] > k:
            bad -= 1
        if arr[i + count] > k:
            bad += 1
        ans = min(ans, bad)
        
    return ans