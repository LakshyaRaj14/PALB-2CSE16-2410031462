def find_median(arr):
    arr.sort()
    n = len(arr)
    
    if n % 2 != 0:
        return float(arr[n // 2])
    else:
        mid1 = arr[n // 2 - 1]
        mid2 = arr[n // 2]
        return (mid1 + mid2) / 2.0