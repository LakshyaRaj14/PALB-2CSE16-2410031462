def is_palindrome(n):
    s = str(n)
    return s == s[::-1]

def check_array_palindrome(arr):
    for num in arr:

        if not is_palindrome(num):
            return False
    return True