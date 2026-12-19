from myList import MyList
from my_iter import my_iter, my_next

# A helper that works like a for loop, using only my_iter and my_next
def my_for(obj, action):
    it = my_iter(obj)
    while True:
        try:
            x = my_next(it)
        except StopIteration:
            break
        action(x)


if __name__ == "__main__":
    print("Case 1: normal path, MyList has __iter__")
    ml = MyList(10, 20, 30)
    it = my_iter(ml)                  # calls MyList.__iter__ and gets a MyListIterator
    print(type(it).__name__)          # MyListIterator
    print(my_next(it), my_next(it), my_next(it))   # 10 20 30
    try:
        my_next(it)
    except StopIteration:
        print("The iterator is exhausted")

    print("Case 2: a for loop, built by hand and the real one")
    my_for(ml, print)                 # 10 20 30
    for x in ml:                      # Python does the same steps
        print(x)

    print("Case 3: each loop gets a NEW iterator")
    a, b = my_iter(ml), my_iter(ml)
    print(a is b)                     # False
    print(my_next(a), my_next(b))     # 10 10, each one keeps its own index

    print("Case 4: an iterator returns itself")
    it = my_iter(ml)
    print(my_iter(it) is it)          # True
    my_next(it)                       # use up 10
    for x in it:                      # continues from where it stopped
        print(x)                      # 20 30

    print("Case 5: __iter__ returns something that isn't an iterator")
    class Bad:
        def __iter__(self):
            return 42
    try:
        my_iter(Bad())
    except TypeError as e:
        print("TypeError:", e)        # iter() returned non-iterator

    print("Case 6: fallback for __getitem__ only (_GetItemIterator)")
    class Squares:
        def __getitem__(self, i):
            if i >= 5:
                raise IndexError
            return i * i
    it = my_iter(Squares())
    print(type(it).__name__)          # _GetItemIterator
    my_for(Squares(), print)          # 0 1 4 9 16

    print("Case 7: the sentinel form (_CallableIterator)")
    data = [3, 1, 4, 0, 9]            # we stop at 0
    def read_next():
        return data.pop(0)
    it = my_iter(read_next, 0, _no_sentinel=False)
    print(type(it).__name__)          # _CallableIterator
    my_for(it, print)                 # 3 1 4, and 9 is never reached

    print("Case 8: something that isn't iterable")
    try:
        my_iter(5)
    except TypeError as e:
        print("TypeError:", e)        # 'int' object is not iterable