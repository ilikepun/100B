def check(n):
    divisiors = set()
    odd_counter = 0
    for i in range(1, int(n ** 0.5) + 1):
        if n % i == 0:
            divisiors.add(i)
            divisiors.add(n // i)
            odd_counter += i % 2
            odd_counter += (n // i % 2) * (i != n // i)
    if len(divisiors) > 8 and odd_counter == 2:
        return len(divisiors)
    return 0


n = 777_777_777
res = 0
while res < 7:
    if check(n) != 0:
        print(n, check(n))
        res += 1
    n += 1
