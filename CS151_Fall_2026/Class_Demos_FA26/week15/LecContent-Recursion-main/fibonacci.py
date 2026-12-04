count = {}
from functools import lru_cache

@lru_cache
def fib(n):
    
    """Returns the nth term of the fibonacci sequence, using recursion"""
    if n not in count:
        count[n] = 1
    else:
        count[n] += 1
    if n <= 1:
        return 1
    else:
        return fib(n-1) + fib(n-2)

if __name__ == '__main__':
    
    print(fib(25))
    print(count)
