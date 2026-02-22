def merge(arr1, arr2):
    n = len(arr1)
    m = len(arr2)
    gap = (n + m + 1) // 2
    
    while gap > 0:
        i = 0
        j = gap
        
        while j < n + m:
            if j < n and arr1[i] > arr1[j]:
                arr1[i], arr1[j] = arr1[j], arr1[i]
            elif i < n and j >= n and arr1[i] > arr2[j - n]:
                arr1[i], arr2[j - n] = arr2[j - n], arr1[i]
            elif i >= n and j >= n and arr2[i - n] > arr2[j - n]:
                arr2[i - n], arr2[j - n] = arr2[j - n], arr2[i - n]
            
            i += 1
            j += 1
        
        if gap == 1:
            gap = 0
        else:
            gap = (gap + 1) // 2