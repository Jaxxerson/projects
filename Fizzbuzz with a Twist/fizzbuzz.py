def fizzbuzz_sum (n):
    array = []
    for i in range(n+1):
        if i%5 == 0 or i%3 == 0:
            array.append(i)

    return sum(array)

print(fizzbuzz_sum(10))
