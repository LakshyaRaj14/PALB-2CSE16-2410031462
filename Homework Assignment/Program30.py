from bisect import bisect_right

def find_median(mat):
    n = len(mat)
    m = len(mat[0])
    
    low = mat[0][0]
    high = mat[0][-1]
    
    for i in range(n):
        low = min(low, mat[i][0])
        high = max(high, mat[i][-1])
    
    desired_count = (n * m + 1) // 2
    
    while low < high:
        mid = low + (high - low) // 2
        count = 0
        
        for i in range(n):
            count += bisect_right(mat[i], mid)
        
        if count < desired_count:
            low = mid + 1
        else:
            high = mid
            
    return low

matrix = [[1, 3, 5], [2, 6, 9], [3, 6, 9]]
print(f"Median: {find_median(matrix)}")