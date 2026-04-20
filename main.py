# 1-mashq
def cache(func):
    memo = {}
    def wrapper(n):
        if n not in memo:
            memo[n] = func(n)
        return memo[n]
    return wrapper

@cache
def expensive_calc(n):
    print(f"Hisoblanmoqda... {n}")
    return n * n * n

print(expensive_calc(5))
print(expensive_calc(5))
# 2-mashq
def sort_by_length(text):
    words = text.split()
    return ' '.join(sorted(words, key=len))

print(sort_by_length("Python funksiyalari juda qiziqarli va kuchli"))  

