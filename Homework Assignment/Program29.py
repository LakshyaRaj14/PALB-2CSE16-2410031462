def search_matrix(matrix, target):
    if not matrix: return False
    m, n = len(matrix), len(matrix[0])
    low, high = 0, (m * n) - 1
    
    while low <= high:
        mid = (low + high) // 2
        row, col = mid // n, mid % n
        val = matrix[row][col]
        
        if val == target: return True
        elif val < target: low = mid + 1
        else: high = mid - 1
    return False