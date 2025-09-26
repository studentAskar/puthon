def infinite_cycle(lst):
    while True:
        for item in lst:
            yield item



cycle = infinite_cycle([1, 2, 3])
print(next(cycle))
print(next(cycle))
print(next(cycle))
print(next(cycle))
