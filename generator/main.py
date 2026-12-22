from countdownGenerator import countdown, CountdownGenerator
from myList import MyList

if __name__ == "__main__":
    print("Case 1: calling it runs nothing yet")
    g = countdown(2)
    print(type(g).__name__)      # generator
    print(next(g))               # start, then 2
    print(next(g))               # 1
    try:
        next(g)                  # end, then StopIteration
    except StopIteration:
        print("exhausted")

    print("Case 2: the handwritten version gives the same values")
    print(list(CountdownGenerator(3)))   # [3, 2, 1]

    print("Case 3: a generator is an iterator, so it works once")
    g = (x * x for x in range(4))        # generator expression
    print(iter(g) is g)          # True
    print(list(g), list(g))      # [0, 1, 4, 9] []

    print("Case 4: yield inside __iter__, a new generator per loop")
    ml = MyList(10, 20)
    print(list(ml), list(ml))    # [10, 20] [10, 20]

    print("Case 5: infinite data, one value at a time")
    def naturals():
        n = 0
        while True:
            yield n
            n += 1
    for x in naturals():
        if x == 3:
            break
        print(x)                 # 0 1 2

    print("Case 6: yield from passes on another iterable")
    def chain(a, b):
        yield from a
        yield from b
    print(list(chain([1, 2], "ab")))     # [1, 2, 'a', 'b']

    print("Case 7: return ends it, its value is in StopIteration")
    def short():
        yield 1
        return "bye"
    g = short()
    next(g)
    try:
        next(g)
    except StopIteration as e:
        print(e.value)           # bye

    print("Case 8: send() passes a value in")
    def running_total():
        total = 0
        while True:
            x = yield total      # gives total out, receives x
            total += x
    g = running_total()
    print(next(g))               # 0, runs to the first yield
    print(g.send(5), g.send(10)) # 5 15